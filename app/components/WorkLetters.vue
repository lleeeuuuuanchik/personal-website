<script setup lang="ts">
import { letters } from '~/data/letters'
import { everything as source, featured } from '~/data/projects'

const { $lang, $t } = useNuxtApp()
const everything = $t(source)

/**
 * Первый экран /work: каждая буква слова «Проекты» это полоса со своим проектом.
 * Полосы лежат внахлёст и только сдвигаются, поэтому страница не пересчитывается и не прыгает.
 */
const strips = [
  { shot: 'dzyrd', bg: '#2b4bf2', ink: '#fff' },
  { shot: 'seneca', bg: '#ffb5d2' },
  { shot: 'o2-school', bg: '#ff5a36' },
  { shot: 'agents-place', bg: '#1f4d43', ink: '#c9f2d8' },
  { shot: 'ngc', bg: '#8ccbff' },
  { shot: 'obolochka', bg: '#e8cdb5', ink: '#4a2412' },
  { shot: 'os-calendar', bg: '#ffc933' },
  // В других языках слово длиннее
  { shot: 'mega', bg: '#c8b6ff' },
  { shot: 'serenity', bg: '#a6ebc9' },
].slice(0, letters[$lang].length).map((s, i) => {
  const project = everything.find(p => p.shot === s.shot)!
  return { ...s, path: letters[$lang][i]!, project, own: featured.some(p => p.shot === s.shot), long: Math.max(...project.name.split(' ').map(w => w.length)) }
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
  <section ref="root" class="letters" :style="{ '--closed': strips.length - 1 }" @pointerleave="mouse = false">
    <h1 class="sr">{{ $t('Проекты') }}</h1>
    <!-- Для клавиатуры и читалок те же проекты есть плитками ниже -->
    <div aria-hidden="true">
      <NuxtLink
        v-for="(s, i) in strips" :key="s.shot" class="strip" :class="{ on: i === active, past: i > active }" tabindex="-1"
        :to="s.own ? $to(`/work/${s.shot}`) : s.project.url" :target="s.own ? undefined : '_blank'"
        :style="{ '--i': i, '--bg': s.bg, '--fg': s.ink ?? 'var(--ink)', '--long': s.long, '--letters': s.project.name.length }"
        @pointerenter="over(i, $event)" @click.capture="open(i, $event)"
      >
        <svg viewBox="0 0 100 100" preserveAspectRatio="none"><path :d="s.path" /></svg>
        <span class="label">{{ s.project.name }}</span>
        <span class="site">
          <b>{{ s.project.name }}</b>
          <img
            :src="`/work/${s.shot}-800.webp`" :srcset="`/work/${s.shot}-400.webp 400w, /work/${s.shot}-800.webp 800w, /work/${s.shot}.webp 1600w`" sizes="(max-aspect-ratio: 1) 60vw, 40vw"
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
.letters { --wide: 4; --unit: calc(100cqw / (var(--closed) + var(--wide))); --pad: calc(var(--unit) * .05 * var(--wide)); --top: 84px; --tall: calc(100cqh - var(--top) - clamp(32px, 6vw, 96px) - 28px); --flat: .4; --move: .75s cubic-bezier(.3, 1.15, .4, 1); container-type: size; overflow: hidden; background: #ffc933; }
.strip { position: absolute; inset: 0 -1px 0 0; background: var(--bg); color: var(--fg); text-decoration: none; transform: translateX(calc(var(--unit) * var(--i))); transition: transform var(--move); animation: rise .9s calc(var(--i) * .06s) cubic-bezier(.2, 1, .3, 1) backwards; }
.strip.past { transform: translateX(calc(var(--unit) * (var(--i) + var(--wide) - 1))); }
/* Первая стоит сразу: PageSpeed меряет её картинку в момент показа, а выезжающая считается обрезанной */
.strip:first-child { animation: none; }
@keyframes rise { from { translate: 0 100%; } }
svg { position: absolute; left: 0; top: var(--top); width: var(--unit); height: var(--tall); fill: currentColor; transform-origin: 0 0; transition: transform var(--move); }
.on svg { transform: scale(var(--wide), var(--flat)); }
.site { position: absolute; left: var(--pad); top: calc(var(--top) + var(--tall) * var(--flat) + var(--pad)); width: calc(var(--unit) * var(--wide) - 2 * var(--pad)); visibility: hidden; transform: translateY(70cqh) rotate(8deg); transition: transform .5s cubic-bezier(.5, 0, .8, .4), visibility 0s .5s; }
.on .site { visibility: visible; transform: none; transition: transform .75s .08s cubic-bezier(.2, 1.15, .35, 1), visibility 0s; }
b { display: block; font: 900 min(var(--unit) * var(--wide) * .9 / (var(--long) * .5), 9cqh) / .86 var(--display); text-transform: uppercase; }
img { width: 100%; height: auto; margin-top: calc(var(--pad) * .7); border-radius: clamp(8px, .9vw, 16px); box-shadow: 0 .8vw 2.4vw rgb(21 22 26 / .28); }
.label { display: none; }
/* На телефоне полосы лежат строками: слово читается сверху вниз, буквам и сайту хватает места.
   --unit высота закрытой строки, --in отступ содержимого: первая строка заходит под шапку */
@media (max-aspect-ratio: 1) {
  .letters { --wide: 6; --unit: calc((100cqh - var(--top) - clamp(32px, 6vw, 96px) - 14px) / (var(--closed) + var(--wide))); --pad: var(--edge); --slim: 15cqw; --fat: 28cqw; }
  .strip { --in: 0px; inset: 0; transform: translateY(calc(var(--top) - var(--in) + var(--unit) * var(--i))); }
  .strip:first-child { --in: var(--top); }
  .strip.past { transform: translateY(calc(var(--top) + var(--unit) * (var(--i) + var(--wide) - 1))); }
  svg { left: var(--pad); top: calc(var(--in) + var(--unit) * .13); width: var(--slim); height: calc(var(--unit) * .74); }
  .on svg { transform: scale(calc(28 / 15), calc((var(--wide) - .26) / .74)); }
  .label { position: absolute; left: calc(var(--slim) + var(--pad) * 2); top: calc(var(--in) + var(--unit) * .13); display: block; font: 900 min(var(--unit) * .74 / .7, 11cqw, (100cqw - var(--slim) - var(--pad) * 3) / (var(--letters) * .45)) / calc(var(--unit) * .74) var(--display); text-transform: uppercase; white-space: nowrap; transition: opacity .3s .3s; }
  .on .label { opacity: 0; transition: opacity .1s; }
  .site { left: calc(var(--fat) + var(--pad) * 2); top: calc(var(--in) + var(--unit) * .13); width: calc(100cqw - var(--fat) - var(--pad) * 3); transform: translateX(80cqw) rotate(8deg); }
  b { font-size: min((100cqw - var(--fat) - var(--pad) * 3) / (var(--long) * .5), var(--unit)); white-space: nowrap; }
  img { height: calc(var(--unit) * (var(--wide) - 1.4)); margin-top: calc(var(--unit) * .14); object-fit: cover; object-position: 0 0; }
}
</style>
