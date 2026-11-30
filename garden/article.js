/* 文章页通用行为：阅读进度条 + 目录随滚动高亮。
   普通脚本，file:// 预览也能跑。 */
(function () {
  const bar = document.querySelector('.progress-bar') || document.getElementById('progress')
  const links = [...document.querySelectorAll('.toc a')]
  if (!links.length) return

  function update() {
    // 阅读进度
    if (bar) {
      const h = document.documentElement.scrollHeight - window.innerHeight
      bar.style.width = (h > 0 ? Math.max(0, Math.min(100, (window.scrollY / h) * 100)) : 0) + '%'
    }
    // 目录：取"最后一个已滚过视口顶部 120px 的标题"为当前节。
    // 比 IntersectionObserver 的窄视口带稳——长段落里也不会丢高亮。
    let current = links[0]
    for (const a of links) {
      const t = document.querySelector(a.getAttribute('href'))
      if (t && t.getBoundingClientRect().top <= 120) current = a
      else break
    }
    links.forEach(a => a.classList.toggle('active', a === current))
  }

  window.addEventListener('scroll', update, { passive: true })
  window.addEventListener('resize', update, { passive: true })
  update()
})()
