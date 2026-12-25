<script setup lang="ts">
import still from '~/assets/logo-face.webp'
import tape from '~/assets/logo.webp'

// Логотип крутится сам, а под указателем плавно тормозит лицом к зрителю
const TURN = 4500
const strip = useTemplateRef('strip')
/** Лента весит 124 КБ и держала бы первую отрисовку, поэтому сначала стоит один кадр */
const spins = ref(false)
onMounted(async () => {
  const img = new Image()
  img.src = tape
  try { await img.decode(); spins.value = true } catch { /* остаётся неподвижный кадр */ }
})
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
const { $lang } = useNuxtApp()
/** На главной ссылка на саму себя никуда не ведёт, поэтому наверх едем сами */
function home() {
  if (bare(route.path) === '/') window.scrollTo({ top: 0 })
}

// Выбор запоминается, но сам звук браузер разрешит только после первого нажатия на странице
const sound = ref(false)
function toggle() {
  sound.value = !sound.value
  try { localStorage.sound = sound.value ? '1' : '' } catch { /* приватный режим */ }
  setSound(sound.value)
  if (sound.value) clack()
}
/** Та же страница на другом языке, а если перевода нет, список услуг. Обычная ссылка с перезагрузкой: словарь выбирается при загрузке */
const same = (lang: Lang) => localize(lang !== 'ru' && RU_ONLY.test(route.path) ? '/services' : bare(route.path), lang).replace(/\/?$/, '/')
function remember(lang: Lang) {
  try { localStorage.lang = lang } catch { /* приватный режим */ }
}

onMounted(() => {
  try { sound.value = localStorage.sound === '1' } catch { /* приватный режим */ }
  if (sound.value) window.addEventListener('pointerdown', () => setSound(sound.value), { once: true, capture: true })
})
</script>

<template>
  <header class="top">
    <NuxtLink
      class="logo" :to="$to('/')" :aria-label="$t('Леван Лазаров, на главную')"
      @click="home" @pointerenter="face" @focus="keyFocus" @pointerleave="spin" @blur="spin"
    ><img v-if="spins" ref="strip" class="tape" :src="tape" alt="" width="4032" height="56"><img v-else :src="still" alt="" width="56" height="56"></NuxtLink>
    <nav :aria-label="$t('Основная')">
      <NuxtLink :to="$to('/work')">{{ $t('Проекты') }}</NuxtLink>
      <NuxtLink :to="$to('/services')">{{ $t('Услуги') }}</NuxtLink>
      <NuxtLink :to="$to('/about')">{{ $t('Обо мне') }}</NuxtLink>
      <NuxtLink class="button cta" :to="$to('/contacts')">{{ $t('Контакты') }}</NuxtLink>
      <button type="button" :aria-label="$t('Звук')" :aria-pressed="sound" @click="toggle">
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M11 5 6 9H3v6h3l5 4z" />
          <path v-if="sound" d="M15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12" />
          <path v-else d="m16 9 5 6m0-6-5 6" />
        </svg>
      </button>
      <button type="button" class="lang" popovertarget="langs" :aria-label="$t('Язык')">{{ $lang === 'ka' ? 'ქა' : $lang.toUpperCase() }}</button>
      <div id="langs" popover>
        <a v-for="(l, code) in LANGS" :key="code" :href="same(code)" :lang="code" :hreflang="code" :aria-current="code === $lang ? 'true' : undefined" @click="remember(code)">{{ l.name }}</a>
      </div>
    </nav>
  </header>
</template>

<style scoped>
/* Шапка всегда на экране: белый ободок логотипа и тёмная плашка читаются на любом фоне */
.top { position: fixed; z-index: 6; top: 12px; left: 0; right: 0; display: flex; align-items: center; justify-content: space-between; padding: 0 var(--edge); pointer-events: none; }
.top a { pointer-events: auto; text-decoration: none; }
/* Лента из 72 кадров полного оборота, рендер в blender/logo.py. Лежит в assets: имя с хешем, старая лента не застрянет в кэше */
.logo { flex: none; width: 56px; height: 56px; overflow: hidden; }
.logo img { display: block; }
.tape { max-width: none; animation: turn 4500ms steps(72) infinite; }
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

.top .lang { width: 40px; font: inherit; }
#langs { position: fixed; inset: 76px var(--edge) auto auto; margin: 0; padding: 6px; border: 0; border-radius: 16px; background: var(--ink); color: var(--paper); box-shadow: 0 0 0 1px rgb(230 232 236 / .16); pointer-events: auto; }
#langs:popover-open { display: grid; gap: 2px; animation: open .25s var(--ease); }
#langs a { min-width: 132px; padding: 10px 14px; }
#langs [aria-current] { background: rgb(230 232 236 / .22); }
@keyframes open { from { opacity: 0; translate: 0 -8px; } }

@media (max-width: 760px) {
  .top nav { gap: 0; padding: 5px; font-size: min(15px, 3.7vw); }
  .top nav:lang(ka) { font-size: min(14px, 3.4vw); }
  .top nav a { padding-inline: min(12px, 1.8vw); }
  .top button, .top .lang { width: min(36px, 8.4vw); }
  /* На телефоне не влезает, ссылка на контакты есть внизу каждой страницы */
  .top .cta { display: none; }
}
/* На самых узких звук уступает место языку */
@media (max-width: 350px) { .top [aria-pressed] { display: none; } }
</style>
