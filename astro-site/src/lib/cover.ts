/**
 * 程序化封面插图。
 *
 * 为什么不用 AI 生图：112 张图的风格很难统一，单张 200~500KB，首屏会慢；
 * 而且 AI 插画容易"看起来像 AI 插画"。这里用几何母题 + 参数变化：
 * 同一套规则，按标题 hash 取不同参数，出来的图既统一又各不相同，
 * 体积 1~3KB，配色跟着每篇的 palette 走。
 *
 * 三种母题对应三类气质：
 *   grid   制度/法律 → 规整的网格，局部被打破
 *   arcs   历史/思想 → 层层同心弧，像年轮
 *   bars   经济/数据 → 柱状错落，有节奏
 */

const hash = (s: string) => {
  let h = 2166136261
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i)
    h = Math.imul(h, 16777619)
  }
  return Math.abs(h)
}

const MOTIF: Record<string, 'grid' | 'arcs' | 'bars'> = {
  权力与制度: 'grid',
  宪法与法治: 'grid',
  威权与转型: 'grid',
  政治思想史: 'arcs',
  历史与文化: 'arcs',
  信息与认知: 'arcs',
  社会观察: 'bars',
  投资笔记: 'bars',
  工业自动化: 'bars',
  语言与文字: 'arcs'
}

export function coverSvg(title: string, category: string): string {
  const h = hash(title)
  const motif = MOTIF[category] || ['grid', 'arcs', 'bars'][h % 3]
  const W = 400
  const H = 300

  if (motif === 'grid') {
    // 线框网格 + 少量实心格：整格填充会糊成马赛克，
    // 线框像图纸，几个填实的格子当重音。
    const n = 5 + (h % 3)
    const gap = 0
    const cell = W / n
    const rows = Math.ceil(H / cell)
    const filled = new Set<number>()
    let seed = h
    for (let k = 0; k < 5; k++) {
      seed = (seed * 1103515245 + 12345) & 0x7fffffff
      filled.add(seed % (n * rows))
    }

    let lines = ''
    for (let i = 1; i < n; i++) {
      lines += `<line x1="${(cell * i).toFixed(1)}" y1="0" x2="${(cell * i).toFixed(1)}" y2="${H}" stroke="currentColor" stroke-width="1" opacity="0.34"/>`
    }
    for (let j = 1; j < rows; j++) {
      lines += `<line x1="0" y1="${(cell * j).toFixed(1)}" x2="${W}" y2="${(cell * j).toFixed(1)}" stroke="currentColor" stroke-width="1" opacity="0.34"/>`
    }

    let blocks = ''
    filled.forEach((idx) => {
      const x = idx % n
      const y = Math.floor(idx / n)
      if (y >= rows) return
      blocks += `<rect x="${(x * cell).toFixed(1)}" y="${(y * cell).toFixed(1)}" width="${cell.toFixed(1)}" height="${cell.toFixed(1)}" fill="currentColor" opacity="0.16"/>`
    })

    return `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${lines}${blocks}</svg>`
  }

  if (motif === 'arcs') {
    // 同心弧，开口方向由 hash 决定
    const cx = W * (0.3 + ((h >> 3) % 40) / 100)
    const cy = H * (0.55 + ((h >> 7) % 30) / 100)
    let arcs = ''
    for (let i = 0; i < 7; i++) {
      const r = 40 + i * (26 + (h % 6))
      const op = 0.5 - i * 0.05
      arcs += `<circle cx="${cx.toFixed(0)}" cy="${cy.toFixed(0)}" r="${r}" fill="none" stroke="currentColor" stroke-width="${(2.2 - i * 0.18).toFixed(2)}" opacity="${Math.max(0.06, op).toFixed(2)}"/>`
    }
    return `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${arcs}</svg>`
  }

  // bars：柱状错落
  const n = 7 + (h % 4)
  const gap = 10
  const bw = (W - gap * (n + 1)) / n
  let bars = ''
  for (let i = 0; i < n; i++) {
    const t = (hash(title + i) % 100) / 100
    const bh = 40 + t * (H - 90)
    const op = 0.22 + t * 0.26
    bars += `<rect x="${(gap + (bw + gap) * i).toFixed(1)}" y="${(H - gap - bh).toFixed(1)}" width="${bw.toFixed(1)}" height="${bh.toFixed(1)}" fill="currentColor" opacity="${op.toFixed(2)}"/>`
  }
  return `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${bars}</svg>`
}

export const motifOf = (category: string) =>
  MOTIF[category] || 'grid'
