<script setup>
import DefaultTheme from 'vitepress/theme'
import { useData } from 'vitepress'
import { computed, watchEffect } from 'vue'
import ViewCount from './ViewCount.vue'
import SeriesNav from './SeriesNav.vue'
import SeriesPager from './SeriesPager.vue'
import HomeLinear from './HomeLinear.vue'
import GardenHome from './GardenHome.vue'
import ThemePicker from './ThemePicker.vue'

const { Layout } = DefaultTheme
const { frontmatter } = useData()

// 首页：两种可选外壳
//   layout: garden      → 数字花园（现行方向，Maggie Appleton 模型）
//   layout: home-linear → 旧版 Linear 试验，保留但不再使用
const isGarden = computed(() => frontmatter.value.layout === 'garden')
const isLinearHome = computed(() => frontmatter.value.layout === 'home-linear')

// 花园页面要藏掉 VitePress 自带的外壳（自己带了顶栏和页脚）。
// 用 body class 而不是 :has() —— 降级不会出现「两层导航叠着」。
watchEffect(() => {
  if (typeof document === 'undefined') return
  document.body.classList.toggle('garden-on', isGarden.value)
})

// 分类一篇只有一个（归属）；标签可以多个（浏览入口）。两者在这里都做成链接，
// 点击跳到「分类与标签」页的对应锚点，读者才能顺着一个词继续往下逛。
const category = computed(() =>
  typeof frontmatter.value.categories === 'string' ? frontmatter.value.categories : ''
)
const tags = computed(() =>
  Array.isArray(frontmatter.value.tags) ? frontmatter.value.tags : []
)
</script>

<template>
  <GardenHome v-if="isGarden" />
  <HomeLinear v-else-if="isLinearHome" />
  <Layout v-else>
    <!-- 文章正文上方：系列条在阅读次数之上 —— 它决定「你要按第几篇往下读」，
         是导航性信息，优先级高于统计数字。没有声明 series 的文章不渲染。 -->
    <!-- 导航栏右侧：纸墨主题切换。放在明暗开关旁边（nav-bar-content-after
         是 VitePress 给的自定义位，默认在搜索框/开关之后）。 -->
    <template #nav-bar-content-after>
      <ThemePicker />
    </template>

    <template #doc-before>
      <SeriesNav />
      <ViewCount />
    </template>

    <!-- 正文之后：先给系列内的上一篇/下一篇（读者刚读完，最可能继续往下读），
         再给分类与标签这些「元数据」。 -->
    <template #doc-after>
      <SeriesPager />
      <div v-if="category || tags.length" class="post-tags">
        <a v-if="category" class="pt-cat" :href="`/tags#cat-${category}`">{{ category }}</a>
        <!-- 分隔点放在外层 wrapper 的 ::before 上：若生成在 <a> 自身的伪元素里，
             悬停时 text-decoration: underline 会连点一起划线（实测踩过） -->
        <span v-for="t in tags" :key="t" class="pt-item">
          <a class="pt-tag" :href="`/tags#tag-${t}`">{{ t }}</a>
        </span>
      </div>
    </template>
  </Layout>
</template>
