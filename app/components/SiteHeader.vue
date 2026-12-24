<script setup lang="ts">
// Логотип крутится сам, а под указателем плавно тормозит лицом к зрителю
const TURN = 4500
const strip = useTemplateRef('strip')
const turning = () => strip.value?.getAnimations()[0]
let braking = 0
function face() {
  const turn = turning()
  if (!turn) return
  cancelAnimationFrame(braking)
  turn.pause()
  const from = Number(turn.currentTime) % TURN
  if (!from) return
  const left = TURN - from
  // Рядом с лицом просто гасим текущую скорость, издалека сначала ускоряемся
  const time = Math.min(left * 2, 500 + left * 0.16)
  const start = performance.now()
  const brake = (now: number) => {
    const t = Math.min(Math.max(now - start, 0) / time, 1)
    turn.currentTime = t < 1 ? from + left * (1 - (1 - t) ** 2) : 0
    if (t < 1) braking = requestAnimationFrame(brake)
  }
  braking = requestAnimationFrame(brake)
}
/** Касание тоже даёт фокус, но останавливать логотип должен только фокус с клавиатуры */
function keyFocus(e: FocusEvent) {
  if ((e.target as Element).matches(':focus-visible')) face()
}
function spin() {
  cancelAnimationFrame(braking)
  turning()?.play()
}
onBeforeUnmount(() => cancelAnimationFrame(braking))

const route = useRoute()
const error = useError() // на странице ошибки футера с контактами нет, ведём к нему на главную
/** На главной ссылка на саму себя никуда не ведёт, поэтому наверх едем сами */
function home() {
  if (route.path === '/') window.scrollTo({ top: 0 })
}

// Выбор запоминается, но сам звук браузер разрешит только после первого нажатия на странице
const sound = ref(false)
function toggle() {
  sound.value = !sound.value
  try { localStorage.sound = sound.value ? '1' : '' } catch { /* приватный режим */ }
  setSound(sound.value)
  if (sound.value) clack()
}
onMounted(() => {
  try { sound.value = localStorage.sound === '1' } catch { /* приватный режим */ }
  if (sound.value) window.addEventListener('pointerdown', () => setSound(sound.value), { once: true, capture: true })
})
</script>

<template>
  <header class="top">
    <NuxtLink
      class="logo" to="/" aria-label="Леван Лазаров, на главную"
      @click="home" @pointerenter="face" @focus="keyFocus" @pointerleave="spin" @blur="spin"
    ><img ref="strip" src="~/assets/logo.webp" alt="" width="4032" height="56"></NuxtLink>
    <nav aria-label="Основная">
      <NuxtLink to="/#work">Проекты</NuxtLink>
      <NuxtLink to="/services">Услуги</NuxtLink>
      <NuxtLink to="/about">Обо мне</NuxtLink>
      <NuxtLink class="button cta" :to="error ? '/#contact' : { hash: '#contact' }">Контакты</NuxtLink>
      <button type="button" aria-label="Звук" :aria-pressed="sound" @click="toggle">
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M11 5 6 9H3v6h3l5 4z" />
          <path v-if="sound" d="M15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12" />
          <path v-else d="m16 9 5 6m0-6-5 6" />
        </svg>
      </button>
    </nav>
  </header>
</template>

<style scoped>
/* Шапка всегда на экране: белый ободок логотипа и тёмная плашка читаются на любом фоне */
.top { position: fixed; z-index: 6; top: 12px; left: 0; right: 0; display: flex; align-items: center; justify-content: space-between; padding: 0 var(--edge); pointer-events: none; }
.top a { pointer-events: auto; text-decoration: none; }
/* Лента из 72 кадров полного оборота, рендер в blender/logo.py. Лежит в assets: имя с хешем, старая лента не застрянет в кэше */
.logo { flex: none; width: 56px; height: 56px; overflow: hidden; }
.logo img { max-width: none; animation: turn 4500ms steps(72) infinite; }
@keyframes turn { to { transform: translateX(-100%); } }
.top nav { display: flex; gap: 4px; padding: 6px; border-radius: 16px; background: var(--ink); color: var(--paper); box-shadow: 0 0 0 1px rgb(230 232 236 / .16); font-size: 16px; font-weight: 500; line-height: 20px; white-space: nowrap; }
.top nav a { padding: 8px 14px; border-radius: 10px; transition: background-color .25s, color .25s; }
.top nav a:hover { background: rgb(230 232 236 / .14); }
.top .cta { --r: 18px; --face: var(--paper); border-radius: var(--r); background: none; color: var(--ink); transition: scale var(--spring); }
.top .cta:hover { --face: var(--tomato); background: none; }
/* У ссылок с якорем роутер тоже ставит aria-current, поэтому только страницы */
.top nav [aria-current='page']:not(.cta, [href*='#']) { background: rgb(230 232 236 / .22); }
.top button { display: grid; place-items: center; width: 36px; padding: 0; border: 0; border-radius: 10px; background: none; color: inherit; cursor: pointer; pointer-events: auto; transition: background-color .25s, color .25s; }
.top button:hover { background: rgb(230 232 236 / .14); }
.top button[aria-pressed='true'] { color: #ffc933; }

@media (max-width: 760px) {
  .top nav { gap: 0; font-size: min(15px, 4vw); }
  .top nav a { padding-inline: min(12px, 2.6vw); }
  /* На телефоне контакты и так внизу каждой страницы */
  .top .cta { display: none; }
}
</style>
