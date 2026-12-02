import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import Shelf from './views/Shelf.vue'
import Contents from './views/Contents.vue'
import Reader from './views/Reader.vue'
import MathFormula from './components/MathFormula.vue'
import LessonExample from './components/LessonExample.vue'
import { bookPath, lessons } from './course'
import './style.css'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: Shelf, meta: { title: '我的书架' } },
    { path: bookPath, component: Contents, meta: { title: '高等数学 · 目录' } },
    ...lessons.map((lesson, index) => ({
      path: bookPath + '/' + lesson.slug, component: Reader, props: { index },
      meta: { title: lesson.number + ' · ' + lesson.title },
    })),
    { path: '/:pathMatch(.*)*', redirect: '/' },
  ],
  scrollBehavior(to, from, saved) {
    if (saved) return saved
    if (to.hash) {
      const el = document.getElementById(to.hash.slice(1))
      if (el) return { el, top: parseFloat(getComputedStyle(el).scrollMarginTop) || 0 }
    }
    return { top: 0 }
  },
})
router.afterEach(to => { document.title = to.meta.title + '｜学习书架' })
createApp(App).component('MathFormula', MathFormula).component('LessonExample', LessonExample).use(router).mount('#app')
