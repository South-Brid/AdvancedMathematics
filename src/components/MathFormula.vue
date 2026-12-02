<script setup>
import { computed } from 'vue'
import katex from 'katex'

const props = defineProps({
  tex: { type: String, required: true },
  display: Boolean,
})

const markup = computed(() => katex.renderToString(props.tex, {
  output: 'mathml',
  displayMode: props.display,
  throwOnError: false,
}))
</script>

<template>
  <span :class="{ 'display-formula': display }" v-html="markup"></span>
</template>

<style scoped>
.display-formula { display: block; overflow-x: auto; padding-block: .4em; }
</style>
