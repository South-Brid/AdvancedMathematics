<template>
  <div class="cover" aria-hidden="true">
    <span class="cover-title">高等<br>数学</span>
    <div class="cover-art"><i v-for="n in 20" :key="n" :style="{ transform: 'rotate(' + (n * 7 - 72) + 'deg)' }"></i></div>
    <span class="cover-author">宋浩老师 · 图解讲义</span>
  </div>
</template>
