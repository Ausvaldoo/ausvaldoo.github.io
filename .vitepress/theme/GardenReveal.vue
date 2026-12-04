<script setup>
import { ref, onMounted, onUnmounted } from 'vue'

/* 入场门：图 + 兰波《感觉》四行 + 署名，任意手势揭起。
   时间线照原型（也是 linearfestivals EventHero 的一手参数）：
     图 0→1100ms 自下而上长出（clip-path inset 100%→0 + scale 1.2→1）
     诗 650ms 起，每行 +50ms，词从掩码下方升起
     署名 1050ms 浮现
   三段是【叠压】不是排队，所以总时长约 1.7s，不是三者相加。

   只在本次会话首次进入时播一次：从文章页点回首页不该再看一遍诗。 */

let entered = false // 模块级：同一 JS 实例内只播一次（与 index.mjs 的 poemRisen 同理）

const show = ref(!entered)
const play = ref(false)
const armed = ref(false)
const out = ref(false)

let timers = []
const after = (ms, fn) => timers.push(setTimeout(fn, ms))

const leave = () => {
  if (out.value) return
  out.value = true
  entered = true
  after(950, () => { show.value = false })
  cleanup()
}

const onWheel = (e) => { if (Math.abs(e.deltaY) > 2) leave() }
const onTouch = () => leave()
const onKey = (e) => {
  if (['Enter', ' ', 'ArrowDown', 'PageDown', 'Escape'].includes(e.key)) leave()
}
function cleanup() {
  window.removeEventListener('click', leave, true)
  window.removeEventListener('wheel', onWheel, true)
  window.removeEventListener('touchstart', onTouch, true)
  window.removeEventListener('touchmove', onTouch, true)
  window.removeEventListener('keydown', onKey, true)
  timers.forEach(clearTimeout)
  timers = []
}

onMounted(() => {
  if (!show.value) return
  const rm = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  if (rm) { show.value = false; entered = true; return }

  after(60, () => { play.value = true })
  after(1400, () => { armed.value = true })

  // 捕获阶段挂 window：Lenis 会拦 wheel，捕获才拿得稳
  window.addEventListener('click', leave, true)
  window.addEventListener('wheel', onWheel, { passive: true, capture: true })
  window.addEventListener('touchstart', onTouch, { passive: true, capture: true })
  window.addEventListener('touchmove', onTouch, { passive: true, capture: true })
  window.addEventListener('keydown', onKey, true)
  // 兜底：万一手势没触发，20s 后自己进站，绝不永久盖住网站
  after(20000, leave)
})
onUnmounted(cleanup)

const lines = [
  { t: '夏日蓝色的黄昏里', d: 0 },
  { t: '我将走上幽径', d: 50 },
  { t: '不顾麦茎刺肤', d: 100 },
  { t: '漫步地踏青', d: 150 }
]
</script>

<template>
  <!-- ⚠️ 2026-12-03：这里原本是 v-if。
       v-if 会让 Vue 把「本组件 + 紧跟其后的第一个兄弟节点」编译成一个条件块，
       客户端 show 状态一变，那个兄弟节点就被整体丢弃 ——
       生产构建下首页导航栏/正文随机少一个，dev 模式容忍所以开发时看不出来。
       改成 v-show 后 DOM 结构恒定，hydration 不再错位。
       .rvg 是 position:fixed，隐藏时不占文档流，观感无差异。 -->
  <div
    v-show="show"
    class="rvg"
    :class="{ play, armed, out }"
    role="img"
    aria-label="牧神的花园 · 题句"
  >
    <img class="rvg-img" src="/garden/cover.webp" alt="" decoding="async" />
    <div class="rvg-veil"></div>

    <div class="rvg-inner">
      <div class="rvg-kicker">
        <img class="rvg-logo" src="/garden/mouse-logo.jpg" alt="" />
        <span class="pill">Sensation</span>
        <span class="pill fill">1870</span>
      </div>

      <div class="rvg-poem">
        <span v-for="(l, i) in lines" :key="i" class="ln">
          <i :style="{ '--d': 650 + l.d + 'ms' }">{{ l.t }}</i>
        </span>
      </div>

      <div class="rvg-meta">
        <p class="when">—— 兰波《感觉》</p>
        <p class="where">ARTHUR RIMBAUD · SENSATION · 1870 · 程抱一 译</p>
      </div>
    </div>

    <div class="rvg-hint" aria-hidden="true">
      <span>滚动 / 轻触 / 点击　进入花园</span>
      <span class="arrow"></span>
    </div>
  </div>
</template>

<style scoped>
.rvg {
  --pw3inout: cubic-bezier(0.645, 0.045, 0.355, 1);
  --pw4out: cubic-bezier(0.19, 1, 0.22, 1);
  --pw3out: cubic-bezier(0.165, 0.84, 0.44, 1);

  position: fixed;
  inset: 0;
  z-index: 200;
  overflow: hidden;
  background: #f6f5f1;
  transition: transform 0.9s cubic-bezier(0.76, 0, 0.24, 1);
}
.rvg.out {
  transform: translateY(-100%);
  pointer-events: none;
}

.rvg-img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  will-change: clip-path, transform;
  clip-path: inset(100% 0 0 0);
  transform: scale(1.2);
}
.rvg.play .rvg-img {
  animation: rv-img 1.1s var(--pw3inout) both;
}

/* 越靠底越实：让底部的诗压得住花哨的图 */
.rvg-veil {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: linear-gradient(
    to top,
    #f6f5f1 0%,
    rgb(246 245 241 / 0.55) 42%,
    rgb(246 245 241 / 0.12) 100%
  );
}

.rvg-inner {
  position: absolute;
  inset: 0;
  z-index: 10;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  padding: clamp(64px, 12vh, 112px) clamp(24px, 6vw, 80px) clamp(40px, 7vh, 64px);
}

.rvg-kicker {
  align-self: flex-start;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  margin-bottom: clamp(22px, 3vh, 36px);
  opacity: 0;
}
.rvg.play .rvg-kicker {
  animation: rv-fade 0.6s var(--pw3out) both;
  animation-delay: 250ms;
}
.rvg-logo {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  object-fit: cover;
  border: 1px solid rgb(255 255 255 / 0.55);
}
.pill {
  display: inline-block;
  border: 1px solid #353534;
  padding: 3px 9px;
  font-family: -apple-system, BlinkMacSystemFont, 'PingFang SC', sans-serif;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.025em;
  text-transform: uppercase;
  color: #353534;
}
.pill.fill {
  background: #04a5bb;
  border-color: #04a5bb;
  color: #f6f5f1;
}

.rvg-poem {
  max-width: 1000px;
}
.rvg-poem .ln {
  display: block;
  overflow: hidden;
  vertical-align: top;
}
.rvg-poem .ln > i {
  display: inline-block;
  font-style: normal;
  font-family: 'Noto Serif SC', Georgia, 'Songti SC', serif;
  font-size: clamp(26px, 3.2vw, 34px);
  font-weight: 600;
  line-height: 1.12;
  letter-spacing: -0.02em;
  color: #353534;
  transform: translateY(110%);
}
.rvg.play .rvg-poem .ln > i {
  animation: rv-line 0.9s var(--pw4out) both;
  animation-delay: var(--d, 0ms);
}

.rvg-meta {
  margin-top: clamp(20px, 3vh, 32px);
  opacity: 0;
}
.rvg.play .rvg-meta {
  animation: rv-fade 0.6s var(--pw3out) both;
  animation-delay: 1050ms;
}
.rvg-meta .when {
  margin: 0;
  font-family: 'Noto Serif SC', Georgia, serif;
  font-size: 20px;
  font-style: italic;
  color: #4a4a46;
}
.rvg-meta .where {
  margin: 8px 0 0;
  font-family: 'JetBrains Mono', ui-monospace, Consolas, monospace;
  font-size: 12px;
  color: #73706d;
  letter-spacing: 0.04em;
}

.rvg-hint {
  position: absolute;
  left: 0;
  right: 0;
  bottom: clamp(30px, 6vh, 56px);
  z-index: 20;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  font-family: 'JetBrains Mono', ui-monospace, Consolas, monospace;
  font-size: 12px;
  letter-spacing: 0.1em;
  color: #4a4a46;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.5s ease;
}
.rvg.armed .rvg-hint {
  opacity: 0.85;
}
.rvg-hint .arrow {
  width: 1px;
  height: 34px;
  background: linear-gradient(to bottom, transparent, #4a4a46);
  animation: hint-drop 1.8s ease-in-out infinite;
}

@keyframes rv-img {
  from { clip-path: inset(100% 0 0 0); transform: scale(1.2); }
  to { clip-path: inset(0 0 0 0); transform: scale(1); }
}
@keyframes rv-line {
  from { transform: translateY(110%); }
  to { transform: translateY(0); }
}
@keyframes rv-fade {
  from { opacity: 0; }
  to { opacity: 1; }
}
@keyframes hint-drop {
  0%, 100% { transform: translateY(0); opacity: 0.35; }
  50% { transform: translateY(8px); opacity: 1; }
}

@media (prefers-reduced-motion: reduce) {
  .rvg { display: none; }
}
</style>
