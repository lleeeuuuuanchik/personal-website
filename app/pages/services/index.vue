<script setup lang="ts">
import { featured } from '~/data/projects'
import { price, services } from '~/data/services'

usePageSeo(
  'Разработка сайтов под ключ, цены от 30 000 ₽ | Леван Лазаров',
  'Лендинг от 30 000 ₽, сайт компании от 60 000 ₽, интернет-магазин и веб-сервис от 100 000 ₽. Дизайн, фронтенд и бэкенд в одних руках.',
  '/services',
  'website',
  services.map(serviceSchema),
)

// Предметы чуть сдвигаются за указателем, ближние сильнее дальних
const hero = useTemplateRef('hero')
function look(e: PointerEvent) {
  if (e.pointerType !== 'mouse') return
  hero.value!.style.setProperty('--x', String(e.clientX / innerWidth - 0.5))
  hero.value!.style.setProperty('--y', String(e.clientY / innerHeight - 0.5))
}

const cases = (shots: string[]) => featured.filter(p => shots.includes(p.shot))
</script>

<template>
  <div>
    <div class="follow">
      <section ref="hero" class="counter" @pointermove="look">
        <nav aria-label="Все услуги">
          <NuxtLink v-for="(s, i) in services" :key="s.id" :to="{ hash: `#${s.id}` }" :style="{ '--i': i, '--deep': 1 + i * 5 % 3 }">
            <img :src="`/img/services/${s.id}.webp`" alt="" width="480" height="480">
            <span>{{ s.name }}</span>
          </NuxtLink>
        </nav>
        <div class="hero-text">
          <h1>Услуги</h1>
          <div class="pitch">
            <p>Делаю сайты под&nbsp;ключ. Можно прийти с&nbsp;одной идеей, а&nbsp;можно с&nbsp;готовым макетом</p>
            <a class="button" :href="TELEGRAM" target="_blank" rel="noopener">Обсудить задачу</a>
          </div>
        </div>
      </section>
    </div>
    <main class="arc">
      <ul>
        <li v-for="s in services" :id="s.id" :key="s.id" :style="{ '--bg': s.bg, '--fg': s.ink }">
          <h2><NuxtLink :to="`/services/${s.id}`">{{ s.name }}</NuxtLink></h2>
          <p class="about">{{ s.about }}</p>
          <p v-if="cases(s.examples).length" class="examples">
            Например:
            <template v-for="(p, i) in cases(s.examples)" :key="p.shot">{{ i ? ', ' : ' ' }}<NuxtLink :to="`/work/${p.shot}`">{{ p.name }}</NuxtLink></template>
          </p>
          <div class="deal">
            <div>
              <p class="price">{{ price(s.from) }}</p>
              <span class="more" aria-hidden="true">Подробнее</span>
            </div>
            <img :src="`/img/services/${s.id}.webp`" alt="" width="480" height="480" loading="lazy">
          </div>
        </li>
      </ul>
      <OrderReceipt />
    </main>
  </div>
</template>

<style scoped>
.counter { --size: min(33vw, var(--screen) * .36); display: flex; flex-direction: column; overflow: hidden; padding: 84px var(--edge) calc(clamp(32px, 6vw, 96px) + 16px); background: #ffc933; }
.counter nav { flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); align-items: center; }
/* Предметы падают на прилавок по очереди и стоят волной */
.counter nav a { display: grid; justify-items: center; gap: 4px; text-decoration: none; translate: calc(var(--x, 0) * var(--deep) * -22px) calc(var(--y, 0) * var(--deep) * -16px + var(--wave)); transition: translate .5s var(--ease); animation: drop .9s calc(var(--i) * .07s + .15s) both; }
.counter nav a:nth-child(odd) { --wave: -2.4svh; }
.counter nav a:nth-child(even) { --wave: 2.4svh; }
.counter img { width: clamp(56px, var(--screen) * .56 - 200px, 15vw); height: auto; max-width: none; transition: transform .5s cubic-bezier(.3, 1.8, .5, 1); }
.counter nav a:nth-child(3n + 1) img { rotate: 7deg; }
.counter nav a:nth-child(3n) img { rotate: -6deg; }
.counter span { padding: 7px 16px; border-radius: 12px; background: var(--ink); color: #fff; font-size: clamp(12px, 1.25vw, 18px); font-weight: 500; line-height: 1.3; white-space: nowrap; transition: background-color .25s; }
.counter nav a:hover img { transform: translateY(-14px) scale(1.1) rotate(-8deg); }
.counter nav a:hover span { background: #2b4bf2; }
@keyframes drop {
  from { transform: translateY(-110svh) rotate(-40deg); animation-timing-function: cubic-bezier(.5, 0, .9, .6); }
  58% { transform: none; animation-timing-function: cubic-bezier(.2, .6, .4, 1); }
  76% { transform: translateY(-34px) rotate(5deg); animation-timing-function: cubic-bezier(.6, 0, .8, .4); }
}
.counter .hero-text { display: flex; flex-direction: column-reverse; gap: calc(var(--size) * .1); }
.pitch { display: flex; flex-direction: column; align-items: flex-start; gap: 20px; }
.counter p { max-width: 24ch; font-size: clamp(18px, 1.9vw, 30px); font-weight: 500; line-height: 1.3; }
.counter h1 { margin-left: -.02em; font-size: var(--size); line-height: .78; color: #2b4bf2; }
@media (min-aspect-ratio: 5/4) {
  .counter { --size: min(25vw, var(--screen) * .42); }
  .counter .hero-text { flex-direction: row; align-items: flex-end; justify-content: space-between; }
}
@media (max-aspect-ratio: 5/4) {
  .counter nav { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .counter img { width: min(29vw, var(--screen) * .2 - 40px); }
}
main { padding: clamp(24px, 4vw, 72px) var(--edge) calc(clamp(32px, 6vw, 96px) + clamp(72px, 9vw, 160px)); }
/* Широкая и узкая карточки чередуются */
ul { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: clamp(12px, 1.3vw, 24px); }
ul li { position: relative; grid-column: span 5; scroll-margin-top: 88px; display: flex; flex-direction: column; min-height: clamp(400px, 36vw, 680px); padding: clamp(24px, 2.6vw, 48px); border-radius: clamp(24px, 2.6vw, 44px); overflow: hidden; background: var(--bg); color: var(--fg, var(--ink)); }
ul li:nth-child(4n + 2), ul li:nth-child(4n + 3) { grid-column: span 7; }
ul h2 { font-size: clamp(56px, 6.4vw, 124px); }
.about { max-width: 36ch; margin-top: clamp(16px, 1.6vw, 28px); font-size: clamp(17px, 1.35vw, 22px); font-weight: 500; line-height: 1.4; }
/* Ссылка в заголовке накрывает всю карточку, примеры остаются отдельными ссылками */
ul h2 a { text-decoration: none; }
ul h2 a::after { content: ''; position: absolute; inset: 0; border-radius: inherit; }
.examples { margin-top: 8px; }
.examples a { position: relative; z-index: 1; }
.more { display: inline-block; margin-top: 18px; padding-bottom: 2px; border-bottom: 2px solid; font-weight: 500; }
.deal { flex: 1; display: flex; align-items: flex-end; justify-content: space-between; gap: 12px; margin-top: 16px; }
.price { flex: none; width: min-content; font: 900 clamp(44px, 4.4vw, 84px) / .85 var(--display); }
.deal img { min-width: 0; width: clamp(150px, 17vw, 320px); height: auto; margin: 0 -8px -8px 0; transition: transform .5s cubic-bezier(.3, 1.8, .5, 1); }
ul li:hover .deal img { transform: translateY(-10px) scale(1.06) rotate(-8deg); }
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .deal img { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% cover 40%; }
  }
}
@keyframes rise { from { translate: 0 45%; rotate: 24deg; } }
@media (max-width: 860px) {
  ul li:nth-child(n) { grid-column: 1 / -1; min-height: 0; }
}
@media (max-width: 760px) {
  .pitch .button { display: none; }
  .counter span { padding: 5px 9px; border-radius: 9px; font-size: min(13px, 3.3vw); }
}
</style>
