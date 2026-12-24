<script setup lang="ts">
import { featured as source } from '~/data/projects'

/**
 * Проекты одной длинной лентой: скролл вниз везёт её вбок, всё движение на CSS от --ride. На телефоне стопка вместо ленты.
 * Где scroll-driven анимаций нет или движение отключено, ленту листают вбок руками.
 */
const { $t } = useNuxtApp()
const featured = $t(source)
const flying = useFlying()
const name = (shot: string, part: string) => flying.value === shot ? { viewTransitionName: part } : undefined

const panes = featured.map((p, i) => ({
  ...p,
  vars: { '--i': i, '--bg': p.bg, '--fg': p.ink, '--letters': p.name.length, '--longest': Math.max(...p.name.split(' ').map(w => w.length)) },
}))

const ride = useTemplateRef('ride')
/** Лента сдвинута трансформацией, поэтому к ссылке в фокусе браузер сам не доедет */
function reveal(e: FocusEvent) {
  const link = e.target as HTMLElement
  const el = ride.value!
  const strip = el.querySelector('.strip')!
  if (!link.matches(':focus-visible') || getComputedStyle(strip).overflowX !== 'clip') return
  const pane = link.closest<HTMLElement>('.pane')!
  const pace = Number(getComputedStyle(el).getPropertyValue('--pace'))
  window.scrollTo({ top: el.getBoundingClientRect().top + scrollY + pane.offsetLeft * pace })
}
</script>

<template>
  <div ref="ride" class="ride arc" :style="{ '--gaps': panes.length - 1, 'background': featured[0]!.bg }" @focusin="reveal">
    <div class="stage">
      <div class="strip">
        <div class="track">
          <article v-for="p in panes" :key="p.shot" class="pane" :style="{ ...p.vars, ...name(p.shot, 'sheet') }">
            <h3><span :style="name(p.shot, 'title')">{{ p.name }}</span></h3>
            <div class="devices">
              <div class="window">
                <span class="bar" aria-hidden="true"><i /><i /><i /></span>
                <img
                  :src="`/work/${p.shot}.webp`" :srcset="`/work/${p.shot}-800.webp 800w, /work/${p.shot}.webp 1600w`" sizes="(max-aspect-ratio: 1) 84vw, 54vw"
                  :alt="`${$t('Главная страница сайта')} ${p.name}`" width="1280" height="800" loading="lazy" :style="name(p.shot, 'shot')"
                >
              </div>
              <div class="phone"><img :src="`/work/pages/${p.shot}-phone.webp`" alt="" width="560" height="3940" loading="lazy"></div>
            </div>
            <div class="info">
              <p class="kind">{{ p.kind }}</p>
              <p>{{ p.about }}</p>
              <NuxtLink class="open" :to="$to(`/work/${p.shot}`)" :aria-label="`${$t('Смотреть проект')} ${p.name}`"><span class="button">{{ $t('Смотреть проект') }}</span></NuxtLink>
            </div>
          </article>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* --side ширина боковой дуги: панель шире экрана на неё, чтобы на остановке дуга ничего не закрывала */
.ride { --side: clamp(28px, 6vw, 96px); --pad: clamp(20px, 4vw, 72px); --pane: calc(max(100vw, 170svh) + var(--side)); --pace: 1; --low: var(--side); }
.stage { position: relative; height: 100lvh; min-height: 600px; overflow: clip; }
.strip { height: 100%; overflow-x: auto; overflow-y: clip; scroll-snap-type: x proximity; }
.track { display: flex; width: max-content; height: 100%; }
.pane { position: relative; width: var(--pane); height: 100%; padding: 96px var(--pad) calc(100lvh - 100svh + var(--low) + clamp(28px, 6svh, 64px)); display: flex; flex-direction: column; justify-content: space-between; background: var(--bg); color: var(--fg); scroll-snap-align: start; }
/* Та же дуга, что между блоками, только сбоку: следующий цвет накатывает на предыдущий */
.pane + .pane::before { content: ''; position: absolute; top: 0; bottom: 0; right: calc(100% - 1px); width: var(--side); background: inherit; clip-path: ellipse(100% 50% at 100% 50%); }
/* Буква этого шрифта занимает около .44 своей высоты */
h3 { font-size: min((var(--pane) - var(--side) - 2 * var(--pad)) / (var(--letters) * .44), 58svh); white-space: nowrap; }
h3 span { display: inline-block; }

.devices { position: absolute; right: calc(6% + var(--side)); bottom: calc(100lvh - 100svh + var(--low) + 9svh); width: min(54%, 96svh); perspective: 1600px; }
.window { border-radius: clamp(12px, 1.3vw, 22px); background: var(--ink); overflow: hidden; box-shadow: 0 2vw 5vw rgb(21 22 26 / .28); }
.window img { width: 100%; height: auto; }
.bar { display: flex; gap: 6px; padding: 12px 16px; }
.bar i { width: 10px; height: 10px; border-radius: 50%; background: var(--tomato); }
.bar i:nth-child(2) { background: #ffc933; }
.bar i:nth-child(3) { background: #a6ebc9; }
.phone { position: absolute; right: -9%; bottom: -7%; width: 25%; aspect-ratio: 390 / 800; border: clamp(5px, .55vw, 9px) solid var(--ink); border-radius: clamp(18px, 2.2vw, 36px); background: var(--ink); overflow: hidden; box-shadow: 0 1.6vw 4vw rgb(21 22 26 / .3); rotate: 5deg; }
/* Вне потока: иначе Safari растягивает телефон по высоте снимка, хотя пропорции заданы */
.phone img { position: absolute; top: 0; left: 0; width: 100%; height: auto; border-radius: clamp(13px, 1.7vw, 28px); }

.info { max-width: 26ch; font-size: clamp(18px, 1.5vw, 24px); font-weight: 500; line-height: 1.35; }
.kind { width: fit-content; margin-bottom: 14px; padding: 6px 14px; border-radius: 99px; background: var(--fg); color: var(--bg); font-size: 15px; line-height: 20px; }
.open { display: inline-block; margin-top: 24px; text-decoration: none; }
.open .button { --face: var(--fg); color: var(--bg); }
/* Нажимается вся панель */
.open::after { content: ''; position: absolute; z-index: 1; inset: 0; }
@media (hover: hover) {
  .pane:has(.open:hover) .button { --face: var(--tomato); color: var(--ink); }
}

@media (max-aspect-ratio: 1) {
  /* На телефоне проекты листаются вниз, следующий накрывает предыдущий. Вбок лента останавливалась на половине панели */
  .ride { --pane: 100vw; }
  .stage, .track { height: auto; }
  .stage, .strip { overflow: visible; }
  .track { display: block; width: auto; }
  .pane { position: sticky; top: 0; width: auto; height: 100svh; min-height: 520px; padding-bottom: calc(var(--side) + clamp(28px, 6svh, 64px)); }
  .pane + .pane::before { inset: auto 0 calc(100% - 1px); width: auto; height: var(--side); clip-path: ellipse(50% 100% at 50% 100%); }
  h3 { width: min-content; font-size: min((100vw - 2 * var(--pad)) / (var(--longest) * .47), 15svh); white-space: normal; }
  .devices { position: relative; right: auto; bottom: auto; width: min(80vw, 36svh); }
  .bar { padding: 8px 12px; }
  .phone { right: -10%; bottom: -20%; width: 31%; }
  .info { max-width: 30ch; }
}
/* Маленький телефон */
@media (max-aspect-ratio: 1) and (max-height: 780px) {
  .pane { padding-top: 84px; }
  h3 { font-size: min((100vw - 2 * var(--pad)) / (var(--longest) * .47), 14svh); }
  .devices { width: min(72vw, 34svh); }
  .info { font-size: 16px; }
  .kind { display: none; }
  .open { margin-top: 14px; }
}

/* На совсем низком экране, например на телефоне боком, панель не влезает, там лента листается руками */
@media (prefers-reduced-motion: no-preference) and (min-height: 500px) and (min-aspect-ratio: 1001/1000) {
  @supports (animation-timeline: view()) {
    .ride { --low: 0px; --run: calc(var(--pane) * var(--gaps)); --hold: calc(var(--side) + 12svh); view-timeline: --ride block; height: calc(100lvh + var(--run) * var(--pace) + var(--hold)); }
    .stage { position: sticky; top: 0; min-height: 0; }
    .strip { overflow: clip; }
    /* Не сокращать до animation: linear both: без имени минификатор превращает это в none */
    .track, h3 span, .window, .phone, .phone img { animation-timing-function: linear; animation-fill-mode: both; animation-timeline: --ride; }
    /* --hold: последняя панель немного стоит, прежде чем её накроет следующий блок */
    .track { animation-name: ride; animation-range: contain 0% contain calc(100% - var(--hold)); will-change: transform; }
    /* Панель живёт от предыдущей остановки до следующей, посередине всё стоит на своих местах */
    h3 span, .window, .phone, .phone img { animation-range: contain calc((100% - var(--hold)) * (var(--i) - 1) / var(--gaps)) contain calc((100% - var(--hold)) * (var(--i) + 1) / var(--gaps)); }
    h3 span { animation-name: drift; --far: 16vw; }
    .window { animation-name: swing; }
    .phone { animation-name: drift; --far: 22vw; }
    .phone img { animation-name: leaf; }
  }
}
@keyframes ride { to { transform: translateX(calc(var(--run) * -1)); } }
@keyframes drift { from { transform: translateX(var(--far)); } to { transform: translateX(calc(var(--far) * -1)); } }
@keyframes swing { from { transform: rotateY(-38deg); } to { transform: rotateY(38deg); } }
@keyframes leaf { to { transform: translateY(-60%); } }
</style>
