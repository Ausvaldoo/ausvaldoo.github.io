import { createContentLoader } from 'vitepress'

// 把正文渲染后的 HTML 洗成干净的纯文本摘要：
// 去掉整块标题（避免节号"一、二、"混进摘要）、去掉其余标签、还原实体、压平空白。
function htmlToPlain(html) {
  return String(html || '')
    .replace(/<h[1-6][^>]*>[\s\S]*?<\/h[1-6]>/gi, ' ')
    .replace(/<(script|style)[^>]*>[\s\S]*?<\/\1>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&ZeroWidthSpace;/g, '')
    .replace(/&quot;/g, '"')
    .replace(/&#39;|&apos;/g, "'")
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&nbsp;/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
}

// description 是折叠标量的纯文本，只需压平空白 + 去掉开头章节标记
function descToPlain(s) {
  return String(s || '')
    .replace(/\*\*([^*]+)\*\*/g, '$1')
    .replace(/\*([^*]+)\*/g, '$1')
    .replace(/`([^`]+)`/g, '$1')
    .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
    .replace(/^[一二三四五六七八九十百]+[、.．]\s*/, '')
    .replace(/^(引言|引子|序|前言|结语|尾声|摘要)[：:]\s*/, '')
    .replace(/\s+/g, ' ')
    .trim()
}

// 统一日期为 YYYY-MM-DD（兼容 YAML 解析成 Date 或字符串）
function fmtDate(d) {
  if (!d) return ''
  if (d instanceof Date) return d.toISOString().slice(0, 10)
  return String(d).slice(0, 10)
}

// 把「分类 / 标签」统一成字符串数组。三处要兼容，因为历史上三种写法都用过：
//   categories: 权力与制度              （单值字符串）
//   categories: [宪法, 言论自由]         （内联数组）
//   categories:                          （多行列表）
//     - 宪法与法治
//     - 权力与制度
// 这样以后无论作者手写哪种写法都不会崩、也不会渲染出 "[宪法" 这种脏数据。
function toList(v) {
  if (v == null || v === '') return []
  const arr = Array.isArray(v) ? v : String(v).split(/[,，]/)
  return arr.map((s) => String(s).trim().replace(/^\[|\]$/g, '').trim()).filter(Boolean)
}

const MAX = 700 // 摘要上限：约 8~9 行，折叠 3 行时悬停有足够内容可展开

export default createContentLoader('posts/*.md', {
  render: true,
  transform(raw) {
    return raw
      // 归档页 posts/index.md 本身也会被 glob 命中，必须排除，
      // 否则它会把自己当成一篇文章列进列表，且「共 N 篇」多算一条
      .filter(({ url }) => !/^\/posts\/?$/.test(url))
      // 先按日期排序，再分配色号 —— 否则 pal 按「文件枚举顺序」发，
      // 最新一篇拿到的可能是 pal-30，相邻两篇还可能撞色。
      .sort((a, b) =>
        String(fmtDate(b.frontmatter.date)).localeCompare(String(fmtDate(a.frontmatter.date)))
      )
      .map(({ url, frontmatter, html }, i) => {
        // 正文优先（长，能触发卡片折叠+悬停展开）；description 兜底
        // （作者手写摘要，同时仍被 VitePress 用于 <meta>/og 描述）。
        // 只有 description 基本为空才丢弃，其余让"更长者胜"自然决定。
        let text = descToPlain(frontmatter.description)
        if (text.length < 20) text = ''
        const body = htmlToPlain(html)
        if (body.length > text.length) text = body
        return {
          url,
          title: frontmatter.title || '',
          date: fmtDate(frontmatter.date),
          // category: 单值 —— 分类是一篇的归属，只能有一个。
          // tags:     多值 —— 提供多个浏览入口（标签页）。
          category: toList(frontmatter.categories)[0] || '',
          tags: toList(frontmatter.tags),
          // series: 花园化新增。同一篇可属于多个系列，取首个用于「文章归属」显示，
          // 全量列表供 /series 页分组。旧文章不用改，没有就是空串。
          series: toList(frontmatter.series)[0] || '',
          seriesOrder: Number(frontmatter.seriesOrder) || 0,
          // type / growth：数字花园的两个维度，来自 Maggie Appleton 的模型。
          // 默认值让 107 篇旧文零迁移即可用：全都是 essay，且都已成文（evergreen）。
          // 想标成笔记/碎片/种子，只需在某篇 frontmatter 里加一行。
          type: String(frontmatter.type || 'essay').toLowerCase().trim(),
          growth: String(frontmatter.growth || 'evergreen').toLowerCase().trim(),
          // 字数：给「阅读时长」和「碎片的门槛判断」用（不用再读一遍正文）
          words: htmlToPlain(html).length,
          // palette：每篇一个强调色（pal-00 ~ pal-32 共 33 套，见 garden/palettes.css）。
          // 默认按日期序轮转，保证相邻两篇不同色；想固定某篇就在 frontmatter 加
          //   palette: 07
          // 覆盖它。33 色是「装饰 + 文字 + 浅底」四件套，内部仍是双强调色结构
          // （--accent 装饰 / --accent-text 文字加深 / --accent-2 第二色）。
          palette: 'pal-' + String(
            Number.isFinite(Number(frontmatter.palette))
              ? Number(frontmatter.palette)
              : i % 33
          ).padStart(2, '0'),
          excerpt: text.length > MAX ? text.slice(0, MAX) + '…' : text
        }
      })
  }
})
