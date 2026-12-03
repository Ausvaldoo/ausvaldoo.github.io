<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'

/* 五套纸墨主题。色值必须与 custom.css 里的 data-theme 块保持一致 ——
   这里只是给按钮画预览色，真正的颜色由 CSS 决定。 */
/* 9 套 = 电子杂志 5 套（换纸墨）+ 瑞士风 4 套（灰阶固定、只换锚点色）。
   swatch 里给的是「纸底色 + 强调色」两个点，能一眼看出区别 ——
   瑞士风四套纸底相同，靠第二个点（accent）区分。 */
const GROUPS = [
  {
    name: '电子杂志',
    items: [
      { id: '', label: '靛蓝瓷', paper: '#f1f3f5', ink: '#0a1f3d', accent: '#943820' },
      { id: 'ink-classic', label: '墨水经典', paper: '#f1efea', ink: '#0a0a0b', accent: '#943820' },
      { id: 'forest-ink', label: '森林墨', paper: '#f5f1e8', ink: '#1a2e1f', accent: '#943820' },
      { id: 'kraft-paper', label: '牛皮纸', paper: '#eedfc7', ink: '#2a1e13', accent: '#943820' },
      { id: 'dune', label: '沙丘', paper: '#f0e6d2', ink: '#1f1a14', accent: '#943820' }
    ]
  },
  {
    name: '瑞士风',
    items: [
      { id: 'ikb', label: '克莱因蓝', paper: '#fafaf8', ink: '#0a0a0a', accent: '#002fa7' },
      { id: 'lemon', label: '柠檬黄', paper: '#fafaf8', ink: '#0a0a0a', accent: '#ffd500' },
      { id: 'lemon-green', label: '柠檬绿', paper: '#fafaf8', ink: '#0a0a0a', accent: '#c5e803' },
      { id: 'safety-orange', label: '安全橙', paper: '#fafaf8', ink: '#0a0a0a', accent: '#ff6b35' }
    ]
  }
]

const ALL = GROUPS.flatMap((g) => g.items)
const currentItem = computed(() => ALL.find((t) => t.id === current.value) || ALL[0])

const open = ref(false)
const current = ref('')
const root = ref(null)

const apply = (id) => {
  if (id) document.documentElement.setAttribute('data-theme', id)
  else document.documentElement.removeAttribute('data-theme')
  current.value = id
  try { localStorage.setItem('paper-theme', id) } catch {}
  open.value = false
}

/* 点外部关闭。用 capture 阶段，避免被 VitePress 的导航事件吞掉。 */
const onDocClick = (e) => {
  if (root.value && !root.value.contains(e.target)) open.value = false
}

onMounted(() => {
  try {
    const saved = localStorage.getItem('paper-theme') || ''
    if (saved) apply(saved)
  } catch {}
  document.addEventListener('click', onDocClick, true)
})

onBeforeUnmount(() => document.removeEventListener('click', onDocClick, true))
</script>

<template>
  <div ref="root" class="theme-picker">
    <button
      class="tp-trigger"
      :aria-expanded="open"
      aria-label="切换纸墨主题"
      @click="open = !open"
    >
      <span
        class="tp-dot"
        :style="{
          background: currentItem.paper,
          borderColor: currentItem.accent
        }"
      ></span>
    </button>

    <div v-if="open" class="tp-menu">
      <template v-for="(g, gi) in GROUPS" :key="g.name">
        <div v-if="gi > 0" class="tp-sep"></div>
        <div class="tp-group">{{ g.name }}</div>
        <button
          v-for="t in g.items"
          :key="t.id"
          class="tp-item"
          :class="{ active: current === t.id }"
          @click="apply(t.id)"
        >
          <span class="tp-swatch" :style="{ background: t.paper, borderColor: t.ink }">
            <span class="tp-ink" :style="{ background: t.accent }"></span>
          </span>
          <span class="tp-name">{{ t.label }}</span>
          <span v-if="current === t.id" class="tp-check">✓</span>
        </button>
      </template>
    </div>
  </div>
</template>

<style scoped>
.theme-picker {
  position: relative;
  display: flex;
  align-items: center;
  margin-right: 4px;
}

.tp-trigger {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border: none;
  background: transparent;
  cursor: pointer;
  border-radius: 6px;
  transition: background-color 0.2s ease;
}
.tp-trigger:hover {
  background: var(--vp-c-bg-soft);
}

/* 触发按钮就是一个"当前主题"的小色片 */
.tp-dot {
  width: 15px;
  height: 15px;
  border-radius: 50%;
  border: 2px solid currentColor;
  box-sizing: border-box;
}

.tp-menu {
  position: absolute;
  top: calc(100% + 8px);
  right: 0;
  min-width: 190px;
  padding: 6px;
  background: var(--vp-c-bg-elv);
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
  z-index: 100;
}

.tp-item {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  padding: 7px 9px;
  border: none;
  background: transparent;
  border-radius: 5px;
  cursor: pointer;
  font-size: 13px;
  color: var(--vp-c-text-1);
  text-align: left;
  transition: background-color 0.15s ease;
}
.tp-item:hover {
  background: var(--vp-c-bg-soft);
}
.tp-item.active {
  font-weight: 600;
}

/* 色片：底色 + 中间一小块文字色，两色并置能一眼看出主题 */
.tp-swatch {
  position: relative;
  width: 26px;
  height: 18px;
  border-radius: 3px;
  border: 1px solid;
  box-sizing: border-box;
  flex: none;
}
.tp-ink {
  position: absolute;
  left: 4px;
  bottom: 4px;
  width: 12px;
  height: 2px;
  border-radius: 1px;
}

.tp-name {
  flex: 1;
  white-space: nowrap;
}

.tp-group {
  padding: 8px 9px 4px;
  font-size: 11px;
  color: var(--vp-c-text-3);
  letter-spacing: 0.06em;
}

.tp-sep {
  height: 1px;
  margin: 4px 6px;
  background: var(--vp-c-divider);
}

.tp-check {
  font-size: 12px;
  color: var(--vp-c-brand-1);
}

/* 手机上导航栏空间紧，只留色片不留菜单展开（VitePress 会收进抽屉） */
@media (max-width: 768px) {
  .theme-picker { display: none; }
}
</style>
