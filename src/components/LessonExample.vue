<script setup>
defineProps({ label: { type: String, required: true } })
</script>

<template>
  <div class="lesson-example">
    <h3>{{ label }}</h3>
    <slot />
    <details>
      <summary :aria-label="label + '的解答'"><span class="when-closed">查看解答</span><span class="when-open">解答 · 收起</span></summary>
      <slot name="solution" />
    </details>
  </div>
</template>

<style scoped>
.lesson-example { margin-block: 1em 1.5em; }
h3 { margin: 0; font-size: 1.05rem; }
.lesson-example > details { margin-top: .55rem; }
.lesson-example > details > summary { width: fit-content; color: var(--accent); cursor: pointer; }
.lesson-example > details[open] {
  min-width: 0;
  padding: .7rem clamp(.65rem, 2vw, 1rem) .85rem;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--panel);
  color: var(--ink);
}
.lesson-example > details[open] > summary {
  width: auto;
  margin-bottom: .65rem;
  padding-bottom: .45rem;
  border-bottom: 1px solid var(--line);
  font-weight: 600;
}
.lesson-example > details[open] :deep(figure), .lesson-example > details[open] :deep(.board) { border: 0; }
.lesson-example > details:not([open]) > summary > .when-open,
.lesson-example > details[open] > summary > .when-closed { display: none; }
</style>
