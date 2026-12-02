<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import { bookPath, lessons } from '../course'
const content = ref(null)
const topics = ref([])
const current = ref('')
const expanded = ref(false)
const toggle = ref(null)
let sections = []
let observer
function trackSection() {
  if (!sections.length) return
  const atEnd = window.scrollY > 0 && window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2
  const section = atEnd ? sections.at(-1) : sections.findLast(el => el.getBoundingClientRect().top <= 92)
  current.value = (section || sections[0]).id
}
function closeOutline() {
  if (expanded.value) {
    expanded.value = false
    toggle.value?.focus({ preventScroll: true })
  }
}
onMounted(() => {
  sections = Array.from(content.value.querySelectorAll('article > section[id]'))
  topics.value = sections.map(section => ({
    id: section.id,
    title: Array.from(section.querySelector('h2').childNodes, node => ({
      tex: node.querySelector?.('annotation[encoding="application/x-tex"]')?.textContent,
      text: node.textContent,
    })),
  }))
  trackSection()
  window.addEventListener('scroll', trackSection, { passive: true })
  observer = new ResizeObserver(trackSection)
  sections.forEach(el => observer.observe(el))
})
onUnmounted(() => {
  window.removeEventListener('scroll', trackSection)
  observer?.disconnect()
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
    <a :href="'https://www.bilibili.com/video/BV193JS62EPF/?p=' + (index + 1)">宋浩 · 回看原课 ↗</a> <span class="muted">{{ lesson.duration }}</span>
  </header>
  <div class="reader-grid">
    <nav class="outline" aria-label="本课鸟瞰图" @keydown.esc="closeOutline">
      <strong class="outline-label">本课鸟瞰图</strong>
      <button ref="toggle" type="button" class="outline-toggle" aria-controls="outline-links"
        :aria-expanded="expanded" @click="expanded = !expanded">
        本课鸟瞰图 <span>{{ expanded ? '收起 ▴' : '展开 ▾' }}</span>
      </button>
      <div id="outline-links" :class="{ expanded }">
        <a v-for="{ id, title } in topics" :key="id" :href="'#' + id"
          :aria-current="id === current ? 'location' : undefined" @click="closeOutline">
          <template v-for="(part, index) in title" :key="index"><MathFormula v-if="part.tex" :tex="part.tex" /><template v-else>{{ part.text }}</template></template>
        </a>
      </div>
    </nav>
    <div ref="content" class="reader-content"><component :is="lesson.component" /></div>
  </div>
  <footer class="paging">
    <RouterLink v-if="previous" :to="bookPath + '/' + previous.slug">← {{ previous.title }}</RouterLink>
    <RouterLink :to="bookPath">全书目录</RouterLink>
    <RouterLink v-if="next" :to="bookPath + '/' + next.slug">{{ next.title }} →</RouterLink>
  </footer>
</template>
