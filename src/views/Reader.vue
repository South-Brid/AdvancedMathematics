<script setup>
import { onMounted, ref } from 'vue'
import { bookPath, lessons } from '../course'
const content = ref(null)
const topics = ref([])
onMounted(() => {
  topics.value = Array.from(content.value.querySelectorAll('article > section[id]'), section => ({
    id: section.id,
    title: section.querySelector('h2').textContent,
  }))
})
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
    <a v-for="{ id, title } in topics" :key="id" :href="'#' + id">{{ title }}</a>
  </nav>
  <div ref="content"><component :is="lesson.component" /></div>
  <footer class="paging">
    <RouterLink v-if="previous" :to="bookPath + '/' + previous.slug">← {{ previous.title }}</RouterLink>
    <RouterLink :to="bookPath">全书目录</RouterLink>
    <RouterLink v-if="next" :to="bookPath + '/' + next.slug">{{ next.title }} →</RouterLink>
  </footer>
</template>
