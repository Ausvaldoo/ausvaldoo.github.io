import { defineConfig } from 'astro/config'

// 目标：GitHub Pages 用户站（ausvaldoo.github.io）。
// format: 'directory' 让 /posts/slug/ 成为合法地址，和原来的 cleanUrls 观感一致。
export default defineConfig({
  site: 'https://ausvaldoo.github.io',
  build: { format: 'directory' },
  trailingSlash: 'ignore'
})
