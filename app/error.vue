<script setup lang="ts">
import type { NuxtError } from '#app'

const { error } = defineProps<{ error: NuxtError }>()
// В статической 404.html код ошибки появляется только в браузере
const missing = computed(() => !error || error.status === 404)
const { $t } = useNuxtApp()
useSeoMeta({ title: () => $t(missing.value ? 'Страница не найдена' : 'Ошибка'), robots: 'noindex' })
if (import.meta.client && !missing.value) console.error(error)
</script>

<template>
  <div>
    <SiteHeader />
    <main class="lost toys">
      <div v-if="missing" class="digits" role="img" aria-label="404">
        <img v-for="(name, i) in ['four', 'zero', 'four']" :key="i" :data-toy="name" :src="`/img/lost/${name}.webp`" alt="" width="640" height="640">
      </div>
      <div class="say">
        <h1>{{ $t(missing ? 'Такой страницы нет' : 'Сломалось') }}</h1>
        <p>{{ $t(missing ? 'Зато цифры можно хватать и бросать' : 'Ошибка на моей стороне, обновите страницу') }}</p>
        <NuxtLink class="button" :to="$to('/')">{{ $t('На главную') }}</NuxtLink>
      </div>
      <LazyToyScene v-if="missing" src="/models/lost.glb" />
    </main>
  </div>
</template>

<style scoped>
.lost { position: relative; display: flex; flex-direction: column; justify-content: flex-end; gap: clamp(8px, 2svh, 32px); min-height: 100svh; padding: 76px var(--edge) clamp(24px, 3vw, 48px); overflow: hidden; background: #ffc933; }
.digits { --size: min(36vw, 100svh - 220px); flex: 1; display: flex; align-items: center; justify-content: center; }
.digits img { width: var(--size); height: auto; margin-inline: calc(var(--size) * -.045); animation: drop 1.1s both; }
.digits img:nth-child(1) { rotate: -7deg; }
.digits img:nth-child(2) { animation-delay: .14s; }
.digits img:nth-child(3) { rotate: 6deg; animation-delay: .28s; }
/* Падают сверху и дважды отскакивают */
@keyframes drop {
  0% { translate: 0 -120svh; animation-timing-function: cubic-bezier(.5, 0, .9, .6); }
  45% { translate: 0 0; animation-timing-function: cubic-bezier(.2, .6, .5, 1); }
  62% { translate: 0 -9svh; animation-timing-function: cubic-bezier(.5, 0, .8, .4); }
  80% { translate: 0 0; animation-timing-function: cubic-bezier(.2, .6, .5, 1); }
  89% { translate: 0 -2svh; animation-timing-function: cubic-bezier(.5, 0, .8, .4); }
  100% { translate: 0 0; }
}
.say { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px 24px; }
h1 { font-size: clamp(48px, 5vw, 104px); }
p { font-size: clamp(18px, 1.5vw, 24px); font-weight: 500; }

/* На телефоне цифры стоят лесенкой друг под другом */
@media (max-aspect-ratio: 4/5) {
  .digits { --size: min(58vw, (100svh - 340px) / 2.7); flex-direction: column; }
  .digits img { margin-block: calc(var(--size) * -.05); }
  .digits img:nth-child(1) { margin-left: -32vw; }
  .digits img:nth-child(2) { margin-left: 26vw; }
  .digits img:nth-child(3) { margin-left: -22vw; }
}
</style>
