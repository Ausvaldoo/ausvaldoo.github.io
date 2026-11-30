<script setup>
import { computed } from 'vue'
import { data as posts } from '../../posts.data.js'
import { data as seriesPosts } from '../../series.data.js'
import GardenNav from './GardenNav.vue'

const total = computed(() => posts.length)

// 首屏右侧那株「刚长出来」的：取最新一篇当引子，不做假插画位。
const latest = computed(() => posts[0])

// Essays：最新 6 篇。原型是 4 篇硬编码，这里接真数据。
const essays = computed(() => posts.slice(0, 6))

const catCount = computed(() => {
  const m = {}
  for (const p of posts) if (p.category) m[p.category] = (m[p.category] || 0) + 1
  return Object.entries(m).sort((a, b) => b[1] - a[1])
})

// 系列：按篇数排，与 /series 页同一排序语义
const series = computed(() => {
  const m = {}
  for (const p of seriesPosts) if (p.series) m[p.series] = (m[p.series] || 0) + 1
  return Object.entries(m).sort((a, b) => b[1] - a[1] || String(a[0]).localeCompare(String(b[0]), 'zh'))
})

// 只渲染真有内容的容器：写了第一篇 note 那天，这块自己长出来
const noteish = computed(() =>
  posts.filter((p) => ['note', 'pattern', 'smidgeon'].includes(p.type)).slice(0, 4)
)

const tagCount = computed(() => new Set(posts.flatMap((p) => p.tags)).size)

const fmt = (d) => String(d || '').replace(/-/g, '.')
// 摘要来自正文洗净后的纯文本，仍可能带换行/多余空格，展示前再压平一次
const clean = (s) => String(s || '').replace(/\s+/g, ' ').trim()
// 数据里有用下划线连接副标题的系列（「改革的代价_伊朗五十年五论」），
// 显示换成全角冒号；href 仍用原名，因为 /series 的锚点是 ser-<原名>
const pretty = (s) => String(s || '').replace(/_/g, '：')
</script>

<template>
  <div class="g-root">
    <GardenNav />

    <main class="g-main">
      <!-- 首屏：一句话说清这是什么地方，右边放最新一篇当引子 -->
      <section class="g-hero">
        <div class="g-wrap g-hero-grid">
          <div class="g-hero-l">
            <!-- 断行手控：中文按字断会把「制度」「历史」拆成两半。
                 桌面强制断在「关于」之后（两行：5 字 / 11 字），
                 移动端去掉 br 让 balance 自然断（40px 字号下 11 字放不下）。 -->
            <h1>牧神写关于<br class="br-desk" /><span class="nb"><em>制度、权力与历史</em></span><span class="nb">的长文。</span></h1>
            <p class="lede">
              一座慢慢生长的花园。这里有已经写完的文章、还没想清楚的笔记、反复使用的思考模式，和读过的书。
            </p>
            <p class="role g-mono">
              Just a writer · 正在研究政治思想史 &amp; 宪法理论
            </p>
          </div>

          <a v-if="latest" class="g-sprout" :href="latest.url">
            <span class="g-mono">最新 · {{ fmt(latest.date) }}</span>
            <strong>{{ latest.title }}</strong>
            <span class="sx">{{ clean(latest.excerpt).slice(0, 58) }}…</span>
            <span class="sm g-mono">{{ latest.category }} · {{ latest.words }} 字</span>
          </a>
        </div>
      </section>

      <!-- 关于这座花园 + 硬数字 -->
      <section class="g-intro">
        <div class="g-wrap g-intro-grid">
          <div>
            <h2>The Garden · 关于这座花园</h2>
            <p>
              数字花园是一组不完美的笔记、文章和想法，随着时间慢慢生长。有些已经成形，有些还只是种子。
              <a href="/garden">从任意一株植物开始读 →</a>
            </p>
          </div>
          <div class="g-meta">
            <span>{{ total }} 篇文章 · {{ series.length }} 个系列</span>
            <span>{{ catCount.length }} 个分类 · {{ tagCount }} 个受控标签</span>
            <span>始于 2026.07 · 持续生长</span>
          </div>
        </div>
      </section>

      <!-- 长文：真数据，最新 6 篇 -->
      <section class="g-sec" id="essays">
        <div class="g-wrap">
          <div class="g-sec-head">
            <h2>Essays · 长文</h2>
            <span class="g-mono">有主张的长篇叙事写作</span>
          </div>
          <p class="g-sec-desc">每篇处理一个问题，把它的前提、机制和代价拆开，再给出可检验的结论。</p>

          <div class="g-essays">
            <a v-for="p in essays" :key="p.url" class="g-row" :class="p.palette" :href="p.url">
              <span class="r-date g-mono">{{ fmt(p.date) }}</span>
              <span class="r-main">
                <span class="r-tt">{{ p.title }}</span>
                <span class="r-ex">{{ clean(p.excerpt).slice(0, 86) }}…</span>
              </span>
              <span class="r-cat g-mono">{{ p.category }}</span>
            </a>
          </div>

          <a class="g-more" href="/garden">全部 {{ total }} 篇 →</a>
        </div>
      </section>

      <!-- 笔记类：目前为空，不渲染。写了就有了。 -->
      <section v-if="noteish.length" class="g-sec">
        <div class="g-wrap">
          <div class="g-sec-head">
            <h2>Notes · 笔记</h2>
            <span class="g-mono">还没完全想清楚的东西</span>
          </div>
          <div class="g-essays">
            <a v-for="p in noteish" :key="p.url" class="g-row" :class="p.palette" :href="p.url">
              <span class="r-date g-mono">{{ fmt(p.date) }}</span>
              <span class="r-main"><span class="r-tt">{{ p.title }}</span></span>
              <span class="r-cat g-mono">{{ p.type }}</span>
            </a>
          </div>
        </div>
      </section>

      <!-- 主题：9 个分类，全部真数据 -->
      <section class="g-sec">
        <div class="g-wrap">
          <div class="g-sec-head">
            <h2>Topics · 主题</h2>
            <span class="g-mono">{{ catCount.length }} 个分类</span>
          </div>
          <p class="g-sec-desc">一篇只归一个分类——分类是归属，不是标签。想按关键词逛，去<a href="/tags">标签页</a>。</p>
          <div class="g-cats">
            <a v-for="[c, n] in catCount" :key="c" :href="`/garden?cat=${encodeURIComponent(c)}`">
              <span>{{ c }}</span><b class="g-mono">{{ n }}</b>
            </a>
          </div>
        </div>
      </section>

      <!-- 系列：14 个，这是本站独有的维度，Maggie 没有 -->
      <section class="g-sec">
        <div class="g-wrap">
          <div class="g-sec-head">
            <h2>Series · 系列</h2>
            <span class="g-mono">{{ series.length }} 个系列</span>
          </div>
          <p class="g-sec-desc">同一个问题写不完，就拆成几篇，按顺序读。</p>
          <div class="g-series">
            <a v-for="[s, n] in series" :key="s" :href="`/series#ser-${s}`">
              <span>{{ pretty(s) }}</span><b class="g-mono">{{ n }} 篇</b>
            </a>
          </div>
        </div>
      </section>
    </main>

    <footer class="g-footer">
      <div class="g-wrap">
        <div class="fb">
          <a href="/garden">The Garden</a>
          <a href="/posts/">归档</a>
          <a href="/series">系列</a>
          <a href="/tags">标签</a>
          <a href="/about">关于</a>
        </div>
        <div class="fn">
          <strong>牧神的花园</strong>
          写制度、权力与历史。<br />{{ total }} 篇长文，2026.07 — 至今。
        </div>
        <div class="fc">
          <strong>关于内容</strong>
          全部来自 Markdown 原文<br />没有配图，也没有广告<br />© 2026 牧神的笔记
        </div>
      </div>
    </footer>
  </div>
</template>

<style scoped>
.g-main {
  flex: 1;
}

/* ── 首屏 ── */
.g-hero {
  padding: clamp(56px, 9vw, 120px) 0 clamp(40px, 6vw, 72px);
}
.g-hero-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.55fr) minmax(240px, 0.75fr);
  gap: clamp(32px, 5vw, 72px);
  align-items: end;
}
.g-hero h1 {
  font-family: var(--font-display);
  font-size: var(--fs-display);
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  margin: 0;
  /* balance 让断行按语义均分，避免「文。」这种单字孤行（原型实测的毛病） */
  text-wrap: balance;
  max-width: 20em;
}
.g-hero h1 em {
  font-style: normal;
  color: var(--accent-text);
  /* 强调用「下划细线」而不是渐变块：花的钱少，克制得住 */
  box-shadow: inset 0 -0.12em 0 color-mix(in srgb, var(--accent) 22%, transparent);
}
.g-hero h1 .br-desk {
  display: inline;
}
/* 词块保护：中文自然断行会拆开「制度」「历史」这种词。
   每个 .nb 是一个不可再分的单元，浏览器只能在块与块之间换行。 */
.g-hero h1 .nb {
  display: inline-block;
}
.g-hero .lede {
  margin: clamp(20px, 3vw, 30px) 0 0;
  font-size: var(--fs-lead);
  line-height: 1.75;
  color: var(--ink-soft);
  max-width: 30em;
}
.g-hero .role {
  margin: 18px 0 0;
}

/* 首屏右侧：最新一篇当引子。不用占位图，直接给真内容。 */
.g-sprout {
  display: block;
  padding: 22px 22px 20px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 2px solid var(--accent);
  transition: transform 0.24s var(--ease-out), box-shadow 0.24s var(--ease-out);
}
.g-sprout:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px -18px rgb(0 0 0 / 0.35);
  color: inherit;
}
.g-sprout strong {
  display: block;
  margin: 8px 0 10px;
  font-family: var(--font-display);
  font-size: var(--fs-lead);
  font-weight: 600;
  line-height: 1.45;
}
.g-sprout .sx {
  display: block;
  font-size: var(--fs-small);
  line-height: 1.75;
  color: var(--ink-soft);
}
.g-sprout .sm {
  display: block;
  margin-top: 14px;
  padding-top: 12px;
  border-top: 1px solid var(--border);
}

/* ── 关于 + 数字 ── */
.g-intro {
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
  background: var(--surface);
  padding: clamp(32px, 4vw, 48px) 0;
}
.g-intro-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.4fr) minmax(200px, 0.7fr);
  gap: clamp(24px, 4vw, 64px);
  align-items: start;
}
.g-intro h2 {
  font-family: var(--font-display);
  font-size: var(--fs-h3);
  font-weight: 600;
  margin: 0 0 12px;
}
.g-intro p {
  margin: 0;
  color: var(--ink-soft);
  font-size: var(--fs-body);
  line-height: 1.85;
}
.g-intro a {
  color: var(--accent-text);
  border-bottom: 1px solid color-mix(in srgb, var(--accent) 35%, transparent);
}
.g-meta {
  display: grid;
  gap: 8px;
  font-family: var(--font-mono);
  font-size: var(--fs-label);
  color: var(--ink-faint);
}

/* ── 通用区块 ── */
.g-sec {
  padding: clamp(40px, 6vw, 72px) 0;
  border-bottom: 1px solid var(--border);
}
.g-sec:last-of-type {
  border-bottom: 0;
}
.g-sec-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
}
.g-sec-head h2 {
  font-family: var(--font-display);
  font-size: var(--fs-h2);
  font-weight: 700;
  letter-spacing: -0.01em;
  margin: 0;
}
.g-sec-desc {
  margin: 12px 0 0;
  max-width: 38em;
  color: var(--ink-soft);
  line-height: 1.85;
}
.g-sec-desc a {
  color: var(--accent-text);
}

/* ── 文章行：日期 / 标题摘要 / 分类 ── */
.g-essays {
  margin-top: 26px;
  border-top: 1px solid var(--ink);
}
.g-row {
  display: grid;
  grid-template-columns: 92px minmax(0, 1fr) 104px;
  gap: 6px 20px;
  align-items: baseline;
  padding: 18px 0 18px 14px;
  border-bottom: 1px solid var(--border);
  /* 每篇自己的强调色：左侧一道 2px 竖线，日期同色。
     颜色由 .pal-XX 提供（palettes.css），这里只消费，不硬编码。 */
  border-left: 2px solid var(--accent);
  transition: background 0.16s ease, border-left-width 0.16s ease;
}
.g-row:hover {
  background: var(--surface);
  color: inherit;
}
.g-row .r-date {
  color: var(--accent-text);
}
.g-row .r-main {
  display: block;
  min-width: 0;
}
.g-row .r-tt {
  display: block;
  font-family: var(--font-display);
  font-size: var(--fs-body);
  font-weight: 600;
  line-height: 1.5;
}
.g-row .r-ex {
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
  overflow: hidden;
  margin-top: 4px;
  font-size: var(--fs-small);
  line-height: 1.7;
  color: var(--ink-faint);
}
.g-row .r-cat {
  text-align: right;
  padding-right: 8px;
}
.g-more {
  display: inline-block;
  margin-top: 24px;
  font-family: var(--font-ui);
  font-size: var(--fs-small);
  color: var(--accent-text);
  border-bottom: 1px solid color-mix(in srgb, var(--accent) 35%, transparent);
  padding-bottom: 2px;
}

/* ── 分类 / 系列：词带，两列 ── */
.g-cats,
.g-series {
  margin-top: 22px;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0 clamp(24px, 4vw, 56px);
}
.g-cats a,
.g-series a {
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
.g-cats a:hover,
.g-series a:hover {
  color: var(--accent-text);
  padding-left: 6px;
}
.g-cats b,
.g-series b {
  font-weight: 400;
  color: var(--ink-faint);
}

@media (max-width: 860px) {
  .g-hero h1 .br-desk {
    display: none;
  }
  .g-hero-grid,
  .g-intro-grid {
    grid-template-columns: 1fr;
  }
  .g-hero-grid {
    align-items: start;
  }
  .g-row {
    grid-template-columns: 1fr;
    gap: 4px;
    padding: 16px 0;
  }
  .g-row .r-cat {
    text-align: left;
    padding-right: 0;
  }
  .g-cats,
  .g-series {
    grid-template-columns: 1fr;
  }
}
</style>
