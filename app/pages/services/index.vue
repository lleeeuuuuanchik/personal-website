<script setup lang="ts">
import { featured } from '~/data/projects'
import { niches } from '~/data/niches'
import { services as source } from '~/data/services'

const { $lang, $t } = useNuxtApp()
const services = $t(source)

usePageSeo(
  $t('Разработка сайтов под ключ, цены от 30 000 ₽ | Леван Лазаров'),
  $t('Лендинг от 30 000 ₽, сайт компании от 60 000 ₽, интернет-магазин и веб-сервис от 100 000 ₽. Дизайн, фронтенд и бэкенд в одних руках.'),
  '/services',
  'website',
  services.map(s => serviceSchema(s, $lang)),
)

const cases = (shots: string[]) => $t(featured.filter(p => shots.includes(p.shot)))
</script>

<template>
  <div>
    <div class="follow">
      <ServiceWheel />
    </div>
    <main class="arc">
      <ul>
        <li v-for="s in services" :id="s.id" :key="s.id" :style="{ '--bg': s.bg, '--fg': s.ink }">
          <h2><NuxtLink :to="$to(`/services/${s.id}`)">{{ s.name }}</NuxtLink></h2>
          <p class="about">{{ s.about }}</p>
          <p v-if="cases(s.examples).length" class="examples">
            {{ $t('Например:') }}
            <template v-for="(p, i) in cases(s.examples)" :key="p.shot">{{ i ? ', ' : ' ' }}<NuxtLink :to="$to(`/work/${p.shot}`)">{{ p.name }}</NuxtLink></template>
          </p>
          <div class="deal">
            <div>
              <p class="price">{{ $price(s.from) }}</p>
              <span class="more" aria-hidden="true">{{ $t('Подробнее') }}</span>
            </div>
            <img :src="`/img/services/${s.id}.webp`" alt="" width="480" height="480" loading="lazy">
          </div>
        </li>
      </ul>
      <nav v-if="$lang === 'ru'" class="niches" aria-labelledby="niches">
        <h2 id="niches">Под задачу</h2>
        <div><NuxtLink v-for="s in niches" :key="s.id" :to="`/services/${s.id}`" :style="{ '--bg': s.bg, '--fg': s.ink }">{{ s.name }}<img :src="`/img/services/${s.id}.webp`" alt="" width="480" height="480" loading="lazy"></NuxtLink></div>
      </nav>
      <TeachCard v-else />
      <OrderBuilder />
    </main>
  </div>
</template>

<style scoped>
main { padding: clamp(24px, 4vw, 72px) var(--edge) calc(clamp(32px, 6vw, 96px) + clamp(72px, 9vw, 160px)); }
/* Широкая и узкая карточки чередуются */
ul { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: clamp(12px, 1.3vw, 24px); }
ul li { position: relative; grid-column: span 5; scroll-margin-top: 88px; display: flex; flex-direction: column; min-height: clamp(400px, 36vw, 680px); padding: clamp(24px, 2.6vw, 48px); border-radius: clamp(24px, 2.6vw, 44px); overflow: hidden; background: var(--bg); color: var(--fg, var(--ink)); }
ul li:nth-child(4n + 2), ul li:nth-child(4n + 3) { grid-column: span 7; }
ul h2 { font-size: clamp(min(56px, 15vw), 6.4vw, 124px); }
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
.niches, .teach { margin-top: clamp(80px, 10vw, 176px); }
.niches h2 { font-size: clamp(56px, 11vw, 200px); }
.niches div { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: clamp(12px, 1.3vw, 24px); margin-top: clamp(32px, 4vw, 72px); }
.niches a { display: flex; flex-direction: column; justify-content: space-between; padding: clamp(20px, 1.8vw, 34px); border-radius: clamp(24px, 2.6vw, 44px); background: var(--bg); color: var(--fg, var(--ink)); font: 900 clamp(min(34px, 8.6vw), 3vw, 60px) / .9 var(--display); text-transform: uppercase; text-decoration: none; }
.niches img { align-self: flex-end; width: 78%; height: auto; margin: 16px -8px -8px 0; transition: transform .5s cubic-bezier(.3, 1.8, .5, 1); }
.niches a:hover img { transform: translateY(-10px) scale(1.06) rotate(-8deg); }
/* Пятая, последняя, занимает ряд целиком */
@media (max-width: 1100px) { .niches div { grid-template-columns: 1fr 1fr; } .niches a:last-child { grid-column: 1 / -1; flex-direction: row; } .niches a:last-child img { width: 36%; } }
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .deal img { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% cover 40%; }
  }
}
@keyframes rise { from { translate: 0 45%; rotate: 24deg; } }
@media (max-width: 860px) {
  ul li:nth-child(n) { grid-column: 1 / -1; min-height: 0; }
}
</style>
