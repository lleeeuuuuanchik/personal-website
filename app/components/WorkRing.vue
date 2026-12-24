<script setup lang="ts">
import { projects as source } from '~/data/projects'

const { $t } = useNuxtApp()
const projects = $t(source)

/** Остальные проекты кольцом вокруг заголовка: крутится само, от скролла, мышью и пальцем */
const COLORS = [['#ff5a36', '#15161a'], ['#2b4bf2', '#fff'], ['#ffc933', '#15161a'], ['#1f4d43', '#c9f2d8'], ['#ffb5d2', '#15161a'], ['#a6ebc9', '#15161a']] as const
const STEP = 360 / projects.length
const cards = projects.map((p, i) => ({ ...p, vars: { '--at': `${i * STEP}deg`, '--bg': COLORS[i % COLORS.length]![0], '--fg': COLORS[i % COLORS.length]![1] } }))

const { outbound } = useMetrika()
const scene = useTemplateRef('scene')
const ring = useTemplateRef('ring')
/** Кто сейчас спереди */
const front = ref(0)
/** К кому кольцо едет: название под курсором или нажатая карточка */
const goal = ref<number | null>(null)
/** Пока курсор на названиях, кольцо стоит у выбранного, потом отпускается */
let held = false
let turn = 0
let speed = 0
let hover = false as boolean
let grab: { x: number, turn: number, moved: boolean } | null = null
let radius = 1

/** Кратчайший поворот до карточки */
const left = (i: number) => ((-i * STEP - turn) % 360 + 540) % 360 - 180

function down(e: PointerEvent) {
  if (e.button !== 0) return
  goal.value = null
  speed = 0
  grab = { x: e.clientX, turn, moved: false }
}
function open(i: number, e: MouseEvent) {
  // Протащили, а не нажали. Боковая карточка сначала выезжает вперёд
  if (grab?.moved || i !== front.value) e.preventDefault()
  if (!grab?.moved) goal.value = i
  if (!e.defaultPrevented) outbound(cards[i]!, 'home_ring')
}
function pick(i: number) {
  clearTimeout(wait)
  goal.value = i
  held = true
}
// Название загорается само, через :hover. Кольцо едет чуть позже, чтобы не дёргаться за каждым по пути курсора
let wait: ReturnType<typeof setTimeout> | undefined
function aim(i: number) {
  clearTimeout(wait)
  wait = setTimeout(pick, 70, i)
}
function release() {
  clearTimeout(wait)
  held = false
}
// После клика мышью и возврата на вкладку фокус тоже приходит, он кольцо не трогает
const focus = (i: number, e: FocusEvent) => (e.target as HTMLElement).matches(':focus-visible') && pick(i)
onBeforeUnmount(() => clearTimeout(wait))

onMounted(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches
  const abort = new AbortController()
  const { signal } = abort
  let frame = 0
  let last = 0
  let scrolled = scrollY

  window.addEventListener('pointermove', (e) => {
    if (!grab || !e.buttons) return
    const dx = e.clientX - grab.x
    if (Math.abs(dx) > 6) grab.moved = true
    const next = grab.turn + dx / radius * 57.3
    speed += ((next - turn) * 60 - speed) * 0.4
    turn = next
  }, { signal, passive: true })
  // Нажатие приходит после pointerup, поэтому захват снимается чуть позже
  const drop = () => { if (grab) setTimeout(() => { grab = null }) }
  window.addEventListener('pointerup', drop, { signal })
  window.addEventListener('pointercancel', drop, { signal })

  function loop(now: number) {
    frame = requestAnimationFrame(loop)
    const dt = Math.min((now - (last || now)) / 1000, 1 / 30)
    last = now
    const dy = scrollY - scrolled
    scrolled = scrollY
    if (!grab) {
      if (goal.value !== null) {
        const rest = left(goal.value)
        if (calm) turn += rest
        else speed += (rest * 60 - speed * 13) * dt
        if (!held && Math.abs(rest) < 1) goal.value = null
      }
      else if (!calm) {
        speed += Math.max(-60, Math.min(60, dy)) * -0.25
        speed += ((hover ? 0 : -7) - speed) * (1 - Math.exp(-2.2 * dt))
      }
      else speed = 0
      turn += speed * dt
    }
    // Не через CSS-переменную: она заставляет пересчитывать стили всех карточек
    ring.value!.style.transform = `rotateX(-16deg) rotateY(${turn}deg)`
    front.value = ((Math.round(-turn / STEP) % cards.length) + cards.length) % cards.length
  }

  const size = new ResizeObserver(() => { radius = ring.value!.offsetWidth * 1.96 })
  size.observe(ring.value!)
  const seen = new IntersectionObserver(([entry]) => {
    cancelAnimationFrame(frame)
    last = 0
    scrolled = scrollY
    if (entry!.isIntersecting) frame = requestAnimationFrame(loop)
  })
  seen.observe(scene.value!)
  onBeforeUnmount(() => {
    abort.abort()
    cancelAnimationFrame(frame)
    size.disconnect()
    seen.disconnect()
  })
})
</script>

<template>
  <div class="around">
    <div ref="scene" class="scene" @dragstart.prevent @pointerdown="down" @pointerover="hover = $event.pointerType === 'mouse' && !!($event.target as Element).closest('.card')" @pointerleave="hover = false">
      <div class="world">
        <h2 :style="{ '--letters': $t('Это не\u00A0всё').length }">{{ $t('Это не\u00A0всё') }}</h2>
        <!-- Те же ссылки есть списком ниже, для клавиатуры и скринридера кольцо лишнее -->
        <div ref="ring" class="ring" aria-hidden="true">
          <a
            v-for="(p, i) in cards" :key="p.url" class="card" :style="p.vars" :href="p.url" target="_blank" rel="noopener" tabindex="-1"
            @click="open(i, $event)"
          >
            <span class="face">
              <img :src="`/work/${p.shot}-800.webp`" alt="" width="1280" height="800" loading="lazy">
              <span class="label"><span>{{ p.name }}</span><span>{{ p.about }}</span></span>
            </span>
            <span class="face back" />
          </a>
        </div>
      </div>
    </div>
    <ul @pointerleave="release">
      <li v-for="(p, i) in cards" :key="p.url">
        <a
          :href="p.url" target="_blank" rel="noopener" :class="{ on: i === (goal ?? front) }" :style="p.vars"
          @pointerenter="$event.pointerType === 'mouse' && aim(i)" @focus="focus(i, $event)" @blur="held = false" @click="outbound(p, 'home_list')"
        >{{ p.name }}<span class="sr">, {{ p.about }}</span></a>
      </li>
    </ul>
    <p>{{ $t('И\u00A0здесь тоже не\u00A0все: были и\u00A0другие проекты.') }} <a :href="TELEGRAM" target="_blank" rel="noopener">{{ $t('Спросите, расскажу') }}</a></p>
  </div>
</template>

<style scoped>
/* Всё кольцо считается от ширины карточки --w: радиус 1.96, глубина 8 */
.around { --w: min(20vw, 25.5svh); display: flex; flex-direction: column; justify-content: space-between; gap: clamp(16px, 2.4svh, 28px); min-height: 100svh; padding: 80px 0 calc(clamp(32px, 6vw, 96px) + clamp(48px, 8svh, 88px)); }
.scene { flex: 1; display: grid; place-items: center; min-height: calc(var(--w) * 2.1); overflow-x: clip; perspective: calc(var(--w) * 8); cursor: grab; touch-action: pan-y; user-select: none; -webkit-user-select: none; }
.scene:active { cursor: grabbing; }
.world, .ring, .card { transform-style: preserve-3d; }
/* Ближние карточки крупнее дальних, поэтому середина кольца чуть выше середины блока */
.world { display: grid; place-items: center; translate: 0 calc(var(--w) * -.16); }
.world > * { grid-area: 1 / 1; }
/* Заголовок стоит в центре кольца: ближние карточки проходят перед ним, дальние позади */
h2 { font-size: min(var(--w) * .86, 21vw, var(--w) * 10 / var(--letters), 215vw / var(--letters)); white-space: nowrap; pointer-events: none; transform: translateY(-6%); }
h2:lang(ka) { font-size: min(var(--w) * .48, 215vw / var(--letters)); }
.ring { width: var(--w); height: calc(var(--w) * .8); transform: rotateX(-16deg); }
.card { position: absolute; inset: 0; color: var(--fg); text-decoration: none; transform: rotateY(var(--at)) translateZ(calc(var(--w) * 1.96)); }
.face { position: absolute; inset: 0; display: flex; flex-direction: column; border-radius: calc(var(--w) * .06); overflow: hidden; background: var(--bg); backface-visibility: hidden; -webkit-backface-visibility: hidden; }
.face img { width: 100%; height: auto; aspect-ratio: 1.6; object-fit: cover; object-position: 0 0; }
.back { transform: rotateY(180deg); }
.label { flex: 1; display: flex; align-items: center; justify-content: space-between; gap: .8em; padding: 0 1em; font-size: calc(var(--w) * .046); line-height: 1.15; }
.label span:first-child { flex: none; font-weight: 600; }
.label span:last-child { text-align: right; }

ul { display: flex; flex-wrap: wrap; justify-content: center; gap: 4px clamp(4px, .6vw, 12px); max-width: 1500px; margin: 0 auto; padding: 0 var(--edge); }
li a { display: block; padding: .16em .4em .2em; border-radius: .3em; font: 900 clamp(26px, min(3vw, 4.8svh), 56px) / 1 var(--display); text-transform: uppercase; text-decoration: none; }
/* С мышью горит только то, что под курсором. На телефоне навести нельзя, там отмечен проект, который сейчас спереди */
li a:focus-visible { background: var(--bg); color: var(--fg); }
@media (hover: hover) { li a:hover { background: var(--bg); color: var(--fg); } }
@media (hover: none) { li a.on { background: var(--bg); color: var(--fg); } }
p { padding: 0 var(--edge); font-size: clamp(16px, 1.3vw, 21px); line-height: 1.4; text-align: center; color: var(--muted); }
p a { color: var(--ink); text-underline-offset: .2em; }
p a:hover { color: #b82c0d; }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }

@media (max-aspect-ratio: 1) { .around { --w: min(44vw, 24svh); } }
</style>
