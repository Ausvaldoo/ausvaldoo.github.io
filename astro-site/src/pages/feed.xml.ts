import rss from '@astrojs/rss'
import type { APIContext } from 'astro'
import { getPosts } from '../lib/posts'

// 页脚那个「通过 RSS 订阅」按钮指向 /feed.xml —— 这里就是它的终点。
// 只放长文：笔记和碎片还在变，推给订阅者不合适。
export async function GET(context: APIContext) {
  const posts = await getPosts()
  const items = posts.filter((p) => p.type === 'essay').slice(0, 30)

  return rss({
    title: '牧神的花园',
    description: '写制度、权力与历史的长文。一座慢慢生长的数字花园。',
    site: context.site ?? 'https://ausvaldoo.github.io',
    items: items.map((p) => ({
      title: p.title,
      link: p.url,
      pubDate: new Date(p.date || '2026-01-01'),
      description: p.excerpt,
      categories: [p.category, ...p.tags].filter(Boolean)
    })),
    customData: '<language>zh-CN</language>',
    stylesheet: false
  })
}
