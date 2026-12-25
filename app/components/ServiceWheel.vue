<script setup lang="ts">
import { services as source } from '~/data/services'

const { $t, $lang } = useNuxtApp()
const services = $t(source)

/**
 * Первый экран /services: предметы услуг стоят на большом колесе за дугой следующего блока.
 * Колесо поворачивается, новый цвет встаёт из-за горизонта, название растягивается на всю ширину.
 */
// Цвет названия, у доработки ещё и свой фон: белый слился бы с дугой. size: размеры картинки
const looks: Record<string, { word: string, bg?: string, size: [number, number] }> = {
  landing: { word: '#ffc933', size: [684, 827] },
  company: { word: '#2b4bf2', size: [851, 741] },
  shop: { word: '#a6ebc9', size: [655, 823] },
  service: { word: '#1f4d43', size: [784, 732] },
  design: { word: '#2b4bf2', size: [850, 578] },
  fixes: { word: '#15161a', bg: '#8ccbff', size: [685, 791] },
}
// Ножки у «Д», краткая у «Й» и точки у «Ü» выходят за рост буквы, под них название чуть ниже. Грузинские буквы сами ниже
const items = services.map(s => ({
  ...s,
  ...looks[s.id]!,
  bg: looks[s.id]!.bg ?? s.bg,
  parts: s.name.split(/(?<=[\s-])/).map(w => w.trim()),
  above: $lang === 'ka' ? -16 : /[йäöü]/i.test(s.name) ? 19 : 0,
  below: /д/i.test(s.name) ? 15 : 0,
}))

const { reachGoal } = useMetrika()
const root = useTemplateRef('root')
const active = ref(0)
const before = ref(-1)
const now = computed(() => items[active.value]!)
/** Место на колесе относительно верхнего: 0 наверху, -1 и 1 по бокам */
const place = (i: number) => (i - active.value + items.length + 2) % items.length - 2

let hovered = false as boolean
function turn(i: number) {
  if (i === active.value) return
  before.value = active.value
  active.value = i
}

// Боковой предмет выезжает наверх, верхний открывает услугу. После взмаха пальцем или мышью ссылка не срабатывает
let from: number | null = null
let swiped = false
function down(e: PointerEvent) {
  from = e.clientX
  swiped = false
}
function up(e: PointerEvent) {
  const way = from === null ? 0 : from - e.clientX
  from = null
  if (Math.abs(way) < 40) return
  swiped = true
  turn((active.value + Math.sign(way) + items.length) % items.length)
}
function click(i: number, e: MouseEvent) {
  if (!swiped && i === active.value) return
  e.preventDefault()
  e.stopPropagation()
  if (!swiped) {
    turn(i)
    clack()
  }
}
function focus(i: number, e: FocusEvent) {
  if ((e.target as HTMLElement).matches(':focus-visible')) turn(i)
}

// Раз в пять секунд колесо крутится само. Отсчёт начинается заново после каждого поворота,
// а пока мышь или клавиатура на предметах, колесо стоит
onMounted(() => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return
  let timer: ReturnType<typeof setInterval> | undefined
  let visible = false
  const wait = () => {
    clearInterval(timer)
    if (visible) timer = setInterval(() => { if (!hovered && !root.value?.querySelector('nav :focus-visible')) turn((active.value + 1) % items.length) }, 5000)
  }
  const seen = new IntersectionObserver(([entry]) => {
    visible = entry!.isIntersecting
    wait()
  }, { threshold: 0.5 })
  seen.observe(root.value!)
  watch(active, wait)
  onBeforeUnmount(() => {
    clearInterval(timer)
    seen.disconnect()
  })
})
</script>

<template>
  <section ref="root" class="hill" :style="{ '--fg': now.ink ?? 'var(--ink)', '--bg': now.bg, '--word': now.word }" @pointermove="look" @pointerdown="down" @pointerup="up" @pointercancel="from = null">
    <h1 class="sr">{{ $t('Услуги') }}</h1>
    <div aria-hidden="true">
      <i v-for="(s, i) in items" :key="s.id" class="sky" :class="{ on: i === active, was: i === before }" :style="{ background: s.bg }" />
      <div v-for="(s, i) in items" :key="s.id" class="word" :class="{ on: i === active }" :style="{ color: s.word }">
        <svg v-for="(w, k) in s.parts" :key="w" :viewBox="`0 ${-s.above} ${w.length * 44} ${70 + s.above + s.below}`" preserveAspectRatio="none" :style="{ '--k': k, 'flexGrow': w.length }">
          <text y="70" :textLength="w.length * 44" lengthAdjust="spacingAndGlyphs">{{ w }}</text>
        </svg>
      </div>
    </div>
    <nav :aria-label="$t('Все услуги')" @pointerenter="hovered = true" @pointerleave="hovered = false">
      <NuxtLink
        v-for="(s, i) in items" :key="s.id" :to="$to(`/services/${s.id}`)" :aria-label="s.name" draggable="false"
        :class="{ on: i === active, off: Math.abs(place(i)) > 1 }" :style="{ '--at': place(i) }"
        @click.capture="click(i, $event)" @focus="focus(i, $event)"
      >
        <img :src="`/img/services/big/${s.id}.webp`" alt="" :width="s.size[0]" :height="s.size[1]" draggable="false" :fetchpriority="i ? 'low' : 'high'">
      </NuxtLink>
    </nav>
    <div class="deal">
      <p :key="now.id" class="price">{{ $price(now.from) }}</p>
      <NuxtLink class="more" :to="$to(`/services/${now.id}`)">{{ $t('Подробнее') }}</NuxtLink>
    </div>
    <div class="pitch">
      <p>{{ $t('Делаю сайты под\u00A0ключ. Можно прийти с\u00A0одной идеей, а\u00A0можно с\u00A0готовым макетом') }}</p>
      <a class="button" :href="TELEGRAM" target="_blank" rel="noopener" @click="reachGoal('discuss_click', { service_type: 'none', button_location: 'services_hero' })">{{ $t('Обсудить задачу') }}</a>
    </div>
  </section>
</template>

<style scoped>
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
/* --ground высота дуги, --toy размер верхнего предмета, --step угол между предметами */
.hill { --ground: clamp(32px, 6vw, 96px); --toy: min(38vw, var(--screen) * .5); --step: 23deg; --side: .6; --move: .9s cubic-bezier(.35, 1.25, .45, 1); overflow: clip; background: #2b4bf2; color: var(--fg); transition: color .3s .15s; touch-action: pan-y; user-select: none; }
.sky { position: absolute; inset: 0; visibility: hidden; }
.sky.was { visibility: visible; }
.sky.on { visibility: visible; z-index: 1; }
.was ~ .on, .sky.on:has(~ .was) { animation: dawn .8s cubic-bezier(.4, 0, .2, 1); }
@keyframes dawn { from { clip-path: circle(0 at 50% 100%); } to { clip-path: circle(125% at 50% 100%); } }
.word { position: absolute; z-index: 2; inset: 92px var(--edge) auto; display: flex; gap: 1.6vw; height: calc(var(--screen) * .42 - 36px); }
/* Буквы вырастают снизу и схлопываются наверх */
.word svg { flex: 1 1 0; min-width: 0; min-height: 0; height: 100%; overflow: visible; fill: currentColor; transform: scaleY(0); transform-origin: 50% 0; transition: transform .3s cubic-bezier(.6, 0, .9, .5); }
.word.on svg { transform: none; transform-origin: 50% 100%; transition: transform .7s calc(.3s + var(--k) * .08s) cubic-bezier(.25, 1.35, .4, 1); }
text { font: 900 100px var(--display); text-transform: uppercase; }
nav a { position: absolute; z-index: 3; left: calc(50% - var(--toy) / 2); bottom: calc(var(--ground) - 10px); width: var(--toy); height: var(--toy); transform-origin: 50% calc(100% + 110vw); transform: rotate(calc(var(--at) * var(--step))); transition: transform var(--move), visibility 0s; pointer-events: none; }
nav a.on { z-index: 4; }
nav a.off { visibility: hidden; transition: transform var(--move), visibility 0s .9s; }
nav img { width: 100%; height: 100%; object-fit: contain; object-position: 50% 100%; pointer-events: auto; transform-origin: 50% 100%; scale: var(--side); transition: scale var(--move), rotate .5s cubic-bezier(.3, 1.8, .5, 1), translate .5s var(--ease); }
nav .on img { scale: 1; translate: calc(var(--x, 0) * -24px) 0; }
@media (hover: hover) {
  nav a:hover img { rotate: -5deg; }
  nav a:not(.on):hover img { scale: calc(var(--side) * 1.12); }
}
/* На низком широком окне опускаются, иначе упрутся в название */
.deal, .pitch { position: absolute; z-index: 5; bottom: calc(var(--ground) + min(10vw, var(--screen) * .264 - 94px)); display: flex; flex-direction: column; align-items: flex-start; gap: min(20px, 2.4svh); }
.deal { left: var(--edge); }
.pitch { right: var(--edge); width: min(24vw, 400px); }
.price { max-width: 5em; font: 900 min(6vw, var(--screen) * .09) / .84 var(--display); text-transform: uppercase; animation: pop .5s .25s cubic-bezier(.3, 1.6, .5, 1) backwards; }
@keyframes pop { from { transform: translateY(30%) scale(.6); opacity: 0; } }
.more { padding-bottom: 2px; border-bottom: 2px solid; font-weight: 500; text-decoration: none; }
.pitch p { font-size: min(1.6vw, var(--screen) * .027); font-weight: 500; line-height: 1.3; }
.pitch .button { --face: var(--fg); color: var(--bg); }
.pitch .button:hover { --face: var(--word); color: var(--bg); }
@media (max-aspect-ratio: 1) {
  .hill { --toy: min(74vw, var(--screen) * .42); --step: 27deg; --side: .5; }
  .word { inset-block-start: 84px; flex-direction: column; gap: 10px; height: calc(var(--screen) * .3); }
  .word svg { width: 100%; }
  .deal, .pitch { left: var(--edge); right: var(--edge); bottom: auto; width: auto; }
  .deal { top: calc(84px + var(--screen) * .3 + 18px); flex-direction: row; align-items: flex-end; justify-content: space-between; }
  .price { max-width: none; font-size: 9.4vw; white-space: nowrap; }
  .pitch { top: calc(84px + var(--screen) * .3 + 36px + 9.4vw); }
  .pitch p { max-width: 34ch; font-size: clamp(16px, 2.6vw, 26px); }
  .pitch .button { display: none; }
}
/* На совсем маленьком экране текст упёрся бы в предмет */
@media (max-height: 560px), (max-aspect-ratio: 1) and (max-height: 680px) { .pitch p { display: none; } }
</style>
