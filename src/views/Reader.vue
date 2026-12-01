<script setup>
import { bookPath, lessons } from '../course'
const stages = { concept: "概念", definitions: "定义", examples: "课堂案例", programming: "程序应用" }
const props = defineProps({ index: { type: Number, required: true } })
const lesson = lessons[props.index]
const previous = lessons[props.index - 1]
const next = lessons[props.index + 1]
</script>
<template>
  <header class="reader-title">
    <RouterLink :to="bookPath">← 返回目录</RouterLink>
    <h1>{{ lesson.number }} · {{ lesson.title }}</h1>
    <a :href="'https://www.bilibili.com/video/BV193JS62EPF/?p=' + (index + 1)">宋浩老师 · 回看原课 ↗</a> <span class="muted">{{ lesson.duration }}</span>
  </header>
  <nav class="topics" aria-label="本课目录">
    <a v-for="(title, id) in stages" :key="id" :href="'#' + id">{{ title }}</a>
  </nav>
  <component :is="lesson.component" />
  <footer class="paging">
    <RouterLink v-if="previous" :to="bookPath + '/' + previous.slug">← {{ previous.title }}</RouterLink>
    <RouterLink :to="bookPath">全书目录</RouterLink>
    <RouterLink v-if="next" :to="bookPath + '/' + next.slug">{{ next.title }} →</RouterLink>
  </footer>
</template>
