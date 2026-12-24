<script setup lang="ts">
// Прелоадер целиком на CSS: крутится, пока грузится скрипт, и уезжает сам, даже если скрипт не загрузился
const { $lang } = useNuxtApp()
const all = [
  { lang: 'en', text: 'Hello', color: '#ffb5d2' },
  { lang: 'de', text: 'Hallo', color: '#ffc933' },
  { lang: 'ka', text: 'გამარჯობა', color: '#a6ebc9' },
  { lang: 'os', text: 'Салам', color: '#8ccbff' },
  { lang: 'ru', text: 'Привет', color: '#ff5a36' },
]
// Последним приветствие на языке страницы, цвета остаются на местах
const words = [...all.filter(w => w.lang !== $lang), all.find(w => w.lang === $lang)!].map((w, i) => ({ ...w, color: all[i]!.color }))

// Один раз за визит. Класс ставится до первой отрисовки, чтобы шторка не мелькала
useHead({
  script: [{
    tagPosition: 'head',
    innerHTML: 'try{if(sessionStorage.hello)document.documentElement.classList.add("greeted");sessionStorage.hello=1}catch(e){}',
  }],
})
</script>

<template>
  <div class="intro" aria-hidden="true">
    <div class="reel">
      <p v-for="w in words" :key="w.text" :style="{ '--n': w.text.length, 'color': w.color }">{{ w.text }}</p>
    </div>
  </div>
</template>

<style scoped>
.intro { position: fixed; z-index: 10; inset: 0; background: var(--ink); pointer-events: none; animation: lift .8s 2.8s cubic-bezier(.76, 0, .24, 1) forwards; }
.intro::after { content: ''; position: absolute; left: 0; right: 0; top: calc(100% - 1px); height: clamp(48px, 9vw, 160px); background: inherit; clip-path: ellipse(50% 100% at 50% 0); }
.reel { height: 100%; overflow: hidden; }
.reel p { height: 100%; display: grid; place-items: center; font: 900 min(calc(196vw / var(--n)), 100svh) / .8 var(--display); text-transform: uppercase; animation: reel 2.6s forwards; }
@keyframes reel {
  0%, 8% { transform: none; animation-timing-function: var(--ease); }
  27%, 30% { transform: translateY(-100%); animation-timing-function: var(--ease); }
  49%, 52% { transform: translateY(-200%); animation-timing-function: var(--ease); }
  71%, 74% { transform: translateY(-300%); animation-timing-function: var(--ease); }
  96%, 100% { transform: translateY(-400%); }
}
@keyframes lift { to { transform: translateY(calc(-100% - 160px)); visibility: hidden; } }
:global(.greeted .intro) { display: none; }
@media (prefers-reduced-motion: reduce) { .intro { display: none; } }
</style>
