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

  const rows = entries.map((e) => {
    const d = e.data as any
    const desc = plain(String(d.description || ''))
    const body = plain(String((e as any).body || ''))
    const excerpt = (desc.length >= 20 ? desc : body).slice(0, 220)

    return {
      id: e.id,
      url: '/posts/' + e.id.replace(/^\d{4}-\d{2}-\d{2}-/, '') + '/',
      title: String(d.title || ''),
      date: fmtDate(d.date),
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

  // 每篇一个强调色：默认按日期序轮转（相邻不同色），frontmatter 写了 palette 就用它
  rows.forEach((p, i) => {
    const raw = (entries.find((e) => e.id === p.id)?.data as any)?.palette
    const n = Number.isFinite(Number(raw)) ? Number(raw) : i % 33
    p.palette = 'pal-' + String(n).padStart(2, '0')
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
