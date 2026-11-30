# -*- coding: utf-8 -*-
"""把 index.html 的 Essays 区换成真数据（最新 6 篇），每篇一个强调色。

原来这 6 张卡是手写的 4 条假数据；这里从 posts/*.md 的 frontmatter 取，
slug 与 build_posts.py 的 outname 规则保持一致，保证链接对得上。
"""
import re, os, html, glob

SRC = 'E:/Git_Repos/blog-vitepress/posts'
GARDEN = '.'
GLYPHS = ['◈', '⌁', '△', '✎', '◇', '⁘', '▤', '◫', '⌘', '❖', '⌑', '◐']
N = 6


def parse(path):
    s = open(path, encoding='utf-8').read()
    fm = ''
    if s.startswith('---'):
        fm = s.split('---', 2)[1]

    def field(name):
        m = re.search(r'^' + name + r':\s*(.*)$', fm, re.M)
        return m.group(1).strip().strip('"\'') if m else ''

    dm = re.search(r'^description:\s*>-\s*\n((?:[ \t]+.*\n?)+)', fm, re.M)
    desc = ' '.join(x.strip() for x in dm.group(1).strip().split('\n')) if dm else ''
    desc = re.sub(r'[*`]', '', desc).replace('"', '')
    return {
        'title': field('title'),
        'cat': field('categories').strip('[]'),
        'date': field('date')[:10].replace('-', '.'),
        'desc': desc,
    }


slug2file = {}
for f in glob.glob(os.path.join(SRC, '*.md')):
    base = os.path.basename(f)[:-3]
    if base == 'index':
        continue
    # 与 build_posts.py 的 outname = slug.split('-', 3)[3] 一致
    parts = base.split('-', 3)
    if len(parts) < 4:
        continue
    slug2file[parts[3]] = (base, f)

items = []
for slug, (base, path) in slug2file.items():
    d = parse(path)
    items.append((base, slug, d))
items.sort(reverse=True)  # 日期倒序（文件名前缀就是日期）

cards = []
for i, (base, slug, d) in enumerate(items[:N]):
    url = 'posts/%s.html' % slug
    cat = d['cat'].split(',')[0].strip() if d['cat'] else ''
    desc = d['desc'][:60] + ('…' if len(d['desc']) > 60 else '')
    cards.append(
        '<a class="essay pal-%02d" href="%s"><div class="thumb" aria-hidden="true">%s</div>'
        '<div><h3 class="e-title">%s</h3><p class="e-sub">%s</p>'
        '<p class="e-meta">Essay · %s · %s</p></div></a>'
        % (i % 33, url, GLYPHS[i % len(GLYPHS)], html.escape(d['title']),
           html.escape(desc), d['date'], html.escape(cat))
    )

block = '<div class="essays" data-od-id="essay-list">\n        ' + '\n        '.join(cards) + '\n      </div>'

p = os.path.join(GARDEN, 'index.html')
s = open(p, encoding='utf-8').read()
new, n = re.subn(
    r'<div class="essays" data-od-id="essay-list">.*?</div>\s*</section>',
    block + '\n    </section>',
    s,
    count=1,
    flags=re.S,
)
if n:
    open(p, 'w', encoding='utf-8').write(new)
    print('index.html Essays 已更新：%d 张卡' % len(cards))
else:
    print('未匹配到 Essays 区块，未修改')
