<script setup>
import { bookPath } from './course'
</script>
<template>
  <header class="topbar">
    <div class="frame trail">
      <RouterLink to="/" class="brand"><span aria-hidden="true">▥</span> 学习书架</RouterLink>
      <template v-if="$route.path !== '/'"><span aria-hidden="true">/</span><RouterLink :to="bookPath">高等数学</RouterLink></template>
    </div>
  </header>
  <main class="frame"><RouterView :key="$route.path" /></main>
</template>
