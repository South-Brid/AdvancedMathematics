<script setup>
import BookCover from '../components/BookCover.vue'
import { bookPath, lessons } from '../course'
</script>
<template>
  <div class="catalog">
    <aside><BookCover /><p class="muted">宋浩 · 3.0 版</p></aside>
    <div><div class="page-title"><h1>高等数学</h1></div>
      <div class="contents-title"><h2>目录</h2><span>共 {{ lessons.length }} 课</span></div>
      <RouterLink v-for="lesson in lessons" :key="lesson.slug" :to="bookPath + '/' + lesson.slug" class="chapter">
        <span class="ordinal">{{ lesson.number }}</span>
        <div><h3>{{ lesson.title }}</h3><p><MathFormula v-if="lesson.definition" :tex="lesson.definition" />{{ lesson.description }}</p></div>
        <span class="timecode">{{ lesson.duration }}</span><span aria-hidden="true">→</span>
      </RouterLink>
    </div>
  </div>
</template>
