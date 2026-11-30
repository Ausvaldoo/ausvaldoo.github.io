<script setup>
import { computed } from 'vue'
import { data as posts } from '../../posts.data.js'
import { data as seriesPosts } from '../../series.data.js'
import GardenNav from './GardenNav.vue'
import GardenReveal from './GardenReveal.vue'

const total = computed(() => posts.length)

// 没有封面图时用几何符号当缩略图，按序轮转，同一形状不连续出现
const GLYPHS = ['◈', '⌁', '△', '✎', '◇', '⁘', '▤', '◫', '⌘', '❖', '⌑', '◐']
const glyphOf = (i) => GLYPHS[i % GLYPHS.length]

const essays = computed(() => posts.slice(0, 6))
const byType = (t) => posts.filter((p) => p.type === t)

const notes = computed(() => byType('note').slice(0, 5))
const patterns = computed(() => byType('pattern').slice(0, 6))
const smidgeons = computed(() => byType('smidgeon').slice(0, 5))

const catCount = computed(() => {
  const m = {}
  for (const p of posts) if (p.category) m[p.category] = (m[p.category] || 0) + 1
  return Object.entries(m).sort((a, b) => b[1] - a[1])
})

const series = computed(() => {
  const m = {}
  for (const p of seriesPosts) if (p.series) m[p.series] = (m[p.series] || 0) + 1
  return Object.entries(m).sort((a, b) => b[1] - a[1] || String(a[0]).localeCompare(String(b[0]), 'zh'))
})

const tagCount = computed(() => new Set(posts.flatMap((p) => p.tags)).size)
const fmt = (d) => String(d || '').replace(/-/g, '.')
// excerpt 本身可能已带省略号，先去掉再接自己的，否则会「…… …」
const clean = (s) => String(s || '').replace(/…$/, '').replace(/\s+/g, ' ').trim()
const pretty = (s) => String(s || '').replace(/_/g, '：')

const sitemap = [
  { href: '/garden', t: '花园目录' },
  { href: '/posts/', t: '全部归档' },
  { href: '/series', t: '系列' },
  { href: '/tags', t: '标签' },
  { href: '/about', t: '关于' }
]
const social = [
  { href: 'https://www.zhihu.com/people/Ausvaldoo', t: '知乎' },
  { href: 'https://github.com/Ausvaldoo', t: 'GitHub' },
  { href: 'https://www.bilibili.com/', t: 'B站' }
]
</script>

<template>
  <div class="g-root">
    <GardenReveal />
    <GardenNav />

    <main class="g-main">
      <!-- 首屏：文字左、4:5 竖图右，与入场门同一张图首尾呼应 -->
      <section class="hero">
        <div class="wrap hero-grid">
          <div>
            <h1>牧神写关于<em class="nb">制度、权力与历史</em>的<br class="br-d" />长文。</h1>
            <p class="lede">
              一座慢慢生长的花园。这里有已经写完的文章、还没想清楚的笔记、反复使用的思考模式，和读过的书。
            </p>
            <p class="role">Designer of neither — just a writer, Currently exploring 政治思想史 &amp; 宪法理论</p>
          </div>

          <figure class="illus">
            <img src="/garden/cover.webp" alt="牧神的花园 · 封面" />
            <figcaption><span>图 01</span>牧神的花园 · 2026</figcaption>
          </figure>
        </div>
      </section>

      <!-- 介绍条 + 硬数字 -->
      <section class="garden">
        <div class="wrap garden-inner">
          <div>
            <h2>The Garden · 关于这座花园</h2>
            <p>
              数字花园是一组不完美的笔记、文章和想法，随着时间慢慢生长。有些已经成形，有些还只是种子。<a href="/garden">从任意一株植物开始读 →</a>
            </p>
          </div>
          <div class="meta-list">
            <span>{{ total }} 篇文章 · {{ series.length }} 个系列</span>
            <span>{{ catCount.length }} 个分类 · {{ tagCount }} 个受控标签</span>
            <span>始于 2026.07 · 持续生长</span>
          </div>
        </div>
      </section>

      <!-- Essays：两列卡片，每篇一个色（色块落在 96px 缩略图上） -->
      <section class="section" id="essays">
        <div class="wrap">
          <div class="section-head">
            <h2>Essays · 长文</h2>
            <span class="count">{{ total }} 篇</span>
          </div>
          <p class="section-desc">每篇处理一个问题，把它的前提、机制和代价拆开，再给出可检验的结论。</p>

          <div class="essays">
            <a v-for="(p, i) in essays" :key="p.url" class="essay" :class="p.palette" :href="p.url">
              <div class="thumb" aria-hidden="true">{{ glyphOf(i) }}</div>
              <div>
                <h3 class="e-title">{{ p.title }}</h3>
                <p class="e-sub">{{ clean(p.excerpt).slice(0, 62) }}…</p>
                <p class="e-meta">Essay · {{ fmt(p.date) }} · {{ p.category }}</p>
              </div>
            </a>
          </div>

          <a class="more" href="/garden">全部 {{ total }} 篇 →</a>
        </div>
      </section>

      <!-- 以下五区：只有写了对应 type 的文章才出现 -->
      <section v-if="notes.length" class="section" id="notes">
        <div class="wrap">
          <div class="section-head">
            <h2>Notes · 笔记</h2>
            <span class="count">{{ notes.length }} 条</span>
          </div>
          <p class="section-desc">松散、开放，不追求结论。记下来是为了以后能接着想。</p>
          <div class="notes">
            <div v-for="p in notes" :key="p.url" class="note" :class="p.palette">
              <a :href="p.url">{{ p.title }}</a>
              <span class="n-meta">Note · {{ fmt(p.date) }}</span>
            </div>
          </div>
        </div>
      </section>

      <section v-if="patterns.length" class="section" id="patterns">
        <div class="wrap">
          <div class="section-head">
            <h2>Patterns · 模式</h2>
            <span class="count">{{ patterns.length }} 条</span>
          </div>
          <p class="section-desc">从自己的观察里提取的论证模式——不是代码里的设计模式。</p>
          <div class="patterns">
            <div v-for="(p, i) in patterns" :key="p.url" class="pattern" :class="p.palette">
              <span class="p-no">P-{{ String(i + 1).padStart(2, '0') }}</span>
              <h3>{{ p.title }}</h3>
              <p>{{ clean(p.excerpt).slice(0, 54) }}…</p>
              <span class="p-meta">Pattern · {{ fmt(p.date) }}</span>
            </div>
          </div>
        </div>
      </section>

      <section v-if="smidgeons.length" class="section" id="smidgeons">
        <div class="wrap">
          <div class="section-head">
            <h2>Smidgeons · 碎片</h2>
            <span class="count">{{ smidgeons.length }} 条</span>
          </div>
          <div class="smidgeons">
            <div v-for="p in smidgeons" :key="p.url" class="smidgeon">
              <span class="s-text"><a :href="p.url">{{ p.title }}</a></span>
              <span class="s-kind">Smidgeon · {{ fmt(p.date) }}</span>
            </div>
          </div>
        </div>
      </section>

      <section class="section" id="topics">
        <div class="wrap">
          <div class="section-head">
            <h2>Topics · 主题</h2>
            <span class="count">{{ catCount.length }} 个分类</span>
          </div>
          <p class="section-desc">一篇只归一个分类——分类是归属，不是标签。想按关键词逛，去<a href="/tags">标签页</a>。</p>
          <div class="cats">
            <a v-for="[c, n] in catCount" :key="c" :href="`/garden?cat=${encodeURIComponent(c)}`">
              <span>{{ c }}</span><b>{{ n }}</b>
            </a>
          </div>
        </div>
      </section>

      <section class="section" id="series">
        <div class="wrap">
          <div class="section-head">
            <h2>Series · 系列</h2>
            <span class="count">{{ series.length }} 个系列</span>
          </div>
          <p class="section-desc">同一个问题写不完，就拆成几篇，按顺序读。</p>
          <div class="series">
            <a v-for="[s, n] in series" :key="s" :href="`/series#ser-${s}`">
              <span>{{ pretty(s) }}</span><b>{{ n }} 篇</b>
            </a>
          </div>
        </div>
      </section>
    </main>

    <!-- 页脚：左订阅/社交/版权/题句，右 sitemap 两列（照 Maggie 的 Footer 结构） -->
    <footer class="footer">
      <div class="footer-content">
        <div>
          <h3>订阅</h3>
          <p class="fsub">写得不勤，但每篇都当一篇写。</p>
          <p class="social-label">Find me</p>
          <div class="social">
            <a v-for="s in social" :key="s.t" :href="s.href" target="_blank" rel="noopener">{{ s.t }}</a>
          </div>
          <span class="copyright">© 2026 牧神的花园</span>
          <p class="colophon">“夏日蓝色的黄昏里，我将走上幽径。” —— 兰波</p>
        </div>

        <ul class="sitemap">
          <li v-for="s in sitemap" :key="s.href"><a :href="s.href">{{ s.t }}</a></li>
        </ul>
      </div>
    </footer>
  </div>
</template>

<style scoped>
.g-main {
  flex: 1;
}
.wrap {
  max-width: 1080px;
  margin: 0 auto;
  padding-inline: clamp(24px, 6vw, 80px);
}

/* ── 首屏 ── */
.hero {
  padding: clamp(64px, 9vw, 120px) 0 clamp(48px, 7vw, 92px);
}
.hero-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.4fr) minmax(220px, 0.72fr);
  gap: clamp(32px, 5vw, 64px);
  align-items: start;
}
.hero h1 {
  margin: 0;
  font-family: var(--font-display);
  font-size: var(--fs-display);
  line-height: 1.12;
  letter-spacing: -0.02em;
  font-weight: 600;
}
/* 词块：中文按字断会把「制度」「权力」拆到两行，整块不可分才不拆词 */
.hero h1 .nb {
  display: inline-block;
}
/* 强调用衬线斜体 + 细字重（原型就是这个处理） */
.hero h1 em {
  font-style: italic;
  color: var(--accent-text);
  font-weight: 400;
}
.hero .lede {
  margin-top: 28px;
  font-size: var(--fs-lead);
  line-height: 1.6;
  color: var(--ink-soft);
  max-width: 46ch;
}
.hero .role {
  margin-top: 20px;
  font-family: var(--font-mono);
  font-size: var(--fs-label);
  color: var(--ink-faint);
}

.illus {
  margin: 0;
}
.illus img {
  display: block;
  width: 100%;
  aspect-ratio: 4 / 5;
  object-fit: cover;
  border-radius: 8px;
  border: 1px solid var(--border);
}
.illus figcaption {
  display: flex;
  gap: 10px;
  margin-top: 10px;
  font-family: var(--font-mono);
  font-size: var(--fs-micro);
  color: var(--ink-faint);
  letter-spacing: 0.06em;
}

/* ── 介绍条 ── */
.garden {
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
  padding: 40px 0;
}
.garden-inner {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 40px;
  align-items: start;
}
.garden h2 {
  margin: 0;
  font-family: var(--font-display);
  font-size: var(--fs-h2);
  font-weight: 600;
}
.garden p {
  margin-top: 12px;
  color: var(--ink-soft);
}
.garden a {
  color: var(--accent-text);
}
.meta-list {
  display: grid;
  gap: 8px;
}
.meta-list span {
  font-family: var(--font-mono);
  font-size: var(--fs-label);
  color: var(--ink-faint);
}

/* ── 分区 ── */
.section {
  padding: clamp(56px, 8vw, 100px) 0;
  border-bottom: 1px solid var(--border);
}
.section:last-of-type {
  border-bottom: 0;
}
.section-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
  margin-bottom: 12px;
}
.section-head h2 {
  margin: 0;
  font-family: var(--font-display);
  font-size: var(--fs-h2);
  font-weight: 600;
}
.count {
  font-family: var(--font-mono);
  font-size: var(--fs-label);
  color: var(--ink-faint);
}
.section-desc {
  color: var(--ink-soft);
  max-width: 54ch;
  margin: 0 0 36px;
}
.section-desc a {
  color: var(--accent-text);
}

/* ── Essays：2 列卡片 ── */
.essays {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 36px 32px;
}
.essay {
  display: grid;
  grid-template-columns: 96px 1fr;
  gap: 18px;
  align-items: start;
  padding: 16px;
  border-radius: 8px;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--ink);
  transition: transform 0.15s ease, border-color 0.15s ease;
}
.essay:hover {
  transform: translateY(-2px);
  border-color: color-mix(in srgb, var(--accent) 45%, var(--border));
  color: var(--ink);
}
/* 每篇一色就落在这块 96px 上：面积够大，一眼能认出「这篇是哪个色」 */
.thumb {
  aspect-ratio: 1;
  border-radius: 6px;
  display: grid;
  place-items: center;
  font-family: var(--font-display);
  font-size: 34px;
  color: var(--accent);
  background: linear-gradient(
    135deg,
    var(--accent-soft),
    color-mix(in srgb, var(--accent) 16%, var(--surface))
  );
  border: 1px solid color-mix(in srgb, var(--accent) 22%, transparent);
}
.e-title {
  margin: 0;
  font-family: var(--font-display);
  font-size: var(--fs-h3);
  line-height: 1.3;
  font-weight: 600;
}
.e-sub {
  margin: 8px 0 0;
  font-size: var(--fs-small);
  color: var(--ink-soft);
  line-height: 1.6;
}
.e-meta {
  margin: 12px 0 0;
  font-family: var(--font-mono);
  font-size: var(--fs-micro);
  color: var(--ink-faint);
  text-transform: uppercase;
  letter-spacing: 0.06em;
}
.more {
  display: inline-block;
  margin-top: 34px;
  font-family: var(--font-ui);
  font-size: var(--fs-small);
  color: var(--accent-text);
}

/* ── Notes / Smidgeons ── */
.notes,
.smidgeons {
  display: grid;
}
.note,
.smidgeon {
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 20px;
  align-items: baseline;
  padding: 14px 0 14px 14px;
  border-bottom: 1px solid var(--border);
  border-left: 2px solid var(--accent);
}
.note a,
.s-text a {
  font-family: var(--font-ui);
  font-size: var(--fs-body);
  color: var(--ink);
}
.n-meta,
.s-kind {
  font-family: var(--font-mono);
  font-size: var(--fs-micro);
  color: var(--ink-faint);
  white-space: nowrap;
}

/* ── Patterns ── */
.patterns {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}
.pattern {
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 22px;
  background: var(--surface);
}
.pattern .p-no {
  font-family: var(--font-mono);
  font-size: var(--fs-micro);
  color: var(--accent-text);
  letter-spacing: 0.1em;
}
.pattern h3 {
  margin: 12px 0 0;
  font-family: var(--font-ui);
  font-size: var(--fs-lead);
  font-weight: 600;
  line-height: 1.3;
}
.pattern p {
  margin: 10px 0 0;
  font-size: var(--fs-small);
  color: var(--ink-soft);
  line-height: 1.6;
}
.pattern .p-meta {
  display: block;
  margin-top: 16px;
  font-family: var(--font-mono);
  font-size: var(--fs-micro);
  color: var(--ink-faint);
}

/* ── 分类 / 系列 ── */
.cats {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0 40px;
}
/* 系列名长短差距大（4 字到 18 字），两列各自换行必然错位，用单列 */
.series {
  display: grid;
  grid-template-columns: 1fr;
}
.cats a,
.series a {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  padding: 13px 0;
  border-bottom: 1px solid var(--border);
  font-family: var(--font-display);
  font-size: var(--fs-body);
  transition: color 0.16s ease, padding-left 0.2s var(--ease-out);
}
.cats a:hover,
.series a:hover {
  color: var(--accent-text);
  padding-left: 6px;
}
.cats b,
.series b {
  font-family: var(--font-mono);
  font-weight: 400;
  font-size: var(--fs-label);
  color: var(--ink-faint);
}

/* ── 页脚 ── */
.footer {
  padding: clamp(56px, 8vw, 96px) 0;
  border-top: 1px solid var(--border);
  margin-top: clamp(72px, 10vw, 130px);
  font-family: var(--font-ui);
}
.footer-content {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 48px;
  max-width: 1080px;
  margin: 0 auto;
  padding-inline: clamp(24px, 6vw, 80px);
}
.footer h3 {
  margin: 0 0 14px;
  font-family: var(--font-display);
  font-size: var(--fs-lead);
  font-weight: 400;
}
.fsub {
  margin: 0;
  font-size: var(--fs-small);
  color: var(--ink-faint);
}
.social-label {
  margin: 22px 0 0;
  font-family: var(--font-mono);
  font-size: var(--fs-micro);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--ink-faint);
}
.social {
  display: flex;
  gap: 18px;
  margin: 10px 0 18px;
}
.social a {
  font-size: var(--fs-small);
  color: var(--ink-soft);
  border-bottom: 1px solid transparent;
  transition: color 0.24s ease, border-color 0.24s ease;
}
.social a:hover {
  color: var(--accent-text);
  border-bottom-color: var(--accent);
}
.copyright {
  display: block;
  margin-top: 8px;
  font-size: var(--fs-label);
  color: var(--ink-faint);
}
.colophon {
  margin: 14px 0 0;
  font-family: var(--font-display);
  font-style: italic;
  font-size: var(--fs-body);
  color: var(--ink-soft);
}
.sitemap {
  list-style: none;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px 28px;
  padding: 0;
  margin: 0;
  align-content: start;
}
.sitemap a {
  display: block;
  font-size: var(--fs-small);
  color: var(--ink-soft);
  transition: color 0.18s ease, padding-left 0.2s var(--ease-out);
}
.sitemap a:hover {
  color: var(--accent-text);
  padding-left: 4px;
}

@media (max-width: 860px) {
  .hero-grid,
  .garden-inner {
    grid-template-columns: 1fr;
  }
  .hero h1 .br-d {
    display: none;
  }
  .essays,
  .patterns {
    grid-template-columns: 1fr;
  }
  .illus {
    display: none;
  }
  .cats {
    grid-template-columns: 1fr;
  }
  .footer-content {
    grid-template-columns: 1fr;
    gap: 36px;
  }
}
</style>
