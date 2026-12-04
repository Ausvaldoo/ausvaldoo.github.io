<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { useRouter, useRoute, useData } from 'vitepress'
import { data as posts } from '../../posts.data.js'
import './garden/tokens.css'
import GardenSearch from './GardenSearch.vue'
import ThemePicker from './ThemePicker.vue'

// 站名：与原型一致。若改回「牧神的笔记」，只改这一处 + config.mts 的 title。
const BRAND = '牧神的花园'

const router = useRouter()
const route = useRoute()
// 原 VitePress 顶栏被整个移除后，主题开关一并消失了 —— 必须在这里补回，
// 否则暗色用户进站就再也没法切回亮色。
const { isDark } = useData()
const toggleDark = () => {
  isDark.value = !isDark.value
}

// ── 内容类型：只有真存在内容的才进目录 ──
// 原型里六区都是硬编码示例，搬进生产不能留假条目。
// 这里按 type 字段实时统计：哪天写了第一篇 note，菜单里就自动多一项。
const TYPE_META = [
  { key: 'essay', label: 'Essays · 长文', desc: '有主张的长篇叙事写作', ic: '✎', href: '/garden?type=essay' },
  { key: 'note', label: 'Notes · 笔记', desc: '还没完全想清楚的东西', ic: '◌', href: '/garden?type=note' },
  { key: 'pattern', label: 'Patterns · 模式', desc: '反复出现的思考骨架', ic: '◇', href: '/garden?type=pattern' },
  { key: 'smidgeon', label: 'Smidgeons · 碎片', desc: '有趣的链接、论文与小念头', ic: '⁘', href: '/garden?type=smidgeon' },
  { key: 'book', label: 'Library · 书库', desc: '读过并推荐的书', ic: '▤', href: '/garden?type=book' },
  { key: 'wish', label: 'Antilibrary · 想读', desc: '想读、或假装读过的书', ic: '◫', href: '/garden?type=wish' },
  { key: 'now', label: 'Now · 近况', desc: '此刻正在做的事', ic: '↗', href: '/garden?type=now' }
]

const typeCount = computed(() => {
  const m = {}
  for (const p of posts) m[p.type] = (m[p.type] || 0) + 1
  return m
})
const liveTypes = computed(() => TYPE_META.filter((t) => typeCount.value[t.key]))

// ── 主题：直接复用现有的 9 个分类，这是真数据 ──
const catCount = computed(() => {
  const m = {}
  for (const p of posts) if (p.category) m[p.category] = (m[p.category] || 0) + 1
  return Object.entries(m).sort((a, b) => b[1] - a[1])
})

// ── 下拉开合：Esc / 点外部 / 换页 都要关 ──
const open = ref(false)
const drawer = ref(false)
const rootEl = ref(null)

/* ⚠️ 2026-12-03 修：GardenNav 依赖 posts.data.js，而 data loader 在客户端
   首次渲染时还没就绪 —— 服务端渲染出完整 <header>，客户端却渲染成
   Comment 占位，hydration 不匹配，**生产构建会把整个导航栏静默丢弃**
   （dev 模式容忍，所以开发时看不出来；基线版同样有此问题）。

   修法：header 本身无条件渲染（两端口径一致），只有依赖数据的
   下拉菜单内容延后到 mounted 之后。这样 hydration 时结构对齐，
   数据到位后再填充菜单。 */
const postsReady = ref(false)
onMounted(() => { postsReady.value = true })

const toggle = () => {
  open.value = !open.value
}
const onDocClick = (e) => {
  if (open.value && rootEl.value && !rootEl.value.contains(e.target)) open.value = false
}
const onKey = (e) => {
  if (e.key === 'Escape') {
    open.value = false
    drawer.value = false
  }
}
watch(() => route.path, () => {
  open.value = false
  drawer.value = false
})

onMounted(() => {
  document.addEventListener('click', onDocClick, true)
  document.addEventListener('keydown', onKey)
})
onUnmounted(() => {
  document.removeEventListener('click', onDocClick, true)
  document.removeEventListener('keydown', onKey)
})

// 随机读一篇：只从成文的长文里抽，避免抽到占位内容
const pickRandom = (e) => {
  e.preventDefault()
  const pool = posts.filter((p) => p.words > 300)
  if (!pool.length) return
  router.go(pool[Math.floor(Math.random() * pool.length)].url)
}
</script>

<template>
  <header class="g-nav" ref="rootEl">
    <div class="g-wrap">
      <a class="g-brand" href="/">
        <img src="/zhihu_avatar.jpg" alt="" />
        <span>
          <span v-for="(c, i) in BRAND" :key="i" class="w" :style="{ '--i': i }">{{ c }}</span>
        </span>
      </a>

      <div class="g-right">
        <div class="g-pop">
          <a class="g-ul" href="/garden"><span>The Garden</span></a>
          <button
            class="g-pop-btn"
            :aria-expanded="open"
            aria-controls="g-mega"
            aria-label="展开花园目录"
            @click="toggle"
          >
            <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M6 9l6 6 6-6" />
            </svg>
          </button>
          <div v-if="postsReady" class="g-mega" :class="{ open }" id="g-mega">
            <p v-if="liveTypes.length > 1" class="g-mega-group">内容类型</p>
            <a v-for="t in liveTypes" :key="t.key" :href="t.href">
              <span class="ic">{{ t.ic }}</span>
              <span class="tt">{{ t.label }}</span>
              <span class="ds">{{ t.desc }}</span>
            </a>
            <p class="g-mega-group">主题</p>
            <a v-for="[c, n] in catCount" :key="c" :href="`/garden?cat=${encodeURIComponent(c)}`">
              <span class="ic">§</span>
              <span class="tt">{{ c }}</span>
              <span class="ds">{{ n }} 篇</span>
            </a>
          </div>
        </div>

        <a class="g-ul" href="#" @click="pickRandom"><span>随机读一篇</span></a>
        <a class="g-ul" href="/about"><span>About</span></a>

        <GardenSearch />

        <ThemePicker />

        <button class="g-theme" :aria-label="isDark ? '切到亮色' : '切到暗色'" :title="isDark ? '切到亮色' : '切到暗色'" @click="toggleDark">
          <svg v-if="!isDark" viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8">
            <circle cx="12" cy="12" r="4.2" />
            <path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.4 5.4l1.6 1.6M17 17l1.6 1.6M18.6 5.4L17 7M7 17l-1.6 1.6" />
          </svg>
          <svg v-else viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8">
            <path d="M20 14.2A8.2 8.2 0 1 1 9.8 4a6.6 6.6 0 0 0 10.2 10.2Z" />
          </svg>
        </button>

        <button class="g-burger" :aria-expanded="drawer" @click="drawer = !drawer" aria-label="切换菜单">
          <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2">
            <path v-if="!drawer" d="M4 7h16M4 12h16M4 17h16" />
            <path v-else d="M6 6l12 12M18 6L6 18" />
          </svg>
        </button>
      </div>
    </div>

    <nav v-if="postsReady" class="g-drawer" :class="{ open: drawer }">
      <a v-for="t in liveTypes" :key="t.key" :href="t.href">{{ t.label }}</a>
      <a v-for="[c, n] in catCount" :key="c" :href="`/garden?cat=${encodeURIComponent(c)}`">
        {{ c }} <span class="g-mono">{{ n }}</span>
      </a>
      <a href="#" @click="pickRandom">随机读一篇</a>
      <a href="/about">About</a>
      <a href="/posts/">全部归档</a>
      <a href="#" @click.prevent="toggleDark">{{ isDark ? '切到亮色' : '切到暗色' }}</a>
    </nav>
  </header>
</template>
