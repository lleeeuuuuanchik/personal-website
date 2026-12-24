<script setup lang="ts">
import { everything, featured } from '~/data/projects'

/**
 * Первый экран /work: каждая буква слова «Проекты» это полоса со своим проектом.
 * Полосы лежат внахлёст и только сдвигаются, поэтому страница не пересчитывается и не прыгает.
 * Контуры взяты из Sofia Sans Extra Condensed 900 и растянуты на квадрат 100×100
 */
const strips = [
  { shot: 'dzyrd', bg: '#2b4bf2', ink: '#fff', path: 'M7.4 100Q5 100 5 97.9V2Q5 0 7.6 0H92.4Q95 0 95 2V97.9Q95 100 92.5 100H65.1Q62.4 100 62.4 98V20H37.6V97.7Q37.6 100 35.3 100Z' }, // П
  { shot: 'seneca', bg: '#ffb5d2', path: 'M7.7 100Q5 100 5 98V2Q5 0 7.7 0H45Q70.5 0 82.8 8.3Q95 16.6 95 33.8Q95 50.1 82.3 58.7Q69.7 67.2 45.7 67.2H41.3V98Q41.3 100 38.6 100ZM41.3 47.2H45Q52 47.2 55.3 43.9Q58.7 40.6 58.7 33.9Q58.7 26.5 55.5 23.3Q52.4 20 45.2 20H41.3Z' }, // Р
  { shot: 'o2-school', bg: '#ff5a36', path: 'M50 100Q28 100 16.5 91.2Q5 82.4 5 65.4V34.8Q5 17.6 16.5 8.8Q28 0 50 0Q72 0 83.5 8.8Q95 17.6 95 34.8V65.4Q95 82.4 83.5 91.2Q72 100 50 100ZM50 80.1Q57.2 80.1 60.2 76.6Q63.3 73.2 63.3 64.6V35.5Q63.3 26.8 60.2 23.4Q57.2 19.9 50 19.9Q42.8 19.9 39.8 23.4Q36.7 26.8 36.7 35.5V64.6Q36.7 73.2 39.8 76.6Q42.8 80.1 50 80.1Z' }, // О
  { shot: 'agents-place', bg: '#1f4d43', ink: '#c9f2d8', path: 'M8 100Q5 100 5 98V2Q5 0 8 0H92Q95 0 95 2V18Q95 20 92 20H45V40H87.5Q90.5 40 90.5 42V57.1Q90.5 59.1 87.5 59.1H45V80H92Q95 80 95 82V98Q95 100 92 100Z' }, // Е
  { shot: 'ngc', bg: '#8ccbff', path: 'M7.5 100Q5 100 5 98V2Q5 0 7.5 0H33.6Q36.1 0 36.1 2V40.9H40.1L59.1 1.1Q59.5 0.4 60.4 0.2Q61.2 0 62 0H89.2Q90.7 0 90.9 0.7Q91 1.4 90.6 2.4L67.6 47.9L94.6 97.6Q95.9 100 92.8 100H63.3Q62.5 100 61.7 99.8Q61 99.6 60.5 98.7L40.4 60.1H36.1V98Q36.1 100 33.6 100Z' }, // К
  { shot: 'obolochka', bg: '#e8cdb5', ink: '#4a2412', path: 'M35.1 100Q32.5 100 32.5 98V20H7.7Q5 20 5 18V2Q5 0 7.7 0H92.4Q95 0 95 2V18Q95 20 92.4 20H67.7V98Q67.7 100 65 100Z' }, // Т
  { shot: 'os-calendar', bg: '#ffc933', path: 'M6.9 100Q5 100 5 98V2Q5 0 6.9 0H26.3Q28.2 0 28.2 2V33.1H31.9Q47.8 33.1 55.7 41.5Q63.5 50 63.5 65.8Q63.5 82.6 56.1 91.3Q48.7 100 30.8 100ZM28.2 80H30.9Q36.3 80 38.5 76.6Q40.7 73.2 40.6 65.8Q40.6 58.4 38.2 55.2Q35.9 52.1 30.9 52.1H28.2ZM73.6 100Q71.8 100 71.8 98V2Q71.8 0 73.6 0H93.3Q95 0 95 2V98Q95 100 93.3 100Z' }, // Ы
].map((s) => {
  const project = everything.find(p => p.shot === s.shot)!
  return { ...s, project, own: featured.some(p => p.shot === s.shot), long: Math.max(...project.name.split(' ').map(w => w.length)) }
})

const { outbound } = useMetrika()
const root = useTemplateRef('root')
const active = ref(0)
let mouse = false as boolean

function over(i: number, e: PointerEvent) {
  if (e.pointerType !== 'mouse') return
  mouse = true
  active.value = i
}
/** Пальцем первое нажатие раскрывает полосу, второе открывает проект */
function open(i: number, e: MouseEvent) {
  if (i !== active.value) {
    e.preventDefault()
    e.stopPropagation()
    active.value = i
    clack()
  }
  else if (!strips[i]!.own) outbound(strips[i]!.project, 'projects_hero')
}

// Пока на буквы не навели, полосы раскрываются по очереди
onMounted(() => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return
  let timer: ReturnType<typeof setInterval> | undefined
  const seen = new IntersectionObserver(([entry]) => {
    clearInterval(timer)
    if (entry!.isIntersecting) timer = setInterval(() => { if (!mouse) active.value = (active.value + 1) % strips.length }, 2800)
  }, { threshold: 0.5 })
  seen.observe(root.value!)
  onBeforeUnmount(() => {
    clearInterval(timer)
    seen.disconnect()
  })
})
</script>

<template>
  <section ref="root" class="letters" @pointerleave="mouse = false">
    <h1 class="sr">Проекты</h1>
    <!-- Для клавиатуры и читалок те же проекты есть плитками ниже -->
    <div aria-hidden="true">
      <NuxtLink
        v-for="(s, i) in strips" :key="s.shot" class="strip" :class="{ on: i === active, past: i > active }" tabindex="-1"
        :to="s.own ? `/work/${s.shot}` : s.project.url" :target="s.own ? undefined : '_blank'"
        :style="{ '--i': i, '--bg': s.bg, '--fg': s.ink ?? 'var(--ink)', '--long': s.long }"
        @pointerenter="over(i, $event)" @click.capture="open(i, $event)"
      >
        <svg viewBox="0 0 100 100" preserveAspectRatio="none"><path :d="s.path" /></svg>
        <span class="site">
          <b>{{ s.project.name }}</b>
          <img
            :src="`/work/${s.shot}-800.webp`" :srcset="`/work/${s.shot}-400.webp 400w, /work/${s.shot}-800.webp 800w, /work/${s.shot}.webp 1600w`" sizes="(max-aspect-ratio: 1) 50vw, 40vw"
            alt="" width="1280" height="800" :fetchpriority="i ? 'low' : 'high'"
          >
        </span>
      </NuxtLink>
    </div>
  </section>
</template>

<style scoped>
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
/* --wide во сколько раз раскрытая полоса шире, --unit ширина закрытой */
.letters { --wide: 4; --unit: calc(100cqw / (6 + var(--wide))); --pad: calc(var(--unit) * .05 * var(--wide)); --top: 84px; --tall: calc(100cqh - var(--top) - clamp(32px, 6vw, 96px) - 28px); --flat: .4; --move: .75s cubic-bezier(.3, 1.15, .4, 1); container-type: size; overflow: hidden; background: #ffc933; }
.strip { position: absolute; inset: 0 -1px 0 0; background: var(--bg); color: var(--fg); text-decoration: none; transform: translateX(calc(var(--unit) * var(--i))); transition: transform var(--move); animation: rise .9s calc(var(--i) * .06s) cubic-bezier(.2, 1, .3, 1) backwards; }
.strip.past { transform: translateX(calc(var(--unit) * (var(--i) + var(--wide) - 1))); }
@keyframes rise { from { translate: 0 100%; } }
svg { position: absolute; left: 0; top: var(--top); width: var(--unit); height: var(--tall); fill: currentColor; transform-origin: 0 0; transition: transform var(--move); }
.on svg { transform: scale(var(--wide), var(--flat)); }
.site { position: absolute; left: var(--pad); top: calc(var(--top) + var(--tall) * var(--flat) + var(--pad)); width: calc(var(--unit) * var(--wide) - 2 * var(--pad)); visibility: hidden; transform: translateY(70cqh) rotate(8deg); transition: transform .5s cubic-bezier(.5, 0, .8, .4), visibility 0s .5s; }
.on .site { visibility: visible; transform: none; transition: transform .75s .08s cubic-bezier(.2, 1.15, .35, 1), visibility 0s; }
b { display: block; font: 900 min(var(--unit) * var(--wide) * .9 / (var(--long) * .5), 9cqh) / .86 var(--display); text-transform: uppercase; }
img { width: 100%; height: auto; margin-top: calc(var(--pad) * .7); border-radius: clamp(8px, .9vw, 16px); box-shadow: 0 .8vw 2.4vw rgb(21 22 26 / .28); }
@media (max-aspect-ratio: 1) {
  .letters { --wide: 6; }
  /* Полоса высокая и узкая, поэтому сайт показан левым краем */
  img { height: 34cqh; object-fit: cover; object-position: 0 0; }
}
</style>
