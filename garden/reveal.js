/* 首屏入场：封面图 + 小诗 + 手势门控 + logo 飞入。
   独立普通脚本——不依赖 module，file:// 预览里也能跑。 */
(function () {
  document.documentElement.classList.add('js')
  // 从内页点 brand 回首页：URL 带 ?skip=1 → 跳过首屏，直接落进主页。
  // 用 query 而非 sessionStorage——file:// 下 sessionStorage 跨页面不共享。
  const skip = /[?&]skip=1/.test(location.search)
  if (skip && history.replaceState) history.replaceState(null, '', location.pathname + location.hash)
const reveal = document.getElementById('reveal')
const rvImg = document.getElementById('reveal-img')
const rm = window.matchMedia('(prefers-reduced-motion: reduce)').matches
if (skip && reveal) {
  reveal.style.display = 'none'
} else if (!rm && reveal) {
  let lifted = false
  document.body.classList.add('revealing') // 遮罩期间顶栏 brand 隐藏，只留遮罩里的 logo
  const lift = () => {
    if (lifted) return
    lifted = true
    // 神奇移动：量出遮罩 logo 相对顶栏 logo 的真实偏移，写进 CSS 变量。
    // 顶栏 logo 此刻 visibility:hidden 但仍有布局位置，rect 可量。
    const fromLogo = reveal.querySelector('.reveal-kicker .brand-logo')
    const toLogo = document.querySelector('.nav .brand .brand-logo')
    if (fromLogo && toLogo) {
      const a = fromLogo.getBoundingClientRect()
      const b = toLogo.getBoundingClientRect()
      // 以顶栏 logo 自身为基准：动画从 (a-b) 偏移 + 缩放比 起飞，落到 (0,0)
      const dx = (a.left + a.width / 2) - (b.left + b.width / 2)
      const dy = (a.top + a.height / 2) - (b.top + b.height / 2)
      const sc = a.width / b.width
      const root = document.documentElement
      root.style.setProperty('--fly-x', dx.toFixed(1) + 'px')
      root.style.setProperty('--fly-y', dy.toFixed(1) + 'px')
      root.style.setProperty('--fly-scale', sc.toFixed(3))
    }
    // 整层向上滑走 + logo 飞入，同一帧触发，时长/缓动一致 = 看起来是同一次移动
    document.body.classList.remove('revealing')
    document.body.classList.add('entered')
    reveal.classList.add('out')
    setTimeout(() => { reveal.style.display = 'none' }, 950)
  }
  const start = () => {
    reveal.classList.add('play')    // 三段叠压：图上升 + 小诗逐行 + 署名（首屏动画照播）
    setTimeout(function () { reveal.classList.add('armed') }, 1300) // 4 行诗播完后才显示进站提示
  }
  if (rvImg && rvImg.complete) start()
  else if (rvImg) {
    rvImg.addEventListener('load', start, { once: true })
    rvImg.addEventListener('error', start, { once: true }) // 图挂了也照播
  } else start()
  // 兜底：load 事件不触发时（headless / 缓存 / 慢网）也要播首屏，绝不卡在初始态
  setTimeout(start, 600)

  // ── 手势门控：滚一下 / 滑一下 / 点一下 / 按一下，才进站 ──
  let entering = false
  const enter = () => {
    if (entering || lifted) return
    entering = true
    lift()                          // 手势即揭：整层上滑 + logo 同步飞入
  }
  const onWheel = (e) => { if (Math.abs(e.deltaY) > 2) enter() }
  const onTouch = (e) => { if (e.touches && e.touches.length) enter() }
  const onKey = (e) => { if (['Enter', ' ', 'ArrowDown', 'PageDown', 'Escape'].includes(e.key)) enter() }
  // 监听挂 window（capture）：Lenis 可能拦截 reveal 上的 wheel，捕获阶段稳拿
  window.addEventListener('click', enter, true)
  window.addEventListener('wheel', onWheel, { passive: true, capture: true })
  window.addEventListener('touchstart', onTouch, { passive: true, capture: true })
  window.addEventListener('touchmove', onTouch, { passive: true, capture: true })
  window.addEventListener('keydown', onKey, true)
  // 兜底：极端情况下（无手势能力 / JS 异常）30s 后强制进站，绝不永久盖住网站
  setTimeout(enter, 30000)
} else if (reveal) {
  reveal.style.display = 'none'
}

})()
