/**
 * 手绘风 SVG 构件。
 *
 * 原理：不画直线，画「略微抖动 + 两笔重叠」的路径。
 * 手绘感的三个来源：
 *   ① 端点不闭合（起笔和收笔各偏 1~2px）
 *   ② 同一根线画两遍，两遍的抖动不同 —— 人手画线不会完全重合
 *   ③ 转角圆润（用二次贝塞尔的控制点外推）
 *
 * 配色照 sketchnote 惯例：线稿黑，一个强调色负责重点，不铺底。
 */

const rnd = (seed: number) => {
  let s = seed
  return () => {
    s = (s * 1103515245 + 12345) & 0x7fffffff
    return s / 0x7fffffff
  }
}

/** 一条手绘感的线：两笔重叠 + 端点偏移 */
export function handLine(
  x1: number, y1: number, x2: number, y2: number,
  seed: number, jitter = 1.6
): string {
  const r = rnd(seed)
  const draw = (k: number) => {
    const ax = x1 + (r() - 0.5) * jitter * k
    const ay = y1 + (r() - 0.5) * jitter * k
    const bx = x2 + (r() - 0.5) * jitter * k
    const by = y2 + (r() - 0.5) * jitter * k
    const mx = (ax + bx) / 2 + (r() - 0.5) * jitter * 2
    const my = (ay + by) / 2 + (r() - 0.5) * jitter * 2
    return `M${ax.toFixed(1)},${ay.toFixed(1)} Q${mx.toFixed(1)},${my.toFixed(1)} ${bx.toFixed(1)},${by.toFixed(1)}`
  }
  return draw(1) + ' ' + draw(0.7)
}

/** 手绘矩形（框） */
export function handRect(
  x: number, y: number, w: number, h: number, seed: number
): string {
  return [
    handLine(x, y, x + w, y, seed + 1),
    handLine(x + w, y, x + w, y + h, seed + 2),
    handLine(x + w, y + h, x, y + h, seed + 3),
    handLine(x, y + h, x, y, seed + 4)
  ].join(' ')
}

/** 手绘箭头：线 + 两条短羽 */
export function handArrow(
  x1: number, y1: number, x2: number, y2: number, seed: number
): string {
  const line = handLine(x1, y1, x2, y2, seed, 1.2)
  const a = Math.atan2(y2 - y1, x2 - x1)
  const len = 10
  const p1 = `${(x2 - Math.cos(a - 0.45) * len).toFixed(1)},${(y2 - Math.sin(a - 0.45) * len).toFixed(1)}`
  const p2 = `${(x2 - Math.cos(a + 0.45) * len).toFixed(1)},${(y2 - Math.sin(a + 0.45) * len).toFixed(1)}`
  return line + ` M${x2.toFixed(1)},${y2.toFixed(1)} L${p1} M${x2.toFixed(1)},${y2.toFixed(1)} L${p2}`
}

/**
 * 「文本 × 环境 → 效果」的论证结构图 —— 全站反复使用的那个公式。
 * 这是她能给的叙事图的简化版：没有人物场景，但结构一样清楚。
 */
export function argumentDiagram(): string {
  const W = 720
  const H = 420
  const ink = '#2b2a27'
  const accent = '#c94f2e'

  const boxA = handRect(60, 96, 160, 78, 11)
  const boxB = handRect(60, 246, 160, 78, 21)
  const boxOut = handRect(520, 170, 150, 78, 31)

  const arrow1 = handArrow(240, 160, 300, 200, 41)
  const arrow2 = handArrow(240, 270, 300, 236, 51)
  const arrow3 = handArrow(430, 212, 500, 210, 61)

  // 中间的乘法号 —— 手绘的 × 是两笔交叉
  const times =
    handLine(330, 180, 366, 216, 71, 2) +
    ' ' +
    handLine(366, 180, 330, 216, 72, 2)

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="文本乘以环境得到效果">
  <g fill="none" stroke="${ink}" stroke-width="2" stroke-linecap="round">
    <path d="${boxA}"/>
    <path d="${boxB}"/>
    <path d="${boxOut}" stroke="${accent}"/>
    <path d="${arrow1}"/>
    <path d="${arrow2}"/>
    <path d="${arrow3}" stroke="${accent}"/>
    <path d="${times}"/>
  </g>
  <g font-family="'Noto Serif SC', Georgia, serif" fill="${ink}">
    <text x="140" y="126" font-size="17" text-anchor="middle">制度文本</text>
    <text x="140" y="152" font-size="12" fill="#6b6862" text-anchor="middle">谁有权援引它</text>
    <text x="140" y="278" font-size="17" text-anchor="middle">落地环境</text>
    <text x="140" y="304" font-size="12" fill="#6b6862" text-anchor="middle">援引之后会发生什么</text>
    <text x="595" y="204" font-size="17" text-anchor="middle" fill="${accent}">实际功能</text>
    <text x="595" y="228" font-size="12" fill="#6b6862" text-anchor="middle">授权 / 还是宣示</text>
    <text x="348" y="262" font-size="13" fill="#6b6862" text-anchor="middle">同一段文字，落点不同</text>
    <text x="348" y="150" font-size="13" fill="#6b6862" text-anchor="middle">功能可以相反</text>
  </g>
</svg>`
}
