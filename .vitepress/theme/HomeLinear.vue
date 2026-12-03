<script setup>
import { onMounted, computed } from 'vue'
import { data as posts } from '../../posts.data.js'
import { data as seriesPosts } from '../../series.data.js'

const shown = computed(() => posts.slice(0, 12))

const seriesGroups = computed(() => {
  const map = {}
  for (const p of seriesPosts) {
    if (p.series) (map[p.series] ??= []).push(p)
  }
  return Object.entries(map)
    .sort((a, b) => b[1].length - a[1].length || String(a[0]).localeCompare(String(b[0]), 'zh'))
    .map(([name, list]) => ({ name, count: list.length }))
})

const tagEntries = computed(() => {
  const map = {}
  for (const p of posts) for (const t of p.tags) map[t] = (map[t] || 0) + 1
  return Object.entries(map).sort((a, b) => b[1] - a[1])
})

const navItems = [
  { href: '/posts/', label: '文章' },
  { href: '/series', label: '系列' },
  { href: '/tags', label: '标签' },
  { href: '/about', label: '关于' },
]

const mq = computed(() => [
  '牧神的笔记 · 写制度、权力与历史',
  `${posts.length} 篇长文`,
  `${seriesGroups.value.length} 个系列`,
  `${tagEntries.value.length} 个受控标签`,
  '2026.07 — 至今',
])

onMounted(() => {
  const els = Array.from(document.querySelectorAll('.lf-rv'))
  const rm = matchMedia('(prefers-reduced-motion: reduce)').matches
  const showAll = () => els.forEach((e) => e.classList.add('in'))
  if (rm || !('IntersectionObserver' in window)) {
    showAll()
  } else {
    const io = new IntersectionObserver(
      (es) => {
        es.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add('in')
            io.unobserve(e.target)
          }
        })
      },
      { threshold: 0.08, rootMargin: '0px 0px -6% 0px' }
    )
    els.forEach((e) => io.observe(e))
    setTimeout(showAll, 2200)
  }
})
</script>

<template>
  <div class="lf-home">
    <header class="lf-top">
      <div class="lf-wrap">
        <a class="lf-brand" href="/">牧神的笔记<span>写制度、权力与历史</span></a>
        <div class="lf-nav" role="navigation">
          <a v-for="n in navItems" :key="n.href" :href="n.href">{{ n.label }}</a>
        </div>
      </div>
    </header>

    <main>
      <section class="lf-hero">
        <div class="lf-wrap lf-cols">
          <div class="lf-left">
            <h1 class="lf-rv" style="--i: 0">牧神的笔记</h1>
            <div class="lf-poem">
              <p class="lf-rv" style="--i: 1">夏日蓝色的黄昏里</p>
              <p class="lf-rv" style="--i: 2">我将走上幽径</p>
              <p class="lf-rv" style="--i: 3">不顾麦茎刺肤</p>
              <p class="lf-rv" style="--i: 4">漫步地踏青</p>
            </div>
            <p class="lf-lede lf-rv" style="--i: 5">写制度、权力与历史。</p>
            <p class="lf-meta lf-rv" style="--i: 6">
              {{ posts.length }} 篇长文 · {{ seriesGroups.length }} 个系列 · {{ tagEntries.length }} 个主题
            </p>
          </div>

          <div class="lf-right">
            <div class="lf-list">
              <a
                v-for="(p, i) in shown"
                :key="p.url"
                class="lf-row lf-rv"
                :style="{ '--i': i % 6 }"
                :href="p.url"
              >
                <span class="lf-date">{{ p.date }}</span>
                <span class="lf-main">
                  <span class="lf-tt">{{ p.title }}</span>
                  <span v-if="p.excerpt" class="lf-ex">{{ p.excerpt }}</span>
                </span>
                <span class="lf-cat">{{ p.category }}</span>
              </a>
            </div>
          </div>
        </div>
      </section>

      <section class="lf-sec">
        <div class="lf-wrap">
          <div class="lf-prose">
            <p>{{ posts.length }} 篇长文，从 2026 年 7 月写到现在。没有配图，版面由字号、留白与细线构成。</p>
            <p>不追热点，也不做资讯。每篇只处理一个问题：把它的前提、机制和代价拆开，再给出可检验的结论。</p>
          </div>
        </div>
      </section>

      <section class="lf-sec">
        <div class="lf-wrap">
          <h2>系列专题</h2>
          <p class="lf-sub">{{ seriesGroups.length }} 卷</p>
          <div class="lf-series">
            <a
              v-for="(s, si) in seriesGroups"
              :key="s.name"
              class="lf-rv"
              :style="{ '--i': si % 6 }"
              :href="`/series#ser-${s.name}`"
            >
              <span class="lf-sn">{{ s.name }}</span>
              <span class="lf-sc">{{ s.count }} 篇</span>
            </a>
          </div>
        </div>
      </section>

      <section class="lf-sec">
        <div class="lf-wrap">
          <h2>标签</h2>
          <p class="lf-sub">{{ tagEntries.length }} 个受控词</p>
          <div class="lf-tags">
            <a
              v-for="([t, n], ti) in tagEntries"
              :key="t"
              class="lf-rv"
              :style="{ '--i': ti % 6 }"
              :href="`/tags#tag-${t}`"
            >{{ t }}<b>{{ n }}</b></a>
          </div>
        </div>
      </section>
    </main>

    <footer class="lf-footer">
      <div class="lf-wrap lf-fgrid">
        <div class="lf-fcol lf-fleft">
          <div class="lf-fbig" role="navigation">
            <a v-for="n in navItems" :key="n.href" :href="n.href">{{ n.label }}</a>
          </div>
        </div>
        <div class="lf-fcol lf-fcenter">
          <p class="lf-fname">牧神的笔记</p>
          <p class="lf-fdesc">写制度、权力与历史。<br>{{ posts.length }} 篇长文，2026.07 — 至今。</p>
        </div>
        <div class="lf-fcol lf-fright">
          <p class="lf-fnote">全部内容来自 Markdown 原文<br>没有配图，也没有广告</p>
          <p class="lf-copy">© 2026 牧神的笔记</p>
        </div>
      </div>
    </footer>

    <div class="lf-marquee" aria-hidden="true">
      <div class="lf-mq-track">
        <div class="lf-mq-group"><span v-for="(x, i) in mq" :key="'a' + i">{{ x }}</span></div>
        <div class="lf-mq-group"><span v-for="(x, i) in mq" :key="'b' + i">{{ x }}</span></div>
      </div>
    </div>
  </div>
</template>

<style>
body:has(.lf-home) .VPNav,
body:has(.lf-home) .VPFooter,
body:has(.lf-home) .VPSidebar,
body:has(.lf-home) .VPLocalNav,
body:has(.lf-home) .VPBackdrop {
  display: none !important;
}
body:has(.lf-home) .VPPage,
body:has(.lf-home) .vp-doc {
  padding: 0 !important;
  max-width: none !important;
  margin: 0 !important;
}
body:has(.lf-home) {
  background: #f2f1e0 !important;
}

.lf-home {
  --paper: #f2f1e0;
  --ink: #101828;
  --deep: #2c3362;
  --green: #8ec99b;
  --line: rgba(16, 24, 40, 0.16);
  --line-s: rgba(16, 24, 40, 0.34);
  --ease: cubic-bezier(0.4, 0, 0.2, 1);
  --mono: "JetBrains Mono", "Cascadia Code", Consolas, monospace;
  background: var(--paper);
  color: var(--ink);
  font-family: "Helvetica Neue", -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
  font-size: 16px;
  line-height: 1.65;
  padding-bottom: 56px;
  -webkit-font-smoothing: antialiased;
}
.lf-home * {
  box-sizing: border-box;
  border-radius: 0;
}
.lf-wrap {
  max-width: 1120px;
  margin: 0 auto;
  padding: 0 24px;
}

.lf-rv {
  opacity: 0;
  transform: translateY(14px);
}
.lf-rv.in {
  opacity: 1;
  transform: none;
  transition: opacity 0.5s var(--ease), transform 0.5s var(--ease);
  transition-delay: calc(var(--i, 0) * 45ms);
}

.lf-top {
  position: sticky;
  top: 0;
  z-index: 50;
  height: 64px;
  background: var(--paper);
  border-bottom: 1px solid var(--line);
}
.lf-top .lf-wrap {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
}
.lf-brand {
  font-size: 1.25rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  text-decoration: none;
  color: inherit;
}
.lf-brand span {
  font-size: 0.83rem;
  font-weight: 500;
  color: var(--deep);
  margin-left: 10px;
}
.lf-nav {
  display: flex;
  gap: 24px;
  font-size: 0.875rem;
  font-weight: 500;
}
.lf-nav a {
  position: relative;
  padding-bottom: 2px;
  text-decoration: none;
  color: inherit;
}
.lf-nav a::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: 0;
  width: 0;
  height: 1px;
  background: var(--deep);
  transition: width 0.18s var(--ease);
}
.lf-nav a:hover::after {
  width: 100%;
}

.lf-hero {
  padding: 96px 0 64px;
}
.lf-cols {
  display: grid;
  grid-template-columns: minmax(0, 5fr) minmax(0, 7fr);
  gap: 64px;
  align-items: start;
}
.lf-left {
  position: sticky;
  top: 88px;
}
.lf-right {
  min-width: 0;
}
.lf-hero h1 {
  font-size: clamp(2rem, 3.2vw, 2.75rem);
  line-height: 1.04;
  letter-spacing: -0.04em;
  font-weight: 700;
  margin: 0;
}
.lf-poem {
  margin: 28px 0 0;
  font-family: Georgia, "Songti SC", "Noto Serif SC", serif;
  font-size: clamp(20px, 1.9vw, 26px);
  line-height: 1.66;
  color: var(--deep);
}
.lf-poem p {
  margin: 0;
}
.lf-lede {
  margin-top: 28px;
  font-size: 1rem;
  color: var(--deep);
  font-weight: 500;
}
.lf-meta {
  margin-top: 10px;
  font-family: var(--mono);
  font-size: 0.83rem;
  color: var(--deep);
}

.lf-list {
  border-top: 2px solid var(--ink);
}
.lf-row {
  display: grid;
  grid-template-columns: 112px minmax(0, 1fr) 88px;
  gap: 8px 20px;
  padding: 16px 0;
  border-bottom: 1px solid var(--line);
  text-decoration: none;
  color: inherit;
  transition: opacity 0.18s var(--ease);
}
.lf-row:hover {
  opacity: 0.7;
}
.lf-date {
  font-family: var(--mono);
  font-size: 0.8rem;
  color: var(--deep);
}
.lf-main {
  display: block;
  min-width: 0;
}
.lf-tt {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  font-size: 1.0625rem;
  font-weight: 600;
  line-height: 1.45;
  letter-spacing: -0.01em;
}
.lf-ex {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  margin-top: 4px;
  font-size: 0.83rem;
  line-height: 1.7;
  color: var(--deep);
}
.lf-cat {
  font-size: 0.8rem;
  font-family: var(--mono);
  text-align: right;
  color: var(--deep);
}

.lf-sec {
  padding: 56px 0;
  border-top: 1px solid var(--line);
}
.lf-sec h2 {
  font-size: 1.5rem;
  font-weight: 600;
  letter-spacing: -0.02em;
  margin: 0 0 6px;
}
.lf-sub {
  font-family: var(--mono);
  font-size: 0.83rem;
  color: var(--deep);
  margin-bottom: 24px;
}
.lf-prose {
  max-width: 640px;
  font-size: 1.0625rem;
  line-height: 1.8;
}
.lf-prose p + p {
  margin-top: 16px;
}

.lf-series {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0 40px;
}
.lf-series a {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 12px;
  align-items: baseline;
  padding: 14px 0;
  border-bottom: 1px solid var(--line);
  text-decoration: none;
  color: inherit;
}
.lf-sn {
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.4;
  transition: color 0.18s var(--ease);
}
.lf-series a:hover .lf-sn {
  color: var(--deep);
}
.lf-sc {
  font-family: var(--mono);
  font-size: 0.8rem;
  color: var(--deep);
  white-space: nowrap;
}

.lf-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.lf-tags a {
  font-family: var(--mono);
  font-size: 0.8rem;
  padding: 6px 10px;
  border: 1px solid var(--line-s);
  background: transparent;
  text-decoration: none;
  color: inherit;
  transition: background-color 0.18s var(--ease), color 0.18s var(--ease),
    border-color 0.18s var(--ease);
}
.lf-tags a:hover {
  background: var(--ink);
  color: var(--paper);
  border-color: var(--ink);
}
.lf-tags b {
  font-weight: 400;
  opacity: 0.55;
  margin-left: 6px;
}

.lf-footer {
  background: var(--ink);
  color: var(--paper);
  padding: 64px 0 40px;
  margin-top: 64px;
}
.lf-fgrid {
  display: grid;
  grid-template-columns: minmax(180px, 1.2fr) minmax(200px, 1fr) minmax(200px, 1fr);
  gap: 56px;
  align-items: start;
}
.lf-fbig {
  display: grid;
  grid-template-columns: auto auto;
  justify-content: start;
  gap: 8px 40px;
}
.lf-fbig a {
  white-space: nowrap;
  display: inline-block;
  font-size: clamp(1.5rem, 2.1vw, 2.5rem);
  font-weight: 600;
  line-height: 1.05;
  letter-spacing: -0.03em;
  text-decoration: none;
  color: inherit;
  transition: color 0.18s var(--ease);
}
.lf-fbig a:hover {
  color: var(--green);
}
.lf-fcenter {
  text-align: center;
}
.lf-fright {
  text-align: right;
}
.lf-fname {
  font-size: 1.25rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  margin: 0;
}
.lf-fdesc {
  margin-top: 10px;
  font-size: 0.875rem;
  line-height: 1.7;
  color: var(--green);
}
.lf-fnote {
  font-size: 0.8125rem;
  line-height: 1.7;
  opacity: 0.62;
}
.lf-copy {
  margin-top: 16px;
  font-family: var(--mono);
  font-size: 0.75rem;
  opacity: 0.45;
}

.lf-marquee {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  height: 52px;
  z-index: 40;
  background: var(--deep);
  color: var(--paper);
  overflow: hidden;
  display: flex;
  align-items: center;
}
.lf-mq-track {
  display: flex;
  width: max-content;
  animation: lf-mq 30s linear infinite;
}
.lf-mq-group {
  display: flex;
  flex-shrink: 0;
  gap: 40px;
  padding-right: 40px;
  font-family: var(--mono);
  font-size: 0.75rem;
  letter-spacing: 0.12em;
  white-space: nowrap;
}
@keyframes lf-mq {
  to {
    transform: translateX(-50%);
  }
}

@media (max-width: 900px) {
  .lf-hero {
    padding: 64px 0 40px;
  }
  .lf-cols {
    grid-template-columns: 1fr;
    gap: 40px;
  }
  .lf-left {
    position: static;
  }
  .lf-row {
    grid-template-columns: 1fr;
    gap: 4px;
  }
  .lf-cat {
    text-align: left;
  }
  .lf-series {
    grid-template-columns: 1fr;
  }
  .lf-fgrid {
    grid-template-columns: 1fr;
    gap: 32px;
  }
  .lf-fcenter,
  .lf-fright {
    text-align: left;
  }
  .lf-nav {
    display: none;
  }
}
@media (prefers-reduced-motion: reduce) {
  .lf-rv {
    opacity: 1;
    transform: none;
  }
  .lf-mq-track {
    animation: none;
  }
}
</style>
