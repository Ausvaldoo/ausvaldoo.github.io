/* 顶栏交互 · 照搬 Maggie Appleton MainNavLinks 的逻辑
   · megamenu: 点击开合 / Esc 关闭 / focusout 关闭 / bfcache 恢复重设
   · 移动端折叠按钮
   全部按源码的 aria-expanded / hidden 语义实现。 */
(function () {
  const trigger = document.querySelector('.popover-button')
  const menu = document.getElementById('garden-menu')
  const toggle = document.getElementById('menu-toggle')
  const mobile = document.getElementById('mobile-menu')

  if (trigger && menu) {
    let isOpen = false // 独立状态，不依赖 class（headless/rAF 可能丢帧）
    const close = () => {
      isOpen = false
      trigger.setAttribute('aria-expanded', 'false')
      menu.classList.remove('open')
      setTimeout(() => { if (!isOpen) menu.classList.add('hidden') }, 250)
    }
    const open = () => {
      isOpen = true
      trigger.setAttribute('aria-expanded', 'true')
      menu.classList.remove('hidden')
      void menu.offsetHeight // 强制回流
      setTimeout(() => { if (isOpen) menu.classList.add('open') }, 0)
    }
    trigger.addEventListener('click', (e) => {
      e.stopPropagation()
      isOpen ? close() : open()
    })
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && isOpen) { close(); trigger.focus() }
    })
    document.addEventListener('focusout', (e) => {
      const t = e.relatedTarget
      if (t && (menu.contains(t) || trigger.contains(t))) return
      if (isOpen) close()
    })
    // bfcache 恢复时不带动画直接关，避免菜单卡在展开态
    window.addEventListener('pageshow', (e) => {
      if (!e.persisted) return
      isOpen = false
      trigger.setAttribute('aria-expanded', 'false')
      menu.classList.add('hidden')
      menu.classList.remove('open')
    })
  }

  if (toggle && mobile) {
    toggle.addEventListener('click', () => {
      const open = toggle.classList.toggle('open')
      mobile.classList.toggle('open', open)
      toggle.setAttribute('aria-expanded', String(open))
      if (open) toggle.setAttribute('aria-label', '关闭菜单')
      else toggle.setAttribute('aria-label', '切换菜单')
    })
    mobile.addEventListener('click', (e) => {
      if (e.target.tagName === 'A') {
        toggle.classList.remove('open')
        mobile.classList.remove('open')
        toggle.setAttribute('aria-expanded', 'false')
      }
    })
    window.addEventListener('pageshow', (e) => {
      if (!e.persisted) return
      toggle.classList.remove('open')
      mobile.classList.remove('open')
      toggle.setAttribute('aria-expanded', 'false')
    })
  }

  // "随机读一篇"：从真实的文章池随机挑一篇跳过去。
  // ARTICLES 里的路径相对站点根；从 posts/ 页点击时自动补 ../ 前缀。
  const ARTICLES = [
    'posts/noise-and-bias.html',
    'posts/law-explicit-technique-hidden.html',
    'posts/the-trillion-dollar-iou.html',
    'posts/why-organization-fails.html',
    'article.html'
  ]
  document.querySelectorAll('[data-random]').forEach((a) => {
    a.addEventListener('click', (e) => {
      e.preventDefault()
      const prefix = /\/posts\//.test(location.pathname) ? '../' : ''
      let pick = ARTICLES[Math.floor(Math.random() * ARTICLES.length)]
      // 避免点到当前这篇
      const cur = location.pathname.split('/').pop()
      if (prefix + cur === pick && ARTICLES.length > 1) {
        pick = ARTICLES[(ARTICLES.indexOf(pick) + 1) % ARTICLES.length]
      }
      location.href = prefix + pick
    })
  })
})()
