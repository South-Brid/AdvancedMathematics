<script setup>
import BookCover from '../components/BookCover.vue'
import { bookPath, lessons } from '../course'
</script>
<template>
  <div class="page-title"><h1>我的书架</h1><span>共 1 本</span></div>
  <div class="shelf">
    <RouterLink :to="bookPath" class="book" aria-label="打开《高等数学》目录">
      <BookCover />
      <div class="book-name">高等数学 <span aria-hidden="true">↗</span></div>
      <div class="muted">宋浩老师 · {{ lessons.length }} 课</div>
    </RouterLink>
  </div>
</template>
