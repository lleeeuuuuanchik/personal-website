<script setup lang="ts">
import { everything } from '~/data/projects'
import { nichesIn, helpline } from '~/data/niches'
import { services as source } from '~/data/services'

const { $t, $lang } = useNuxtApp()
const niches = $t(nichesIn($lang))
const services = [...$t(source), ...niches]

const index = services.findIndex(s => s.id === useRoute().params.id)
if (index < 0) throw createError({ status: 404, fatal: true })
const service = services[index]!
const niche = niches.find(s => s.id === service.id)
const next = services[(index + 1) % services.length]!
const others = services.filter(s => s !== service)

usePageSeo(`${service.title} | ${$t('Леван Лазаров')}`, service.description, `/services/${service.id}`, 'website', [serviceSchema(service, $lang)], [[$t('Услуги'), '/services'], [service.name, `/services/${service.id}`]])

const { reachGoal } = useMetrika()
const link = `${TELEGRAM}?text=${encodeURIComponent(`${$t('Привет! Хочу обсудить:')} ${$lang === 'de' ? service.name : service.name.toLowerCase()}.`)}`
const examples = $t(service.examples.map(shot => [...everything, helpline].find(p => p.shot === shot)!))

// Грузинские буквы шире, без поправки длинный заголовок вылезает за поля
const wide = $lang === 'ka' ? 1.06 : 1
// Белый на странице не выделяется, поэтому у белой услуги вместо него цвет круга
const light = service.bg === '#ffffff'
const accent = { '--accent': light ? service.spot : service.bg, '--on-accent': service.ink }

const open = ref(0)
function toggle(i: number) {
  open.value = open.value === i ? -1 : i
  clack()
}
</script>

<template>
  <div>
    <div class="follow">
      <section class="stage toys" :style="{ '--bg': service.bg, '--fg': service.ink, '--spot': service.spot, '--letters': service.h1.length * wide, '--longest': Math.max(...service.h1.split(' ').map(w => w.length)) * wide, '--sticker': light ? '#ffc933' : undefined }">
        <h1>{{ service.h1 }}</h1>
        <div class="scene">
          <img class="main" data-toy="main" :src="`/img/services/${service.id}.webp`" alt="" width="480" height="480" fetchpriority="high">
          <img v-for="toy in service.toys" :key="toy" class="small" :data-toy="toy" :src="`/img/services/small/${toy}.webp`" alt="" width="320" height="320">
          <p class="tag"><span><template v-if="niche?.per"><b>{{ $money(service.from!, true) }}</b> {{ niche.per }}</template><template v-else-if="service.from">{{ $t('от') }} <b>{{ $money(service.from) }}</b></template><template v-else>{{ $t('цена после разговора') }}</template></span></p>
        </div>
        <p class="lead">{{ service.lead }}</p>
        <a class="button" :href="link" target="_blank" rel="noopener" @click="reachGoal('discuss_click', { service_type: service.id, button_location: 'service_hero' })">{{ niche?.call ?? $t('Обсудить задачу') }}</a>
        <LazyToyScene :src="`/models/services/${service.id}.glb`" />
      </section>
    </div>

    <main class="arc" :style="accent">
      <section>
        <h2>{{ $t('Что входит') }}</h2>
        <div class="inside toys">
          <article v-for="f in service.inside" :key="f.name">
            <img :data-toy="f.toy" :src="`/img/services/small/${f.toy}.webp`" alt="" width="320" height="320" loading="lazy">
            <h3>{{ f.name }}</h3>
            <p>{{ f.about }}</p>
          </article>
          <LazyToyScene hydrate-on-visible :src="`/models/services/${service.id}-inside.glb`" />
        </div>
      </section>
      <section v-if="niche">
        <h2>{{ niche.tasks.title }}</h2>
        <ul class="tasks">
          <li v-for="[name, about] in niche.tasks.list" :key="name"><h3>{{ name }}</h3><p>{{ about }}</p></li>
        </ul>
      </section>
      <section v-if="examples.length">
        <h2>{{ $t('Уже делал') }}</h2>
        <WorkTiles :projects="examples" />
      </section>
      <section>
        <h2>{{ $t('Спрашивают') }}</h2>
        <div class="faq">
          <div v-for="(f, i) in service.faq" :key="f.q" class="ask" :class="{ open: open === i }">
            <h3><button type="button" :aria-expanded="open === i" :aria-controls="`answer-${i}`" @click="toggle(i)">{{ f.q }}</button></h3>
            <div :id="`answer-${i}`" class="answer"><div><p>{{ f.a }}</p></div></div>
          </div>
        </div>
      </section>
      <!-- Ботов и ИИ экранами не измерить, у них цена после разговора -->
      <OrderBuilder v-if="!niche || niche.like" :service="niche?.like ?? service.name" />
      <nav class="others" aria-labelledby="others">
        <h2 id="others">{{ $t('Ещё делаю') }}</h2>
        <ul><li v-for="s in others" :key="s.id" :style="{ '--bg': s.bg, '--fg': s.ink }"><NuxtLink :to="$to(`/services/${s.id}`)">{{ s.name }}</NuxtLink></li></ul>
      </nav>
    </main>

    <NuxtLink class="next" :to="$to(`/services/${next.id}`)" :style="{ '--bg': next.bg, '--fg': next.ink }">
      <span class="next-body">
        <span>{{ $t('Следующая услуга') }}</span>
        <b>{{ next.name }}</b>
        <img :src="`/img/services/${next.id}.webp`" alt="" width="480" height="480" loading="lazy">
      </span>
    </NuxtLink>
  </div>
</template>

<style scoped>
/* Постер: название во всю ширину, под ним предмет на круге, по бокам текст и кнопка */
.stage { display: grid; grid-template: auto minmax(0, 1fr) / 1fr auto 1fr; column-gap: 24px; padding: 98px var(--edge) calc(clamp(32px, 6vw, 96px) + 16px); overflow: hidden; background: var(--bg); color: var(--fg, var(--ink)); }
/* Буква этого шрифта занимает около .44 своей высоты */
.stage h1 { grid-column: 1 / -1; justify-self: center; font-size: min((100vw - 2 * var(--edge)) / (var(--letters) * .44), var(--screen) * .26); white-space: nowrap; }
.scene { --size: min(40vw, var(--screen) * .56); position: relative; grid-column: 2; align-self: end; width: var(--size); height: var(--size); }
.scene::before { content: ''; position: absolute; inset: 12% -6% auto; aspect-ratio: 1; border-radius: 50%; background: var(--spot); animation: grow .8s cubic-bezier(.3, 1.5, .5, 1) backwards; }
.scene img { position: absolute; height: auto; max-width: none; }
.scene .main { inset: 0; width: 100%; animation: land 1s backwards; }
.scene .small { width: 30%; animation: grow .7s cubic-bezier(.3, 1.7, .5, 1) .4s backwards; }
.scene .small:nth-of-type(2) { left: -26%; top: 12%; rotate: -14deg; }
.scene .small:nth-of-type(3) { right: -30%; top: 56%; rotate: 12deg; animation-delay: .52s; }
@keyframes grow { from { scale: 0; } }
@keyframes land {
  from { translate: 0 -120svh; animation-timing-function: cubic-bezier(.5, 0, .9, .6); }
  55% { translate: 0 0; animation-timing-function: cubic-bezier(.2, .6, .5, 1); }
  74% { translate: 0 -5svh; animation-timing-function: cubic-bezier(.5, 0, .8, .4); }
}
/* Наклейка с ценой: три повёрнутых квадрата складываются в звезду */
.tag { position: absolute; z-index: 1; top: -2%; right: -30%; display: grid; place-items: center; width: clamp(112px, 34%, 190px); aspect-ratio: 1; color: var(--ink); text-align: center; rotate: 10deg; pointer-events: none; animation: grow .6s cubic-bezier(.3, 1.8, .5, 1) 1s backwards; }
.tag:lang(ka) b { font-size: .8em; }
.tag::before, .tag::after, .tag span::before { content: ''; position: absolute; z-index: -1; inset: 12%; border-radius: 12%; background: var(--sticker, #fff); }
.tag::after { rotate: 30deg; }
.tag span::before { rotate: 60deg; }
.tag span { max-width: 6em; font: 900 clamp(20px, 2vw, 30px) / .9 var(--display); }
.tag b { display: block; font-size: 1.2em; white-space: nowrap; }
.lead { position: relative; z-index: 1; grid-area: 2 / 1; align-self: end; max-width: 22ch; font-size: clamp(18px, 1.7vw, 28px); font-weight: 500; line-height: 1.3; pointer-events: none; }
.stage .button { --face: var(--fg, var(--ink)); z-index: 1; grid-area: 2 / 3; place-self: end; color: var(--bg); }
.stage .button:hover { --face: var(--spot); color: var(--ink); }
/* Наклонённые карточки и окна не должны расширять страницу */
main { overflow-x: clip; display: grid; grid-template-columns: minmax(0, 1fr); gap: clamp(80px, 10vw, 176px); padding: clamp(80px, 10vw, 176px) var(--edge); }
h2 { font-size: clamp(56px, 11vw, 200px); }
main > section > h2 + * { margin-top: clamp(32px, 4vw, 72px); }
/* Карточки висят вразнобой, предмет выглядывает за верхний край */
.inside { position: relative; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: clamp(12px, 1.3vw, 24px); padding: clamp(64px, 6.4vw, 120px) 0 clamp(32px, 3vw, 56px); }
article { --turn: -2.5deg; display: flex; flex-direction: column; padding: 0 clamp(20px, 1.8vw, 34px) clamp(24px, 2.2vw, 40px); border-radius: clamp(24px, 2.6vw, 44px); background: #ffb5d2; rotate: var(--turn); transition: rotate .5s cubic-bezier(.3, 1.8, .5, 1), translate .5s cubic-bezier(.3, 1.8, .5, 1); }
article:nth-child(2) { --turn: 2deg; margin: 36px 0 -36px; background: #a6ebc9; }
article:nth-child(3) { --turn: -1.5deg; background: #ffc933; }
article:nth-child(4) { --turn: 3deg; margin: 36px 0 -36px; background: #8ccbff; }
article:hover { rotate: 0deg; translate: 0 -10px; }
article img { align-self: center; width: 86%; height: auto; margin: -16% 0 clamp(20px, 3vw, 56px); }
article h3 { margin-top: auto; font-size: clamp(40px, 3.5vw, 68px); }
article p { min-height: 5.6em; margin-top: 14px; font-size: clamp(17px, 1.25vw, 21px); font-weight: 500; line-height: 1.4; }
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    article { animation: hang linear backwards; animation-timeline: view(); animation-range: entry 0% entry 70%; }
    article:nth-child(even) { animation-range: entry 10% entry 90%; }
  }
}
@keyframes hang { from { transform: translateY(45%) rotate(14deg); } }
/* Задачи: крупное название слева, пояснение справа */
.tasks li { display: grid; grid-template-columns: 5fr 7fr; gap: 12px clamp(20px, 4vw, 72px); align-items: baseline; padding: clamp(20px, 2vw, 34px) 0; border-top: 3px solid var(--ink); }
.tasks li:last-child { border-bottom: 3px solid var(--ink); }
.tasks h3 { font-size: clamp(36px, 4.2vw, 80px); }
.tasks p { max-width: 46ch; font-size: clamp(18px, 1.5vw, 24px); font-weight: 500; line-height: 1.4; }
/* Вопрос раскрывается вместе с цветом, высоту ведёт строка сетки */
.faq { display: grid; gap: 10px; }
.ask { --move: .55s cubic-bezier(.3, 1.25, .4, 1); border-radius: clamp(22px, 2.2vw, 36px); background: #fff; transition: background-color .35s, color .35s; }
.ask.open { background: var(--accent); color: var(--on-accent, var(--ink)); }
.ask h3 { font: inherit; text-transform: none; }
.ask button { display: flex; align-items: center; justify-content: space-between; gap: 24px; width: 100%; padding: clamp(20px, 1.9vw, 32px) clamp(20px, 2.4vw, 40px); border: 0; border-radius: inherit; background: none; color: inherit; font: 500 clamp(20px, 2.2vw, 36px) / 1.2 'Onest Variable', system-ui, sans-serif; text-align: left; cursor: pointer; transition: padding var(--move); }
.ask:not(.open) button:hover { padding-left: clamp(30px, 3.4vw, 56px); }
.ask button::after { content: ''; flex: none; width: clamp(40px, 3.4vw, 56px); aspect-ratio: 1; border-radius: 50%; background: linear-gradient(currentColor, currentColor) 50% / 40% 3px no-repeat, linear-gradient(currentColor, currentColor) 50% / 3px 40% no-repeat, rgb(128 134 148 / .22); transition: rotate var(--move); }
.ask.open button::after { rotate: 135deg; }
.answer { display: grid; grid-template-rows: 0fr; visibility: hidden; transition: grid-template-rows .45s var(--ease), visibility .45s; }
.open .answer { grid-template-rows: 1fr; visibility: visible; }
.answer > div { overflow: hidden; }
.answer p { max-width: 62ch; padding: 0 clamp(20px, 2.4vw, 40px) clamp(24px, 2.4vw, 40px); font-size: clamp(18px, 1.4vw, 22px); opacity: 0; translate: 0 24px; transition: opacity .2s, translate .45s var(--ease); }
.open .answer p { opacity: 1; translate: 0 0; transition: opacity .4s .12s, translate .55s var(--ease) .06s; }
.order { margin-top: 0; }
/* Остальные услуги: таблички в своих цветах */
.others ul { display: flex; flex-wrap: wrap; gap: clamp(8px, .8vw, 14px); margin-top: clamp(28px, 3vw, 56px); }
.others a { display: block; padding: .24em .5em .32em; border-radius: clamp(18px, 1.8vw, 32px); background: var(--bg); color: var(--fg, var(--ink)); font: 900 clamp(40px, 5.6vw, 104px) / .9 var(--display); text-transform: uppercase; text-decoration: none; transition: rotate .4s cubic-bezier(.3, 1.8, .5, 1); }
.others a:hover { rotate: -2deg; }
/* Лист следующей услуги выглядывает снизу, под курсором поднимается */
.next { display: block; height: clamp(260px, 26vw, 460px); padding: 24px var(--edge) 0; overflow: clip; text-decoration: none; }
.next-body { position: relative; display: block; height: 100%; padding: clamp(24px, 3vw, 56px); border-radius: 20px 20px 0 0; background: var(--bg); color: var(--fg, var(--ink)); overflow: hidden; transition: transform .5s var(--ease); }
.next:hover .next-body { transform: translateY(-16px); box-shadow: 0 16px 0 var(--bg); }
.next b { position: relative; z-index: 1; display: block; margin-top: 16px; font: 900 clamp(52px, 9vw, 170px) / .82 var(--display); text-transform: uppercase; }
.next img { position: absolute; top: 12%; right: 4%; width: min(26vw, 420px); height: auto; }
@media (max-width: 1100px) { .inside { grid-template-columns: 1fr 1fr; row-gap: 72px; } article img { width: 62%; } }
@media (max-width: 760px) {
  .tasks li { grid-template-columns: minmax(0, 1fr); }
  .inside { grid-template-columns: minmax(0, 1fr); row-gap: 28px; padding-top: 12px; }
  article:nth-child(n) { --turn: -1deg; position: relative; margin: 0; padding: 26px 20px; }
  article:nth-child(even) { --turn: 1.2deg; }
  article img { position: absolute; right: 8px; top: -26px; width: 116px; margin: 0; }
  article h3 { padding-right: 104px; font-size: clamp(38px, 11vw, 44px); }
  article p { min-height: 0; }
  .next img { top: auto; bottom: -8%; width: 42vw; }
}
@media (max-aspect-ratio: 1) {
  .stage { grid-template: auto minmax(0, 1fr) auto auto / minmax(0, 1fr); row-gap: 16px; }
  .stage h1 { justify-self: start; font-size: min(17.5vw, (100vw - 2 * var(--edge)) / (var(--longest) * .46), var(--screen) * .1); white-space: normal; }
  .scene { --size: min(62vw, var(--screen) * .36, var(--screen) - 500px); grid-column: 1; place-self: center; }
  .scene::before { inset: 0 -3% auto; }
  .scene .small:nth-of-type(2) { left: -20%; }
  .scene .small:nth-of-type(3) { right: -20%; }
  .tag { right: auto; left: 72%; }
  .lead { grid-area: 3 / 1; max-width: 34ch; }
  .stage .button { grid-area: 4 / 1; justify-self: start; }
}
</style>
