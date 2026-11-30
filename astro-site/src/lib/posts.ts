import { getCollection } from 'astro:content'

export type Post = {
  id: string
  url: string
  title: string
  date: string
  category: string
  tags: string[]
  series: string
  seriesOrder: number
  type: string
  growth: string
  palette: string
  excerpt: string
  body: string
}

const toList = (v: unknown): string[] => {
  if (v == null || v === '') return []
  if (Array.isArray(v)) return v.map((s) => String(s).trim()).filter(Boolean)
  return String(v)
    .split(/[,，]/)
    .map((s) => s.trim().replace(/^\[|\]$/g, '').trim())
    .filter(Boolean)
}

const fmtDate = (d: unknown): string => {
  if (!d) return ''
  if (d instanceof Date) return d.toISOString().slice(0, 10)
  return String(d).slice(0, 10)
}

// 正文洗净：去掉代码块/图片/标题标记，取前 220 字当摘要。
// description 手写的优先（更准），没有才截正文。
const plain = (s: string): string =>
  s
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
    .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
    .replace(/^#{1,6}\s+/gm, '')
    .replace(/[*_`>]/g, '')
    .replace(/\s+/g, ' ')
    .trim()

export async function getPosts(): Promise<Post[]> {
  const entries = await getCollection('posts')

  // posts/index.md 是归档页本身，不是文章。VitePress 版的 loader 里有这条排除，
  // 搬过来时漏了 —— 它会以「未知日期」混进归档，还会占掉第 107 个位置。
  const rows = entries.filter((e) => e.id !== 'index').map((e) => {
    const d = e.data as any
    const desc = plain(String(d.description || ''))
    const body = plain(String((e as any).body || ''))
    const excerpt = (desc.length >= 20 ? desc : body).slice(0, 220)

    return {
      id: e.id,
      url: '/posts/' + e.id.replace(/^\d{4}-\d{2}-\d{2}-/, '') + '/',
      title: String(d.title || ''),
      date: fmtDate(d.date) || (e.id.match(/^(\d{4}-\d{2}-\d{2})/)?.[1] ?? ''),
      category: toList(d.categories)[0] || '',
      tags: toList(d.tags),
      series: toList(d.series)[0] || '',
      seriesOrder: Number(d.seriesOrder) || 0,
      type: String(d.type || 'essay').toLowerCase(),
      growth: String(d.growth || 'evergreen').toLowerCase(),
      palette: '',
      excerpt,
      body
    } as Post
  })

  rows.sort((a, b) => b.date.localeCompare(a.date))

  // 颜色跟着「分类」走，不跟着「篇」走：
  // 同主题的文章同色，读者能靠颜色认类别，页面也有秩序。
  // 105 篇 33 色的结果是每屏 6 种颜色同时出现 —— 那是噪音，不是丰富。
  const CAT_CLASS: Record<string, string> = {
    权力与制度: 'cat-power',
    宪法与法治: 'cat-law',
    政治思想史: 'cat-thought',
    历史与文化: 'cat-thought',
    社会观察: 'cat-society',
    信息与认知: 'cat-society',
    威权与转型: 'cat-other',
    投资笔记: 'cat-other',
    工业自动化: 'cat-other'
  }
  rows.forEach((p) => {
    p.palette = CAT_CLASS[p.category] || 'cat-none'
  })

  return rows
}

export const TYPE_LABEL: Record<string, string> = {
  essay: 'Essay',
  note: 'Note',
  pattern: 'Pattern',
  smidgeon: 'Smidgeon',
  book: 'Book',
  wish: 'Wish',
  now: 'Now'
}

/** 相对日期：「3 天前」「2 周前」。比 2026.11.28 更像是"这株是什么时候长出来的"。 */
export function relativeDate(iso: string): string {
  if (!iso) return ''
  const then = new Date(iso + 'T00:00:00')
  const now = new Date()
  const days = Math.floor((now.getTime() - then.getTime()) / 86400000)
  if (Number.isNaN(days)) return iso
  if (days <= 0) return '今天'
  if (days === 1) return '昨天'
  if (days < 7) return `${days} 天前`
  if (days < 30) return `${Math.floor(days / 7)} 周前`
  if (days < 365) return `${Math.floor(days / 30)} 个月前`
  return `${Math.floor(days / 365)} 年前`
}

/** 生长阶段：三代植物的成熟度。她的 GrowthIcon 是三枚手绘图标，
    这里用三个递进的符号代替 —— 纯文字站的轻量做法。 */
export const GROWTH_MARK: Record<string, { mark: string; label: string }> = {
  seedling: { mark: '○', label: '种子' },
  budding: { mark: '◐', label: '抽芽' },
  evergreen: { mark: '●', label: '常青' }
}

/** 相关文章。
    她的站用真 backlinks（正文里互相引用），但牧神的 106 篇里
    站内链接 0 条、双链 0 条 —— 没有数据源。改用相似度：
    同系列权重最高（有阅读顺序上的承接），其次共享标签，再次同分类。 */
export function relatedPosts(
  cur: { url: string; series: string; category: string; tags: string[] },
  all: Post[],
  limit = 4
): Post[] {
  const scored = all
    .filter((p) => p.url !== cur.url)
    .map((p) => {
      let score = 0
      if (cur.series && p.series === cur.series) score += 5
      if (cur.category && p.category === cur.category) score += 1
      const shared = p.tags.filter((t) => cur.tags.includes(t)).length
      score += shared * 1.5
      return { p, score }
    })
    .filter((x) => x.score > 0)
    .sort((a, b) => b.score - a.score || b.p.date.localeCompare(a.p.date))

  return scored.slice(0, limit).map((x) => x.p)
}
