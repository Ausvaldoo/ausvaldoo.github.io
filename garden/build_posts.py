# -*- coding: utf-8 -*-
"""从真博客 md 生成原型的独立文章页（复用 article.html 的视觉骨架）。"""
import re, os, html, glob

SRC = 'E:/Git_Repos/blog-vitepress/posts'
OUT = 'posts'
os.makedirs(OUT, exist_ok=True)

POSTS = sorted(
    [
        os.path.basename(f)[:-3]
        for f in glob.glob(os.path.join(SRC, '*.md'))
        if os.path.basename(f) != 'index.md'
    ],
    reverse=True,
)

def parse_md(path):
    s = open(path, encoding='utf-8').read()
    fm, body = '', s
    if s.startswith('---'):
        parts = s.split('---', 2)
        fm, body = parts[1], parts[2]
    def field(name):
        m = re.search(r'^' + name + r':\s*(.*)$', fm, re.M)
        return m.group(1).strip().strip('"\'') if m else ''
    title = field('title')
    cat = field('categories')
    date = field('date')[:10].replace('-', '.')
    # description 可能是 >- 多行，取其后缩进行
    dm = re.search(r'^description:\s*>-\s*\n((?:[ \t]+.*\n?)+)', fm, re.M)
    desc = ''
    if dm:
        desc = ' '.join(x.strip() for x in dm.group(1).strip().split('\n'))
    desc = desc.strip('"\'')[:120] + ('…' if len(desc) > 120 else '')
    # series / tags
    sm = re.search(r'^series:\s*(.*)$', fm, re.M)
    series = sm.group(1).strip().strip('"\'') if sm else ''
    # 正文：去掉首个 # 标题（已用作 h1）
    body = re.sub(r'^#\s+.*\n', '', body.lstrip(), count=1)
    return title, cat, date, desc, series, body

def md_to_html(text):
    """轻量 Markdown → HTML：### 小标题 / 引用 / 加粗 / 段落 / 列表。"""
    lines = text.split('\n')
    out, para, quote, in_ul = [], [], [], False

    def flush_para():
        if para:
            p = ''.join(para).strip()
            if p:
                out.append('<p>' + inline(p) + '</p>')
            para.clear()
    def flush_quote():
        if quote:
            q = ' '.join(x.strip().lstrip('>').strip() for x in quote)
            out.append('<blockquote>' + inline(q) + '</blockquote>')
            quote.clear()
    def flush_ul():
        nonlocal in_ul
        if in_ul:
            out.append('</ul>')
            in_ul = False

    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            flush_para(); flush_quote(); flush_ul(); continue
        if line.startswith('### '):
            flush_para(); flush_quote(); flush_ul()
            out.append('<h2>' + inline(line[4:].strip()) + '</h2>')
        elif line.startswith('## '):
            flush_para(); flush_quote(); flush_ul()
            out.append('<h2>' + inline(line[3:].strip()) + '</h2>')
        elif line.startswith('> '):
            flush_para(); flush_ul()
            quote.append(line)
        elif re.match(r'^[-*]\s+', line):
            flush_para(); flush_quote()
            if not in_ul:
                out.append('<ul>'); in_ul = True
            out.append('<li>' + inline(re.sub(r'^[-*]\s+', '', line)) + '</li>')
        elif re.match(r'^\d+\.\s+', line):
            flush_para(); flush_quote(); flush_ul()
            out.append('<p>' + inline(re.sub(r'^(\d+)\.\s+', r'\1. ', line)) + '</p>')
        else:
            flush_quote(); flush_ul()
            para.append(line + ' ')
    flush_para(); flush_quote(); flush_ul()
    return '\n        '.join(out)

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)
    return s

# 读模板：取 article.html 的 head style（到 </style>）和 nav/footer 片段
tpl = open('article.html', encoding='utf-8').read()
style = re.search(r'(<style>.*?</style>)', tpl, re.S).group(1)
# 生成文章的强调密度极高（原文大量 **...**），700 粗体衬线读起来像"全篇加粗"。
# 改成柔和强调：正常字重 + 淡色下划线，不再靠加粗。
style = style.replace('</style>', '''
    .prose strong { font-weight: 400; color: var(--ink); border-bottom: 1px solid var(--accent-soft); padding-bottom: 1px; }
  </style>''')
nav = re.search(r'(  <header class="nav".*?</header>)', tpl, re.S).group(1)
footer = re.search(r'(  <footer class="footer".*?</footer>)', tpl, re.S).group(1)
pal = re.search(r'(  <div class="pal-switcher".*?</div>\s*</div>)', tpl, re.S)
palette = pal.group(1) if pal else ''
script = '  <script src="../article.js"></script>\n  <script src="nav.js"></script>'

# 生成每个文件
manifest = []
for slug in POSTS:
    title, cat, date, desc, series, body = parse_md(os.path.join(SRC, slug + '.md'))
    content = md_to_html(body)
    # 目录：从正文 h2 生成
    heads = re.findall(r'<h2>(.*?)</h2>', content)
    toc_html = '\n'.join(
        '<a href="#s%d">%s</a>' % (i + 1, re.sub(r'<[^>]+>', '', h)) for i, h in enumerate(heads[:12])
    )
    # 给 h2 加 id
    idx = [0]
    def add_id(m):
        idx[0] += 1
        return '<h2 id="s%d">%s</h2>' % (idx[0], m.group(1))
    content = re.sub(r'<h2>(.*?)</h2>', add_id, content)
    series_strip = ''
    if series:
        series_strip = ('  <div class="series-strip" data-od-id="series-strip"><div class="wrap">'
                        '<span class="name">%s</span><span class="idx">连载</span>'
                        '<a class="all" href="index.html#essays">查看整个系列 →</a></div></div>\n') % html.escape(series)
    page = '''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>@@0@@ · 牧神的花园</title>
  <link rel="stylesheet" href="../palettes.css" />
  <link rel="stylesheet" href="../nav.css" />
  <link rel="stylesheet" href="../footer.css" />
  @@1@@
</head>
<body data-od-id="page-article">
@@2@@
@@3@@  <main class="wrap">
    <header class="article-head" data-od-id="article-head">
      <h1>@@4@@</h1>
      <p class="sub">@@5@@</p>
      <div class="meta">
        <span>Planted @@6@@</span>
        <span>Essay · @@7@@</span>
      </div>
    </header>
    <div class="reading">
      <aside class="toc" aria-label="本文目录" data-od-id="table-of-contents">
        <p class="toc-title">目录 / Contents</p>
        @@8@@
      </aside>
      <article class="prose" data-od-id="article-body">
        @@9@@
      </article>
    </div>
  </main>
@@10@@
@@11@@
@@12@@
</body>
</html>
'''
    # article.html 的回首页链接已带 ?skip=1——给它补 ../ 前缀（posts/ 在子目录）
    nav2 = nav.replace('href="index.html', 'href="../index.html').replace('href="about.html', 'href="../about.html').replace('href="article.html', 'href="../article.html').replace('src="assets/', 'src="../assets/').replace('src="nav.js"', 'src="../nav.js"')
    foot2 = footer.replace('href="index.html', 'href="../index.html').replace('href="about.html', 'href="../about.html').replace('href="article.html', 'href="../article.html').replace('src="assets/', 'src="../assets/')
    vals = [html.escape(title), style, nav2, series_strip, html.escape(title), html.escape(desc), date, html.escape(cat), toc_html, content, foot2,
            palette.replace('src="nav.js"', 'src="../nav.js"'), script.replace('src="nav.js"', 'src="../nav.js"')]
    for i, v in enumerate(vals):
        page = page.replace('@@%d@@' % i, v)
    outname = slug.split('-', 3)[3] + '.html'
    open(os.path.join(OUT, outname), 'w', encoding='utf-8').write(page)
    manifest.append((outname, title, cat))
    print('生成', outname, len(page), 'bytes')

# 输出 manifest 供索引页使用
with open('posts/manifest.txt', 'w', encoding='utf-8') as f:
    for name, title, cat in manifest:
        f.write('%s\t%s\t%s\n' % (name, title, cat))
print('共', len(manifest), '篇')
