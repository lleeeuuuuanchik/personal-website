<script setup lang="ts">
import type { NuxtError } from '#app'

const { error } = defineProps<{ error: NuxtError }>()
// В статической 404.html код ошибки появляется только в браузере
const missing = computed(() => !error || error.status === 404)
useSeoMeta({ title: () => missing.value ? 'Страница не найдена' : 'Ошибка', robots: 'noindex' })
if (import.meta.client && !missing.value) console.error(error)
</script>

<template>
  <main class="lost">
    <h1>{{ missing ? 'Тут пусто' : 'Сломалось' }}</h1>
    <p>{{ missing ? 'Такой страницы нет.' : 'Ошибка на нашей стороне, обновите страницу.' }} <a href="/">Вернуться на главную</a></p>
  </main>
</template>

<style scoped>
.lost { min-height: 100svh; display: grid; align-content: center; gap: 24px; padding: var(--edge); }
h1 { font: 900 clamp(96px, 24vw, 360px) / .8 var(--display); text-transform: uppercase; }
</style>
