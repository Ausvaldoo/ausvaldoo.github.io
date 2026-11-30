# -*- coding: utf-8 -*-
"""按 Maggie Appleton garden.astro 的真实框架重建 garden.html：
   瀑布流 + 双强调色(玫红/海蓝) + Topics/类型/生长阶段筛选 + 实时计数。"""
import html

# (标题, 描述, 类型, topics, 生长阶段, 相对时间, 链接, 是否封面图)
ITEMS = [
    ('噪声与偏置', '什么叫一个制度"测不准"——测量的行为本身会不会改变制度。', 'essay', '信息与认知,制度', 'evergreen', '2 周前', 'posts/noise-and-bias.html', True),
    ('法显而术隐', '为什么政治性判断不以政治的面目出现。', 'essay', '政治思想史,制度', 'budding', '1 个月前', 'posts/law-explicit-technique-hidden.html', True),
    ('一万亿美元的欠条', '一个最会造东西的国家，为什么最不敢花钱。', 'note', '投资笔记,经济', 'seedling', '2 周前', 'posts/the-trillion-dollar-iou.html', False),
    ('组织不起来', '反抗需要什么，以及它怎么被一样一样拿走。', 'essay', '权力与制度,社会心理', 'evergreen', '2 周前', 'posts/why-organization-fails.html', True),
    ('宪法的语法', '一部根本法的功能主义解剖：数主语，就知道它是限权契约还是治理章程。', 'essay', '宪法与法治,制度', 'evergreen', '2 个月前', 'article.html', True),
    ('最后的审判', '从判决、执行到约束力——一组关于"裁决作出之后，谁让它算数"的追问。', 'essay', '权力与制度,法律', 'budding', '1 个月前', 'index.html#essays', False),
    ('名与数', '论权力对命名与点名的双重垄断。', 'essay', '权力与制度,语言', 'budding', '1 个月前', 'index.html#essays', False),
    ('改革的代价', '伊朗五十年五论。', 'essay', '政治思想史,历史', 'seedling', '2 个月前', 'index.html#essays', False),
    ('语言即世界', '语词如何塑造我们能看见的事实——认知的四道工序。', 'pattern', '语言,认知', 'budding', '2 个月前', 'index.html#patterns', False),
    ('关于"测不准"：测量的行为本身会不会改变制度', '', 'note', '信息与认知,制度', 'seedling', '3 周前', 'index.html#notes', False),
    ('为什么"公开"和"透明"不是一回事', '', 'note', '语言,制度', 'seedling', '1 个月前', 'index.html#notes', False),
    ('术语滑移：一个词怎么从批判变成辩护', '', 'note', '语言,政治思想史', 'seedling', '2 个月前', 'index.html#notes', False),
    ('承诺与授权', '一组反复出现的思考骨架。', 'pattern', '制度,权力与制度', 'budding', '3 个月前', 'index.html#patterns', False),
    ('"把\'透明\'当成\'公开\'的同义词，是最常见的术语滑移。"', '', 'smidgeon', '语言,制度', 'seedling', '3 个月前', 'index.html#smidgeons', False),
    ('论法的精神', '', 'book', '政治思想史,法律', 'evergreen', '孟德斯鸠 · 1748', 'index.html#library', False),
    ('联邦党人文集', '', 'book', '宪法与法治,政治思想史', 'evergreen', '汉密尔顿等 · 1788', 'index.html#library', False),
    ('开放社会及其敌人', '', 'wish', '政治思想史', 'seedling', '卡尔·波普尔', 'index.html#antilibrary', False),
    ('正在写', '一组关于"承诺与授权"的长文，从代议制写到代理失效的边界。', 'now', '制度,写作', 'budding', '2026.11', 'index.html#now', False),
]

TYPE_LABELS = {'essay': 'Essay', 'note': 'Note', 'pattern': 'Pattern', 'essay2': 'Essay',
               'smidgeon': 'Smidgeon', 'book': 'Book', 'wish': 'Wish', 'now': 'Now Update'}
GROWTH_LABELS = {'seedling': 'Seedling', 'budding': 'Budding', 'evergreen': 'Evergreen'}

topics = sorted({t for it in ITEMS for t in it[3].split(',')})

# 有封面的卡片用不同的渐变封面（按主题配色），不再重复同一张 cover.webp
COVER_GRADIENTS = [
    ('#2B3362', '#8ec99b', '◈'),  # 淡紫/绿
    ('#960462', '#e8b4d0', '▤'),  # 玫红
    ('#0e6b78', '#7fd4e0', '△'),  # 海蓝
    ('#5f023e', '#c8a0b8', '✎'),  # 深玫红
]
cards = []
for ci, (title, desc, typ, tops, stage, when, link, cover) in enumerate(ITEMS):
    if cover:
        g1, g2, glyph = COVER_GRADIENTS[ci % len(COVER_GRADIENTS)]
        img = '<div class="image-wrapper"><div class="cover-art" style="background:linear-gradient(135deg,%s,%s)"><span>%s</span></div></div>' % (g1, g2, glyph)
    else:
        img = ''
    d = '<p class="description">%s</p>' % html.escape(desc) if desc else ''
    cards.append('''        <a class="grid-item" href="%s" data-type="%s" data-topics="%s" data-stage="%s" data-time="%s">
          <div class="card">%s
            <h3>%s</h3>%s
            <div class="meta"><span class="type">%s</span><span class="stage" title="%s">%s</span><span class="date">%s</span></div>
          </div>
        </a>''' % (link, typ, html.escape(tops), stage, html.escape(when), img,
                   html.escape(title), d, TYPE_LABELS.get(typ, typ), GROWTH_LABELS[stage],
                   {'seedling': '◔', 'budding': '◑', 'evergreen': '●'}[stage], html.escape(when)))

topic_buttons = '\n'.join('        <button class="topic-button" data-topic="%s">%s</button>' % (html.escape(t), html.escape(t)) for t in topics)

page = '''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>The Garden · 牧神的花园</title>
<link rel="stylesheet" href="palettes.css" />
<link rel="stylesheet" href="nav.css" />
<link rel="stylesheet" href="footer.css" />
<style>
  :root {
    /* A 方案：Maggie Appleton 原站真实令牌（src/global.css 实测）
       cream #f6f5f1 / black #353534 / bright-crimson #960462
       字体 Canela 是商业字库，用系统衬线回退 */
    --bg: #f6f5f1;           /* --color-cream */
    --surface: #fcfbf7;      /* --color-light-cream */
    --surface-warm: #e6e3e1; /* --color-tinted-cream */
    --ink: #353534;          /* --color-black */
    --ink-soft: #4a4a46;     /* --color-gray-800 */
    --ink-faint: #73706d;    /* --color-gray-600 */
    --accent: #960462;       /* --color-bright-crimson（洋红） */
    --accent-2: #04a5bb;     /* --color-sea-blue（海蓝）：第二强调色，管 UI 交互态 */
    --accent-text: #960462;  /* 作文字的强调色，palette 会覆盖 */
    --accent-soft: #f4dced;  /* crimson-10 派生 */
    --border: #e3e3e0;       /* --color-gray-200 */
    /* 三字体分工（照 Maggie）：衬线标题/正文 · 无衬线 UI · 等宽元信息 */
    --font-display: Georgia, 'Songti SC', 'Source Han Serif SC', serif;
    --font-body: Georgia, 'Songti SC', 'Source Han Serif SC', serif;
    --font-ui: -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei', 'Helvetica Neue', sans-serif;
    --font-mono: 'JetBrains Mono', ui-monospace, Consolas, monospace;
  
    --fs-micro: 11px; --fs-label: 12px; --fs-small: 14px; --fs-body: 17px;
    --fs-lead: 20px; --fs-h3: 24px; --fs-h2: 32px; --fs-display: clamp(40px, 6vw, 72px);
    --pad: clamp(24px, 6vw, 80px);
    --max: 1400px;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }
  body { background: var(--bg); color: var(--ink); font-family: var(--font-body); font-size: var(--fs-body); line-height: 1.8; }
  a { color: inherit; text-decoration: none; }
  button { font: inherit; cursor: pointer; }
  :focus-visible { outline: 2px solid var(--accent-2); outline-offset: 3px; }
  .wrap { max-width: var(--max); margin: 0 auto; padding-inline: var(--pad); }
  .brand-logo { width: 34px; height: 34px; border-radius: 50%; object-fit: cover; border: 1px solid var(--border); background: var(--surface); flex: none; }

  .garden-head { padding: clamp(72px, 11vw, 130px) 0 clamp(32px, 5vw, 56px); }
  .garden-head .kicker { font-family: var(--font-mono); font-size: var(--fs-label); letter-spacing: .12em; text-transform: uppercase; color: var(--accent-2); }
  .garden-head h1 { font-family: var(--font-display); font-size: var(--fs-title); line-height: 1.12; letter-spacing: -.02em; font-weight: 600; margin-top: 14px; }
  .garden-head h1 span { font-family: var(--font-mono); font-size: var(--fs-lead); color: var(--ink-faint); font-weight: 400; }
  .garden-head .lede { margin-top: 22px; font-size: var(--fs-lead); line-height: 1.6; color: var(--ink-soft); max-width: 60ch; }

  /* 筛选条：Topics 横滚 + 类型 + 生长阶段（照 GardenFilters.astro） */
  .filters { padding-bottom: 28px; border-bottom: 1px solid var(--border); }
  .topics-row { display: flex; align-items: center; gap: 12px; }
  .topics-label { font-family: var(--font-mono); font-size: var(--fs-micro); letter-spacing: .1em; text-transform: uppercase; color: var(--ink-faint); white-space: nowrap; }
  .topics-scroll { display: flex; gap: 8px; overflow-x: auto; scrollbar-width: none; padding: 4px 0; flex: 1; }
  .topics-scroll::-webkit-scrollbar { display: none; }
  .topic-button { border: 1px solid var(--border); border-radius: 999px; background: var(--surface); color: var(--ink-soft); font-family: var(--font-ui); font-size: var(--fs-small); padding: 4px 14px; white-space: nowrap; transition: all .2s; }
  .topic-button:hover { border-color: var(--accent-2); color: var(--accent-2); }
  .topic-button[aria-pressed="true"] { background: var(--accent-2); border-color: var(--accent-2); color: #fff; }
  .scroll-btn { border: 0; background: transparent; color: var(--ink-faint); font-size: 22px; line-height: 1; padding: 0 2px; opacity: 0; transition: opacity .2s; }
  .scroll-btn.visible { opacity: 1; }
  .scroll-btn:hover { color: var(--accent-2); }
  .cnt { margin-left: 4px; font-family: var(--font-mono); font-size: 10px; opacity: .65; }
  .chip[aria-pressed="true"] .cnt { opacity: .85; }
  .filters-bottom { display: flex; align-items: center; gap: 14px; margin-top: 18px; flex-wrap: wrap; }
  .filter-group { display: flex; gap: 6px; align-items: center; }
  .filter-group .fg-label { font-family: var(--font-mono); font-size: var(--fs-micro); color: var(--ink-faint); text-transform: uppercase; letter-spacing: .08em; margin-right: 4px; }
  .chip { border: 1px solid var(--border); border-radius: 999px; background: transparent; color: var(--ink-soft); font-family: var(--font-ui); font-size: var(--fs-small); padding: 3px 12px; transition: all .2s; }
  .chip:hover { border-color: var(--accent); color: var(--accent-text); }
  .chip[aria-pressed="true"] { background: var(--accent); border-color: var(--accent); color: #fff; }
  .hits-count { margin-left: auto; font-family: var(--font-mono); font-size: var(--fs-small); color: var(--ink-faint); }
  .hits-count b { color: var(--accent-2); font-weight: 600; }

  /* 瀑布流：照 MasonryGrid.astro 的 column-count 3/2/1 + .filtered-out */
  .grid { column-count: 3; column-gap: 12px; width: 100%; padding: 28px 0 clamp(72px, 10vw, 130px); }
  .grid-item { break-inside: avoid; display: inline-block; width: 100%; margin-bottom: 12px; opacity: 1; transform: scale(1); transition: opacity .3s ease-out, transform .3s ease-out; transform-origin: top center; }
  .grid-item.filtered-out { opacity: 0; transform: scale(.8); position: absolute; pointer-events: none; width: 0; height: 0; margin: 0; padding: 0; overflow: hidden; }
  .card { border: 1px solid var(--border); border-radius: 8px; background: var(--surface); overflow: hidden; transition: box-shadow .25s, transform .25s; }
  .grid-item:hover .card { box-shadow: 0 8px 24px rgba(0,0,0,.08); transform: scale3d(1.02,1.02,1.02); }
  .image-wrapper { width: 100%; aspect-ratio: 4/3; overflow: hidden; }
  .cover-art { width: 100%; height: 100%; display: grid; place-items: center; transition: transform .4s cubic-bezier(.34,1.36,.64,1); }
  .cover-art span { font-family: var(--font-display); font-size: 40px; color: rgba(255,255,255,.55); }
  .grid-item:hover .cover-art { transform: scale(1.05); }
  .card h3 { font-family: var(--font-display); font-size: var(--fs-lead); font-weight: 600; line-height: 1.35; padding: 16px 16px 0; transition: color .2s; }
  .grid-item:hover .card h3 { color: var(--accent-text); }
  .card .description { font-family: var(--font-ui); font-size: var(--fs-small); color: var(--ink-soft); line-height: 1.6; padding: 8px 16px 0; }
  .card .meta { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; padding: 14px 16px 16px; font-family: var(--font-ui); font-size: var(--fs-micro); color: var(--ink-faint); }
  .card .meta .type { color: var(--accent-2); font-weight: 600; }
  .card .meta .stage { color: var(--ink-faint); }
  .card .meta .date { margin-left: auto; }
  .empty { display: none; padding: 60px 0; text-align: center; color: var(--ink-faint); font-family: var(--font-ui); }
  @media (max-width: 1100px) { .grid { column-count: 2; } }
  @media (max-width: 700px) { .grid { column-count: 1; } .filters-bottom { align-items: flex-start; } }
</style>
</head>
<body data-od-id="page-garden">
<header class="nav" data-od-id="nav">
  <div class="wrap">
    <a class="brand" href="index.html" data-od-id="brand"><img class="brand-logo" src="assets/mouse-logo.jpg" alt="小老鼠 logo" />牧神的花园</a>
    <div class="right" data-od-id="main-nav">
      <div class="popover">
        <a class="garden-link" href="garden.html">The Garden</a>
        <button class="popover-button" aria-expanded="false" aria-controls="garden-menu" aria-label="展开花园目录"><svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></button>
        <div class="megamenu hidden" id="garden-menu" role="list"><div class="mega-grid">
          <a class="mega-item" href="index.html#essays" role="listitem"><span class="mega-icon">✎</span><div><p class="mega-title">Essays · 长文</p><p class="mega-desc">有主张的长篇叙事写作</p></div></a>
          <a class="mega-item" href="index.html#notes" role="listitem"><span class="mega-icon">◌</span><div><p class="mega-title">Notes · 笔记</p><p class="mega-desc">还没完全想清楚的东西</p></div></a>
          <a class="mega-item" href="index.html#patterns" role="listitem"><span class="mega-icon">◇</span><div><p class="mega-title">Patterns · 模式</p><p class="mega-desc">反复出现的思考骨架</p></div></a>
          <a class="mega-item" href="index.html#smidgeons" role="listitem"><span class="mega-icon">⁘</span><div><p class="mega-title">Smidgeons · 碎片</p><p class="mega-desc">有趣的链接、论文与小念头</p></div></a>
          <a class="mega-item" href="index.html#library" role="listitem"><span class="mega-icon">▤</span><div><p class="mega-title">Library · 书库</p><p class="mega-desc">读过并推荐的书</p></div></a>
          <a class="mega-item" href="index.html#antilibrary" role="listitem"><span class="mega-icon">◫</span><div><p class="mega-title">Antilibrary · 想读</p><p class="mega-desc">想读、或假装读过的书</p></div></a>
          <a class="mega-item" href="index.html#now" role="listitem"><span class="mega-icon">↗</span><div><p class="mega-title">Now · 近况</p><p class="mega-desc">此刻正在做的事</p></div></a>
        </div></div>
      </div>
      <a class="ul-link random-link" href="article.html" data-random><span>随机读一篇</span></a>
      <a class="ul-link" href="about.html"><span>About</span></a>
      <button class="menu-toggle" id="menu-toggle" aria-label="切换菜单" aria-expanded="false" aria-controls="mobile-menu"><svg class="menu-icon" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="close-icon" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    </div>
  </div>
  <div class="mobile-menu" id="mobile-menu" data-od-id="mobile-menu">
    <a href="index.html#essays">Essays</a><a href="index.html#notes">Notes</a><a href="index.html#patterns">Patterns</a><a href="index.html#smidgeons">Smidgeons</a><a href="index.html#library">Library</a><a href="index.html#antilibrary">Antilibrary</a><a href="index.html#now">Now</a><a href="article.html" class="random-link" data-random>随机读一篇</a>
  </div>
</header>

<main class="wrap">
  <header class="garden-head" data-od-id="garden-head">
    <span class="kicker">The Garden</span>
    <h1>花园 <span>18 株植物</span></h1>
    <p class="lede">一个由长文、笔记、模式、碎片和读过的书组成的集合——我一直在打理，从不假装完工。</p>
  </header>

  <div class="filters" data-od-id="garden-filters">
    <div class="topics-row">
      <span class="topics-label">Topics</span>
      <button class="scroll-btn" id="scroll-left" aria-label="向左滚动">‹</button>
      <div class="topics-scroll" id="topics">__TOPICS__</div>
      <button class="scroll-btn" id="scroll-right" aria-label="向右滚动">›</button>
    </div>
    <div class="filters-bottom">
      <div class="filter-group" data-group="type"><span class="fg-label">Type</span>
        <button class="chip" data-value="" aria-pressed="true">All <span class="cnt" data-role="count"></span></button>
        <button class="chip" data-value="essay" aria-pressed="false">Essays <span class="cnt" data-role="count"></span></button>
        <button class="chip" data-value="note" aria-pressed="false">Notes <span class="cnt" data-role="count"></span></button>
        <button class="chip" data-value="pattern" aria-pressed="false">Patterns <span class="cnt" data-role="count"></span></button>
        <button class="chip" data-value="smidgeon" aria-pressed="false">Smidgeons <span class="cnt" data-role="count"></span></button>
        <button class="chip" data-value="book" aria-pressed="false">Books <span class="cnt" data-role="count"></span></button>
        <button class="chip" data-value="now" aria-pressed="false">Now <span class="cnt" data-role="count"></span></button>
      </div>
      <div class="filter-group" data-group="stage"><span class="fg-label">Growth</span>
        <button class="chip" data-value="" aria-pressed="true">All <span class="cnt" data-role="count"></span></button>
        <button class="chip" data-value="seedling" aria-pressed="false">Seedling <span class="cnt" data-role="count"></span></button>
        <button class="chip" data-value="budding" aria-pressed="false">Budding <span class="cnt" data-role="count"></span></button>
        <button class="chip" data-value="evergreen" aria-pressed="false">Evergreen <span class="cnt" data-role="count"></span></button>
      </div>
      <span class="hits-count"><b id="hit-count">18</b> 项</span>
    </div>
  </div>

  <div class="grid" id="grid" data-od-id="garden-grid">
__CARDS__
  </div>
  <p class="empty" id="empty">这里暂时没有植物。</p>
</main>

<script>
(function () {
  // 照 Maggie 的 GardenFilters.astro：交叉计数 / 禁选项 / 类型多选 / 键盘导航 / Topics 横滚
  var state = { topic: '', types: [], stage: '' }
  var items = [].slice.call(document.querySelectorAll('.grid-item'))
  var count = document.getElementById('hit-count')
  var empty = document.getElementById('empty')
  var groups = document.querySelectorAll('.filter-group')

  function match(el, skip) {
    if (skip !== 'topic' && state.topic && (el.dataset.topics || '').split(',').indexOf(state.topic) < 0) return false
    if (skip !== 'type' && state.types.length && state.types.indexOf(el.dataset.type) < 0) return false
    if (skip !== 'stage' && state.stage && el.dataset.stage !== state.stage) return false
    return true
  }

  function syncUI() {
    // 交叉计数：每个选项的数字 = 在其它筛选条件下选它的结果数（omit 自己那一维）
    groups.forEach(function (g) {
      var key = g.dataset.group // 'type' | 'stage'
      g.querySelectorAll('.chip').forEach(function (c) {
        var v = c.dataset.value
        var n = items.filter(function (el) { return match(el, key) && (!v || (key === 'type' ? el.dataset.type === v : el.dataset.stage === v)) }).length
        var ce = c.querySelector('[data-role="count"]')
        if (ce) ce.textContent = n
        c.dataset.disabled = (n === 0 && v !== '') ? 'true' : 'false'
        if (c.dataset.disabled === 'true') c.style.opacity = '.45'
        else c.style.opacity = ''
        var on = (key === 'type') ? (v === '' ? state.types.length === 0 : state.types.indexOf(v) >= 0) : (v === '' ? !state.stage : state.stage === v)
        c.setAttribute('aria-pressed', String(on))
      })
    })
    document.querySelectorAll('.topic-button').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.topic === state.topic))
    })
    var hits = items.filter(function (el) { return match(el) }).length
    count.textContent = hits
    empty.style.display = hits ? 'none' : 'block'
  }

  function apply() {
    items.forEach(function (el) { el.classList.toggle('filtered-out', !match(el)) })
    syncUI()
  }

  document.querySelectorAll('.topic-button').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.dataset.topic
      state.topic = state.topic === v ? '' : v
      apply()
    })
  })
  groups.forEach(function (g) {
    var key = g.dataset.group
    g.querySelectorAll('.chip').forEach(function (c) {
      c.addEventListener('click', function () {
        if (c.dataset.disabled === 'true') return
        var v = c.dataset.value
        if (key === 'type') {
          if (v === '') state.types = []
          else {
            var i = state.types.indexOf(v)
            if (i >= 0) state.types.splice(i, 1); else state.types.push(v) // 多选
          }
        } else {
          state.stage = (state.stage === v) ? '' : v
        }
        apply()
      })
    })
  })

  // 键盘导航：↑↓ 在当前组的可用 chip 间移动，Esc 清空该组
  document.addEventListener('keydown', function (e) {
    var g = e.target.closest ? e.target.closest('.filter-group') : null
    if (!g) return
    if (e.key === 'Escape') {
      var key = g.dataset.group
      if (key === 'type') state.types = []; else state.stage = ''
      apply(); return
    }
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return
    var opts = [].slice.call(g.querySelectorAll('.chip')).filter(function (c) { return c.dataset.disabled !== 'true' })
    if (!opts.length) return
    var i = opts.indexOf(document.activeElement)
    var next = e.key === 'ArrowDown' ? (i < 0 ? 0 : (i + 1) % opts.length) : (i <= 0 ? opts.length - 1 : i - 1)
    e.preventDefault(); opts[next].focus()
  })

  // Topics 横滚箭头 + 边缘渐变
  var list = document.getElementById('topics')
  var lb = document.getElementById('scroll-left')
  var rb = document.getElementById('scroll-right')
  function scrollState() {
    lb.classList.toggle('visible', list.scrollLeft > 0)
    rb.classList.toggle('visible', list.scrollLeft + list.clientWidth < list.scrollWidth - 1)
  }
  if (list && lb && rb) {
    lb.addEventListener('click', function () { list.scrollBy({ left: -160, behavior: 'smooth' }) })
    rb.addEventListener('click', function () { list.scrollBy({ left: 160, behavior: 'smooth' }) })
    list.addEventListener('scroll', scrollState, { passive: true })
    scrollState()
  }
  apply()
})()
</script>
<script src="nav.js"></script>
</body>
</html>
'''

page = page.replace('__TOPICS__', topic_buttons).replace('__CARDS__', '\n'.join(cards))
# 从 garden 回首页一律跳过首屏遮罩（用 query，跨 file:// 页面可靠）
page = page.replace('href="index.html', 'href="index.html?skip=1')
open('garden.html', 'w', encoding='utf-8').write(page)
print('garden.html 重建完成:', len(page), 'bytes,', len(ITEMS), '条目,', len(topics), 'topics')
