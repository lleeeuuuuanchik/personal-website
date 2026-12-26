<script setup lang="ts">
import { featured as source } from '~/data/projects'
import { niches } from '~/data/niches'
import { services } from '~/data/services'

const { $t, $lang } = useNuxtApp()
const featured = $t(source)

const slug = String(useRoute().params.slug)
const index = featured.findIndex(p => p.shot === slug)
if (index < 0) throw createError({ status: 404, fatal: true })
const project = featured[index]!
const host = new URL(project.url).hostname
const next = featured[(index + 1) % featured.length]!
const similar = [...$t(services), ...($lang === 'ru' ? niches : [])].filter(s => s.examples.includes(slug))

usePageSeo(`${project.title} | ${$t('Леван Лазаров')}`, project.lead, `/work/${slug}`, 'website', [
  { '@type': 'CreativeWork', 'name': project.name, 'description': project.lead, 'url': project.url, 'keywords': project.stack.join(', '), 'contributor': PERSON },
], [[$t('Проекты'), '/work'], [project.name, `/work/${slug}`]])

const { outbound } = useMetrika()
const flying = useFlying()
const name = (shot: string, part: string) => flying.value === shot ? { viewTransitionName: part } : undefined
</script>

<template>
  <div :style="{ '--bg': project.bg, '--fg': project.ink }">
    <div class="follow">
      <section class="poster toys" :style="{ '--letters': project.name.length, '--longest': Math.max(...project.name.split(' ').map(w => w.length)), ...name(slug, 'sheet') }" @pointermove="look">
        <h1 :style="name(slug, 'title')">{{ project.name }}</h1>
        <div class="devices">
          <div class="window tilt">
            <span class="bar" aria-hidden="true"><i /><i /><i /><span>{{ host }}</span></span>
            <img
              :src="`/work/${slug}.webp`" :srcset="`/work/${slug}-800.webp 800w, /work/${slug}.webp 1600w`" sizes="(max-aspect-ratio: 1) 92vw, 58vw"
              :alt="`${$t('Главная страница сайта')} ${project.name}`" width="1280" height="800" fetchpriority="high" :style="name(slug, 'shot')"
            >
          </div>
          <div class="phone tilt"><img :src="`/work/pages/${slug}-phone.webp`" :alt="`${project.name}, ${$t('на телефоне')}`" width="560" height="3940" fetchpriority="low"></div>
          <img v-for="toy in project.toys" :key="toy" class="toy" :data-toy="toy" :src="`/img/services/small/${toy}.webp`" alt="" width="320" height="320">
        </div>
        <p class="lead">{{ project.lead }}</p>
        <a class="button" :href="project.url" target="_blank" rel="noopener" @click="outbound(project, 'case_hero')">{{ $t('Открыть сайт') }}</a>
        <LazyToyScene :src="`/models/work/${slug}.glb`" />
      </section>
    </div>

    <main class="arc" :style="name(slug, 'arc')">
      <section>
        <h2>{{ $t('История') }}</h2>
        <ul class="story">
          <li v-for="[label, head, text] in project.story" :key="label" :style="{ '--long': Math.max(...head.split(' ').map(w => w.length)) }">
            <div><span>{{ label }}</span><h3>{{ head }}</h3><p>{{ text }}</p></div>
          </li>
        </ul>
      </section>

      <section class="tour">
        <div class="window">
          <span class="bar" aria-hidden="true"><i /><i /><i /><span>{{ host }}</span></span>
          <div class="view"><img :src="`/work/pages/${slug}-long.webp`" :alt="`${project.name}, ${$t('весь сайт')}`" width="1400" height="3270" loading="lazy"></div>
        </div>
        <div>
          <h2>{{ $t('Что внутри') }}</h2>
          <dl>
            <div v-for="f in project.features" :key="f.name"><dt>{{ f.name }}</dt><dd>{{ f.about }}</dd></div>
          </dl>
        </div>
      </section>

      <section class="pocket">
        <h2>{{ $t('На\u00A0телефоне') }}</h2>
        <div class="phones">
          <p class="ribbon" aria-hidden="true"><span><template v-for="i in 6" :key="i"><b>{{ project.name }}</b><b>{{ project.kind }}</b></template></span></p>
          <div v-for="i in 3" :key="i" class="phone"><img :src="`/work/pages/${slug}-phone.webp`" alt="" width="560" height="3940" loading="lazy"></div>
        </div>
      </section>

      <section class="made">
        <h2>{{ $t('На\u00A0чём') }}</h2>
        <ul><li v-for="s in project.stack" :key="s" @pointerdown="clack">{{ s }}</li></ul>
        <p>{{ $t(project.solo ? 'Сделал всё\u00A0сам' : 'Работал в\u00A0команде') }}</p>
        <p class="similar">
          {{ $t('Нужно похожее?') }}
          <template v-for="(s, i) in similar" :key="s.id">{{ i ? ', ' : ' ' }}<NuxtLink :to="$to(`/services/${s.id}`)">{{ s.h1 }}</NuxtLink></template>
        </p>
      </section>
    </main>

    <NuxtLink class="next" :to="$to(`/work/${next.shot}`)" :style="{ '--bg': next.bg, '--fg': next.ink }">
      <span class="next-body" :style="name(next.shot, 'sheet')">
        <span>{{ $t('Следующий проект') }}</span>
        <b :style="name(next.shot, 'title')">{{ next.name }}</b>
        <img :src="`/work/${next.shot}-800.webp`" alt="" width="1280" height="800" loading="lazy" :style="name(next.shot, 'shot')">
      </span>
    </NuxtLink>
  </div>
</template>

<style scoped>
/* Постер: имя во всю ширину, под ним окно сайта и телефон, нижний край уходит за дугу */
.poster { display: grid; grid-template: auto minmax(0, 1fr) / 1fr auto 1fr; column-gap: 24px; padding: 98px var(--edge) calc(clamp(32px, 6vw, 96px) + 16px); overflow: hidden; background: var(--bg); color: var(--fg); }
/* Буква этого шрифта занимает около .44 своей высоты */
.poster h1 { grid-column: 1 / -1; justify-self: center; width: fit-content; font-size: min((100vw - 2 * var(--edge)) / (var(--letters) * .44), var(--screen) * .27); white-space: nowrap; }
.devices { --wide: min(54vw, var(--screen) * .92); position: relative; grid-column: 2; align-self: start; width: var(--wide); margin-top: clamp(20px, 5svh, 56px); perspective: 1400px; }
.tilt { transform: rotateX(calc(10deg - var(--y, 0) * 10deg)) rotateY(calc(var(--x, 0) * 14deg)); transition: transform .5s var(--ease); }
.window { border-radius: clamp(12px, 1.3vw, 22px); background: var(--ink); overflow: hidden; box-shadow: 0 2vw 5vw rgb(21 22 26 / .28); }
.window img { width: 100%; height: auto; }
.bar { display: flex; align-items: center; gap: .5em; padding: .8em 1.1em; color: #c9ccd4; font-size: clamp(13px, 1vw, 16px); line-height: 1; }
.bar i { width: .75em; height: .75em; border-radius: 50%; background: var(--tomato); }
.bar i:nth-child(2) { background: #ffc933; }
.bar i:nth-child(3) { background: #a6ebc9; }
.bar span { margin-left: .8em; }
.phone { aspect-ratio: 390 / 800; border: clamp(5px, .55vw, 9px) solid var(--ink); border-radius: clamp(20px, 2.4vw, 40px); background: var(--ink); overflow: hidden; box-shadow: 0 1.6vw 4vw rgb(21 22 26 / .3); }
/* Вне потока: иначе Safari растягивает телефон по высоте снимка, хотя пропорции заданы */
.phone img { position: absolute; top: 0; left: 0; width: 100%; height: auto; border-radius: clamp(15px, 1.9vw, 32px); }
.devices .phone { position: absolute; top: 16%; right: -7%; width: 23%; rotate: 5deg; animation: rise .8s .2s cubic-bezier(.3, 1.4, .5, 1) backwards; }
@keyframes rise { from { translate: 0 60svh; } }
.toy { position: absolute; width: 21%; height: auto; animation: grow .7s cubic-bezier(.3, 1.7, .5, 1) backwards; }
.toy:nth-of-type(1) { left: -13%; top: -4%; rotate: -10deg; }
.toy:nth-of-type(2) { right: -20%; top: -7%; width: 17%; rotate: 12deg; animation-delay: .12s; }
@keyframes grow { from { scale: 0; } }
.lead { position: relative; z-index: 1; grid-area: 2 / 1; align-self: end; max-width: 20ch; font-size: clamp(17px, 1.5vw, 26px); font-weight: 500; line-height: 1.3; pointer-events: none; }
.poster .button { --face: var(--fg); z-index: 1; grid-area: 2 / 3; place-self: end; color: var(--bg); }
.poster .button:hover { --face: var(--tomato); color: var(--ink); }

main { display: grid; grid-template-columns: minmax(0, 1fr); gap: clamp(88px, 10vw, 176px); padding: clamp(24px, 4vw, 72px) var(--edge) clamp(80px, 10vw, 176px); overflow-x: clip; }
h2 { font-size: clamp(56px, 11vw, 200px); }
dl { display: grid; }
dt { font: 900 clamp(36px, 3.4vw, 64px) / .9 var(--display); text-transform: uppercase; }
dd { margin: 10px 0 0; max-width: 40ch; font-size: clamp(17px, 1.25vw, 21px); line-height: 1.4; }

/* Рассказ о проекте: четыре плитки, широкие по диагонали, первая в цвете проекта */
.story { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: clamp(8px, .9vw, 16px); margin-top: clamp(28px, 3.4vw, 60px); }
.story li { grid-column: span 5; container-type: inline-size; }
.story li:nth-child(3n + 1) { grid-column: span 7; }
.story div { --pad: clamp(22px, 2.6vw, 48px); --tile: #fff; display: flex; flex-direction: column; height: 100%; min-height: clamp(260px, 27vw, 480px); padding: var(--pad); border-radius: clamp(28px, 3.4vw, 60px); background: var(--tile); transition: rotate .5s cubic-bezier(.3, 1.8, .5, 1); }
.story li:nth-child(1) div { --tile: var(--bg); color: var(--fg); }
.story li:nth-child(2) div { --tile: var(--ink); color: var(--paper); }
.story li:nth-child(4) div { --tile: #8ccbff; }
.story li:hover div { rotate: -1deg; }
.story li:nth-child(even):hover div { rotate: 1deg; }
.story span { font-size: clamp(16px, 1.25vw, 21px); font-weight: 500; }
/* Широкие буквы вроде «М» и «Ж» занимают до .54 высоты */
.story h3 { margin: clamp(14px, 1.4vw, 26px) 0 clamp(28px, 3vw, 56px); font-size: min(clamp(52px, 7.6vw, 150px), (100cqw - 2 * var(--pad)) / (var(--long) * .54)); line-height: .92; }
.story p { max-width: 40ch; margin-top: auto; font-size: clamp(17px, 1.35vw, 23px); font-weight: 500; line-height: 1.4; text-wrap: pretty; }

/* Панель в цвете проекта: сайт листается в окне вместе со страницей */
.tour { display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: clamp(28px, 4vw, 72px); padding: clamp(20px, 3.4vw, 60px); border-radius: clamp(28px, 3.4vw, 60px); background: var(--bg); color: var(--fg); }
.tour h2 { font-size: clamp(56px, 7vw, 132px); }
.tour dl { margin-top: clamp(20px, 2.4vw, 44px); }
.tour dl > div { padding: clamp(16px, 1.6vw, 28px) 0; border-top: 2px solid color-mix(in srgb, currentColor 30%, transparent); }
.tour .window { display: flex; flex-direction: column; min-height: 420px; }
.view { position: relative; flex: 1; container-type: size; overflow: hidden; }
.view img { position: absolute; top: 0; left: 0; }
.view img, .phones img { animation: scroll 24s ease-in-out infinite alternate; }
@keyframes scroll { from { transform: translateY(var(--from, 0)); } to { transform: translateY(var(--to, calc(100cqh - 100%))); } }

/* Три телефона показывают разные места одной страницы, за ними бежит лента */
.pocket { text-align: center; }
.phones { position: relative; display: flex; justify-content: center; gap: clamp(16px, 4vw, 72px); margin: clamp(32px, 4vw, 64px) calc(var(--edge) * -1) 0; padding: 24px 0 40px; }
.phones .phone { position: relative; flex: none; width: clamp(190px, 21vw, 340px); container-type: size; }
.phones .phone:nth-of-type(1) { --from: calc(-45% + 0px); --to: -12%; margin-top: 5vw; rotate: -5deg; }
.phones .phone:nth-of-type(2) { --from: 0px; --to: -40%; }
.phones .phone:nth-of-type(3) { --from: calc(100cqh - 100%); --to: -48%; margin-top: 5vw; rotate: 5deg; }
.ribbon { position: absolute; top: 50%; left: -4vw; right: -4vw; overflow: hidden; background: var(--bg); color: var(--fg); translate: 0 -50%; rotate: -3deg; }
.ribbon span { display: flex; width: max-content; animation: run 40s linear infinite; }
.ribbon b { padding: .12em .22em .16em; font: 900 clamp(72px, 11vw, 200px) / 1 var(--display); text-transform: uppercase; white-space: nowrap; }
.ribbon b:nth-child(even) { opacity: .45; }
@keyframes run { to { transform: translateX(-50%); } }
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .view, .phones { view-timeline: --pass; }
    .view img { animation: scroll linear both; animation-timeline: --pass; animation-range: cover 25% cover 85%; }
    .phones img { animation: scroll linear both; animation-timeline: --pass; }
  }
}

/* Клавиши нажимаются */
.made ul { display: flex; flex-wrap: wrap; gap: clamp(14px, 1.6vw, 28px); margin-top: clamp(28px, 3vw, 56px); }
.made li { --deep: clamp(10px, 1vw, 18px); padding: .3em .55em .36em; border-radius: clamp(18px, 1.8vw, 32px); background: #fff; box-shadow: inset 0 0 0 2px #fff, 0 var(--deep) 0 #b9bdc7, 0 calc(var(--deep) * 1.8) 30px rgb(21 22 26 / .14); font: 900 clamp(44px, 6vw, 112px) / .9 var(--display); text-transform: uppercase; cursor: pointer; user-select: none; transition: translate .16s var(--ease), box-shadow .16s var(--ease); }
.made li:nth-child(1) { background: var(--bg); color: var(--fg); box-shadow: 0 var(--deep) 0 color-mix(in srgb, var(--bg) 65%, #000), 0 calc(var(--deep) * 1.8) 30px rgb(21 22 26 / .14); }
.made li:nth-child(odd) { rotate: -1.5deg; }
.made li:nth-child(even) { rotate: 1deg; }
.made li:hover { translate: 0 calc(var(--deep) * .4); }
.made li:active { translate: 0 var(--deep); box-shadow: 0 0 0 #b9bdc7; }
.made p { margin-top: clamp(32px, 3vw, 56px); font-size: clamp(18px, 1.5vw, 24px); color: var(--muted); }
.made .similar { margin-top: 12px; color: var(--ink); }
/* Следующий лист выглядывает снизу, под курсором поднимается */
.next { display: block; height: clamp(300px, 34vw, 600px); padding: 24px var(--edge) 0; overflow: clip; text-decoration: none; }
.next-body { position: relative; display: block; height: 100%; padding: clamp(24px, 3vw, 56px); border-radius: 20px 20px 0 0; background: var(--bg); color: var(--fg); overflow: hidden; transition: transform .5s var(--ease); }
.next:hover .next-body { transform: translateY(-16px); box-shadow: 0 16px 0 var(--bg); }
.next b { position: relative; z-index: 1; display: block; width: min-content; margin-top: 16px; font: 900 clamp(60px, 9vw, 170px) / .82 var(--display); text-transform: uppercase; }
.next img { position: absolute; top: 24%; right: 0; width: 46%; height: auto; border-radius: 12px 0 0; }
@media (max-width: 860px) {
  .tour { grid-template-columns: minmax(0, 1fr); }
  .tour .window { height: 118vw; max-height: 80svh; order: 1; margin-bottom: 4px; }
}
@media (max-width: 760px) {
  .story li:nth-child(n) { grid-column: 1 / -1; }
  .story div { min-height: 0; }
  .next { height: 380px; }
  .next img { top: 58%; width: 80%; }
}
@media (max-aspect-ratio: 1) {
  .poster { grid-template: auto auto auto minmax(0, 1fr) / minmax(0, 1fr); row-gap: 16px; }
  .poster h1 { justify-self: start; font-size: min(26vw, 188vw / var(--longest), var(--screen) * .16); white-space: normal; }
  .lead { grid-area: 2 / 1; max-width: 32ch; }
  .poster .button { grid-area: 3 / 1; justify-self: start; }
  .devices { --wide: min(84vw, var(--screen) * .56); grid-area: 4 / 1; justify-self: start; align-self: center; margin-top: 44px; }
  .devices .phone { top: 24%; width: 31%; }
  .toy:nth-of-type(1) { left: auto; right: 22%; top: -20%; width: 26%; }
  .toy:nth-of-type(2) { right: -10%; top: -8%; width: 21%; }
}
</style>
