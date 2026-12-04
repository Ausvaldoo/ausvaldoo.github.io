<script setup>
import { ref, computed, watch, nextTick, onMounted, onUnmounted } from 'vue'
import { data as posts } from '../../posts.data.js'

/* 花园搜索。
   为什么不用 VitePress 自带的 local search：花园版把整个 VPNav 移除了，
   搜索组件随之卸载，Ctrl+K 也一并失效 —— 这是换壳时最容易漏掉的功能倒退。
   106 篇的数据量，客户端过滤足够，不必再养一份索引。 */

const open = ref(false)
const q = ref('')
const active = ref(0)
const inp = ref(null)

const KEY = 'garden-search-open'

// 空查询时给「最近 5 篇」，不是给空白 —— 打开就能读，比一句提示有用
const results = computed(() => {
  const k = q.value.trim().toLowerCase()
  if (!k) return posts.slice(0, 5)
  return posts
    .filter(
      (p) =>
        p.title.toLowerCase().includes(k) ||
        p.excerpt.toLowerCase().includes(k) ||
        p.category.toLowerCase().includes(k) ||
        p.tags.some((t) => String(t).toLowerCase().includes(k))
    )
    .slice(0, 20)
})

// 安全高亮：不拼 innerHTML，按命中位置切三段渲染
function parts(text) {
  const s = String(text || '')
  const k = q.value.trim()
  if (!k) return [s, '', '']
  const i = s.toLowerCase().indexOf(k.toLowerCase())
  if (i < 0) return [s, '', '']
  return [s.slice(0, i), s.slice(i, i + k.length), s.slice(i + k.length)]
}

async function show() {
  open.value = true
  q.value = ''
  active.value = 0
  await nextTick()
  inp.value?.focus()
}
function close() {
  open.value = false
}
function onKeydown(e) {
  // Ctrl/Cmd+K 或 / 唤起；输入框内不拦 /
  const tag = (e.target?.tagName || '').toUpperCase()
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
    e.preventDefault()
    open.value ? close() : show()
    return
  }
  if (e.key === '/' && tag !== 'INPUT' && tag !== 'TEXTAREA') {
    e.preventDefault()
    show()
    return
  }
  if (!open.value) return
  if (e.key === 'Escape') close()
  if (e.key === 'ArrowDown') {
    e.preventDefault()
    active.value = Math.min(active.value + 1, results.value.length - 1)
  }
  if (e.key === 'ArrowUp') {
    e.preventDefault()
    active.value = Math.max(active.value - 1, 0)
  }
  if (e.key === 'Enter') {
    const p = results.value[active.value]
    if (p) location.href = p.url
  }
}
watch(q, () => { active.value = 0 })

onMounted(() => {
  document.addEventListener('keydown', onKeydown)
  // 顶栏按钮通过自定义事件唤起，避免用 provide/inject 绕一圈
  window.addEventListener(KEY, show)
})
onUnmounted(() => {
  document.removeEventListener('keydown', onKeydown)
  window.removeEventListener(KEY, show)
})

defineExpose({ show })
</script>

<template>
  <button class="g-search-btn" aria-label="搜索文章" title="搜索（Ctrl+K）" @click="show">
    <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8">
      <circle cx="11" cy="11" r="6.5" />
      <path d="M16 16l4.5 4.5" />
    </svg>
  </button>

  <!-- ⚠️ 2026-12-03：原目标是 ".g-root"，而本组件本身就渲染在 .g-root 内部 ——
       传送到自己所在的祖先容器，SSR 时目标尚未就绪，客户端 hydration 解析失败，
       连带整个父组件 GardenNav 渲染成空注释，生产构建下首页导航栏整个消失
       （dev 模式容忍，所以开发时看不出来）。
       .gs-root 是 position:fixed 全屏覆盖，传送到 body 完全等价。 -->
  <Teleport to="body" defer>
    <Transition name="gs">
      <div v-if="open" class="gs-root" role="dialog" aria-modal="true" aria-label="搜索文章">
        <div class="gs-mask" @click="close"></div>
        <div class="gs-panel">
          <div class="gs-head">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8">
              <circle cx="11" cy="11" r="6.5" />
              <path d="M16 16l4.5 4.5" />
            </svg>
            <input
              ref="inp"
              v-model="q"
              type="search"
              placeholder="搜标题、摘要、标签、分类…"
              autocomplete="off"
              spellcheck="false"
            />
            <kbd>Esc</kbd>
          </div>

          <p class="gs-label">{{ q.trim() ? `找到 ${results.length} 篇` : '最近更新' }}</p>

          <ul v-if="results.length" class="gs-list">
            <li v-for="(p, i) in results" :key="p.url" :class="{ on: i === active }">
              <a :href="p.url" @mouseenter="active = i">
                <span class="gs-tt">
                  <template v-for="(seg, si) in parts(p.title)" :key="si">
                    <mark v-if="si === 1">{{ seg }}</mark>
                    <template v-else>{{ seg }}</template>
                  </template>
                </span>
                <span class="gs-meta">
                  {{ p.date }} · {{ p.category }}
                  <template v-if="p.tags.length"> · {{ p.tags.join(' / ') }}</template>
                </span>
              </a>
            </li>
          </ul>
          <p v-else class="gs-empty">没有匹配的篇目。换个词，或者去<a href="/garden">花园目录</a>里翻。</p>

          <div class="gs-foot">
            <span><kbd>↑</kbd><kbd>↓</kbd> 选择</span>
            <span><kbd>Enter</kbd> 打开</span>
            <span><kbd>/</kbd> 或 <kbd>Ctrl</kbd>+<kbd>K</kbd> 唤起</span>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<style scoped>
.g-search-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  padding: 0;
  background: none;
  border: 0;
  border-radius: 50%;
  color: var(--ink-soft);
  cursor: pointer;
  transition: color 0.18s ease, background 0.18s ease;
}
.g-search-btn:hover {
  color: var(--accent-text);
  background: var(--surface-warm);
}

.gs-root {
  position: fixed;
  inset: 0;
  z-index: 300;
  display: flex;
  justify-content: center;
  align-items: flex-start;
  padding: clamp(48px, 12vh, 120px) 20px 20px;
}
.gs-mask {
  position: absolute;
  inset: 0;
  background: rgb(24 22 20 / 0.5);
  backdrop-filter: blur(3px);
}
.gs-panel {
  position: relative;
  width: min(660px, 100%);
  max-height: 78vh;
  display: flex;
  flex-direction: column;
  background: var(--surface);
  border: 1px solid var(--border);
  box-shadow: 0 30px 70px -30px rgb(0 0 0 / 0.45);
  font-family: var(--font-ui);
}
html.dark .gs-mask {
  background: rgb(0 0 0 / 0.62);
}

.gs-head {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 18px;
  border-bottom: 1px solid var(--border);
  color: var(--ink-faint);
}
.gs-head input {
  flex: 1;
  border: 0;
  outline: none;
  background: none;
  font-family: var(--font-ui);
  font-size: var(--fs-body);
  color: var(--ink);
}
.gs-head input::placeholder {
  color: var(--ink-faint);
}
.gs-head input::-webkit-search-cancel-button {
  display: none;
}
.gs-head kbd,
.gs-foot kbd {
  font-family: var(--font-mono);
  font-size: var(--fs-micro);
  padding: 2px 6px;
  border: 1px solid var(--border);
  border-radius: 3px;
  color: var(--ink-faint);
  background: var(--bg);
}

.gs-label {
  margin: 0;
  padding: 14px 18px 6px;
  font-family: var(--font-mono);
  font-size: var(--fs-label);
  letter-spacing: 0.08em;
  color: var(--ink-faint);
}

.gs-list {
  list-style: none;
  margin: 0;
  padding: 0 0 8px;
  overflow-y: auto;
  flex: 1;
}
.gs-list a {
  display: block;
  padding: 12px 18px;
  border-left: 2px solid transparent;
  transition: background 0.14s ease, border-color 0.14s ease;
}
.gs-list li.on a {
  background: var(--surface-warm);
  border-left-color: var(--accent);
}
.gs-tt {
  display: block;
  font-family: var(--font-display);
  font-size: var(--fs-body);
  font-weight: 600;
  line-height: 1.5;
  color: var(--ink);
}
.gs-tt mark {
  background: color-mix(in srgb, var(--accent) 32%, transparent);
  color: inherit;
  padding: 0 1px;
}
.gs-meta {
  display: block;
  margin-top: 3px;
  font-family: var(--font-mono);
  font-size: var(--fs-label);
  color: var(--ink-faint);
}
.gs-empty {
  margin: 0;
  padding: 18px;
  color: var(--ink-soft);
  font-size: var(--fs-small);
}
.gs-empty a {
  color: var(--accent-text);
}
.gs-foot {
  display: flex;
  gap: 18px;
  padding: 10px 18px;
  border-top: 1px solid var(--border);
  font-size: var(--fs-micro);
  color: var(--ink-faint);
  flex-wrap: wrap;
}

.gs-enter-active,
.gs-leave-active {
  transition: opacity 0.16s ease;
}
.gs-enter-active .gs-panel {
  transition: transform 0.22s cubic-bezier(0.23, 1, 0.32, 1);
}
.gs-enter-from,
.gs-leave-to {
  opacity: 0;
}
.gs-enter-from .gs-panel {
  transform: translateY(-8px) scale(0.99);
}
</style>
