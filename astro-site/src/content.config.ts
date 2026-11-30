import { defineCollection, z } from 'astro:content'
import { glob } from 'astro/loaders'

// 内容源就是仓库根目录的 posts/ —— 和 VitePress 时期完全同一批 md，
// 一个字都不用改。schema 写得宽松：categories/tags/series 历史上出过
// 字符串、内联数组、多行列表三种写法，三种都要能过。
const posts = defineCollection({
  loader: glob({ pattern: '*.md', base: '../posts' }),
  schema: z
    .object({
      title: z.string(),
      date: z.union([z.string(), z.date()]).optional(),
      categories: z.union([z.string(), z.array(z.string())]).optional(),
      tags: z.union([z.string(), z.array(z.string())]).optional(),
      description: z.string().optional(),
      series: z.union([z.string(), z.array(z.string())]).optional(),
      seriesOrder: z.any().optional(), // 个别篇写成了 YAML 日期/字符串，宽松收下
      // 数字花园的两个维度：默认全是长文、都已成文
      type: z.string().optional(),
      growth: z.string().optional(),
      // 每篇一个强调色（0–32），不写就按日期序自动分配
      palette: z.any().optional()
    })
    .passthrough()
})

export const collections = { posts }
