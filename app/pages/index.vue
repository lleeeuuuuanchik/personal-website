<script setup lang="ts">
import { featured, projects } from '~/data/projects'

const title = 'Леван Лазаров — дизайнер и фулстак-разработчик'
const description = 'Проектирую интерфейсы и сам довожу их до запуска: дизайн, фронтенд на Vue и Nuxt, бэкенд. 15 проектов: клиники, магазины, ИИ-сервисы.'
const { siteUrl } = useRuntimeConfig().public

usePageSeo(title, description, '/', 'profile')
useHead({
  script: [{
    type: 'application/ld+json',
    innerHTML: JSON.stringify({
      '@context': 'https://schema.org',
      '@type': 'ProfilePage',
      'mainEntity': {
        '@type': 'Person',
        'name': 'Леван Лазаров',
        'alternateName': 'Levan Lazarov',
        'jobTitle': 'Дизайнер и фулстак-разработчик',
        'telephone': '+79631798877',
        'sameAs': [TELEGRAM],
        ...(siteUrl && { url: `${siteUrl}/` }),
      },
    }),
  }],
})

// Предмет стоит перед словом и не отрывается от него при переносе строки
const statement: { word: string, toy?: string }[] = [
  { word: 'Рисую' }, { word: 'интерфейс,', toy: 'pencil' }, { word: 'пишу' }, { word: 'код', toy: 'code' },
  { word: 'и' }, { word: 'сам' }, { word: 'довожу' }, { word: 'проект', toy: 'rocket' }, { word: 'до\u00A0запуска' },
]
const skills = [
  { name: 'Дизайн', about: 'Интерфейсы, сайты и\u00A0магазины от\u00A0идеи до\u00A0готовых макетов', image: 'design', bg: '#ffb5d2' },
  { name: 'Фронтенд', about: 'Vue и\u00A0Nuxt, анимации, скорость загрузки и\u00A0SEO', image: 'frontend', bg: '#ffc933' },
  { name: 'Бэкенд', about: 'API, базы данных, админки и\u00A0выкладка на\u00A0сервер', image: 'backend', bg: '#a6ebc9' },
]

// Палитры первого экрана, переключает клавиша «Л»
const palettes = [
  { bg: '#ffb5d2', name: '#f03a17', text: '#15161a' },
  { bg: '#ffc933', name: '#2b4bf2', text: '#15161a' },
  { bg: '#1f4d43', name: '#c9f2d8', text: '#ffffff' },
  { bg: '#ff5a36', name: '#15161a', text: '#15161a' },
]
const palette = ref(0)
const colors = computed(() => palettes[palette.value]!)

// Проект, который сейчас раскрывается в страницу
const flying = useFlying()
const name = (shot: string | undefined, part: string) => flying.value === shot ? { viewTransitionName: part } : undefined

// Список выше экрана, поэтому он прилипает нижним краем: для этого нужна его высота
const more = useTemplateRef('more')
const tall = ref(1e6)
onMounted(() => {
  const size = new ResizeObserver(() => { tall.value = more.value?.offsetHeight ?? 1e6 })
  size.observe(more.value!)
  onBeforeUnmount(() => size.disconnect())
})

// Превью едет за указателем. Пока на экране есть футер, оно спрятано
const hovered = ref(-1)
const covered = ref(false)
const active = computed(() => covered.value ? -1 : hovered.value)
/** Последний показанный проект: лента не перематывается, пока превью исчезает */
const shown = ref(0)
const preview = useTemplateRef('preview')
let x = 0
let y = 0
let px = 0
let py = 0
let frame = 0
let last = 0
function follow(now: number) {
  // Доля пути считается от времени, поэтому на 60 и 120 Гц скорость одна
  const k = 1 - Math.exp(-(now - last) / 110)
  last = now
  px += (x - px) * k
  py += (y - py) * k
  if (preview.value) preview.value.style.translate = `${px}px ${py}px`
  frame = active.value < 0 ? 0 : requestAnimationFrame(follow)
}
function move(e: PointerEvent) {
  x = e.clientX
  y = e.clientY
}
function enter(i: number, e: PointerEvent) {
  if (e.pointerType !== 'mouse') return
  move(e)
  hovered.value = i
}
watch(active, (i, was) => {
  if (i < 0) return
  shown.value = i
  if (was < 0) [px, py] = [x, y]
  if (frame) return
  last = performance.now()
  frame = requestAnimationFrame(follow)
})
onMounted(() => {
  // Запас сверху на дугу футера
  const seen = new IntersectionObserver(([entry]) => { covered.value = entry!.isIntersecting }, { rootMargin: '0px 0px 100px 0px' })
  seen.observe(document.getElementById('contact')!)
  onBeforeUnmount(() => seen.disconnect())
})
onBeforeUnmount(() => cancelAnimationFrame(frame))
</script>

<template>
  <div class="home">
    <HelloIntro />
    <div class="follow">
      <section class="hero" :style="{ '--hero-bg': colors.bg, '--hero-name': colors.name, '--hero-text': colors.text }">
        <div class="hero-text">
          <p class="role">Дизайнер и&nbsp;фулстак-разработчик</p>
          <h1><span>Леван</span> <span>Лазаров</span></h1>
        </div>
        <LazyToyObjects
          hydrate-on-idle
          @palette="palette = (palette + 1) % palettes.length"
        />
      </section>
    </div>

    <main>
      <section id="about" class="about">
        <h2 class="sr">Обо мне</h2>
        <p class="statement">
          <template v-for="(s, i) in statement" :key="i">
            <span><img v-if="s.toy" :class="s.toy" :src="`/img/about/${s.toy}.webp`" alt="" width="320" height="320" loading="lazy">{{ s.word }}</span>{{ ' ' }}
          </template>
        </p>
        <p class="note">Между макетом и&nbsp;готовым сайтом ничего не&nbsp;теряется</p>
        <dl>
          <div v-for="(s, i) in skills" :key="s.name" :style="{ '--n': i - 1, 'background': s.bg }">
            <dt><img :src="`/img/about/${s.image}.webp`" alt="" width="720" height="640" loading="lazy">{{ s.name }}</dt>
            <dd>{{ s.about }}</dd>
          </div>
        </dl>
      </section>

      <section id="work" class="work">
        <h2>Проекты</h2>
        <article
          v-for="(p, i) in featured" :key="p.url" class="sheet"
          :style="{ '--bg': p.bg, '--fg': p.ink, '--i': i }"
        >
          <p class="tab">{{ p.kind }}</p>
          <div class="sheet-body" :style="name(p.shot, 'sheet')">
            <div class="sheet-text">
              <h3 :style="name(p.shot, 'title')">{{ p.name }}</h3>
              <p>{{ p.about }}</p>
              <NuxtLink class="open" :to="`/work/${p.shot}`" :aria-label="`Смотреть проект ${p.name}`">Смотреть проект</NuxtLink>
            </div>
            <img
              :src="`/work/${p.shot}.webp`" :srcset="`/work/${p.shot}-800.webp 800w, /work/${p.shot}.webp 1600w`"
              sizes="(max-width: 760px) 92vw, 57vw" :alt="`Главная страница ${p.name}`" width="1280" height="800" loading="lazy" :style="name(p.shot, 'shot')"
            >
          </div>
        </article>
      </section>

      <section ref="more" class="more" :style="{ '--tall': `${tall}px` }" @pointermove="move" @pointerleave="hovered = -1">
        <h2>Это не всё</h2>
        <ul>
          <li v-for="(p, i) in projects" :key="p.url">
            <a :href="p.url" target="_blank" rel="noopener" @pointerenter="enter(i, $event)">
              <span class="name">{{ p.name }}</span>
              <span class="what">{{ p.about }}</span>
            </a>
          </li>
        </ul>
        <div ref="preview" class="preview" :class="{ on: active >= 0 }" aria-hidden="true">
          <div class="reel" :style="{ transform: `translateY(${-100 * shown}%)` }">
            <div v-for="p in projects" :key="p.url" class="slide">
              <img v-if="p.shot" :src="`/work/${p.shot}-800.webp`" alt="" width="1280" height="800" loading="lazy">
              <span v-else>{{ p.name }}</span>
            </div>
          </div>
        </div>
      </section>
    </main>

  </div>
</template>

<style scoped>
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }

main { position: relative; background: var(--paper); }
/* Запас высотой с футер: список стоит на месте, пока его накрывает футер */
main::after { content: ''; display: block; height: var(--foot); }
.hero { display: flex; flex-direction: column; justify-content: flex-end; overflow: hidden; user-select: none; background: var(--hero-bg); color: var(--hero-text); transition: background-color .6s var(--ease), color .6s var(--ease); }
.hero-text { --size: min(30vw, 44svh, (100svh - 96px - clamp(32px, 6vw, 96px)) / 1.8); padding: 0 var(--edge) calc(clamp(32px, 6vw, 96px) + 16px); }
/* Кегль считается от имени: строка ровно в ширину «Леван», на телефоне в ширину «Лазаров» */
.role { width: max-content; font: 900 calc(var(--size) * var(--role, .1715)) / .9 var(--display); text-transform: uppercase; margin-bottom: calc(var(--size) * .06); }
h1 { font-size: var(--size); line-height: .78; letter-spacing: -.01em; margin-left: -.02em; color: var(--hero-name); transition: color .6s var(--ease); }
h1 span { display: block; }
/* Дуга: следующий блок выпукло заходит на предыдущий */
.about { --arc: clamp(32px, 6vw, 96px); }
.about::before { content: ''; position: absolute; left: 0; right: 0; bottom: calc(100% - 1px); height: var(--arc); background: inherit; clip-path: ellipse(50% 100% at 50% 100%); }

/* Обо мне */
.about { position: relative; overflow-x: clip; background: var(--paper); padding: clamp(96px, 14vw, 220px) var(--edge); }
.statement { font: 900 clamp(60px, 10.4vw, 200px) / .88 var(--display); text-transform: uppercase; }
.statement span { display: inline-block; white-space: nowrap; }
/* Предмет чуть выше строки и не раздвигает её */
.statement img { display: inline-block; width: 1em; height: 1em; margin: -.2em .04em -.16em -.04em; vertical-align: baseline; }
.statement .pencil { width: .72em; object-fit: cover; rotate: 24deg; margin-right: .1em; }
.statement .code { margin-right: .14em; }
.statement .rocket { rotate: 18deg; }
.note { margin: clamp(24px, 3vw, 48px) 0 0 auto; width: fit-content; max-width: 24ch; font-size: clamp(20px, 2vw, 32px); font-weight: 500; line-height: 1.25; }
/* Карточки лежат веером, при скролле разъезжаются из одной стопки */
dl { display: grid; grid-template-columns: repeat(3, 1fr); margin: clamp(40px, 5vw, 88px) 1.5vw 0; }
dl > div { position: relative; padding: clamp(20px, 2.2vw, 40px); margin-inline: .5vw; border-radius: 28px; rotate: calc(var(--n) * 4deg); translate: 0 calc(var(--n) * var(--n) * 1.4vw); transition: transform .45s var(--ease); }
dl > div:nth-child(2) { z-index: 1; }
dt { font: 900 clamp(56px, 7vw, 128px) / .82 var(--display); text-transform: uppercase; }
dt img { width: 100%; height: auto; margin-bottom: clamp(12px, 1.6vw, 28px); transition: transform .45s var(--ease); }
dd { margin-top: 16px; max-width: 28ch; font-size: clamp(17px, 1.3vw, 21px); line-height: 1.4; }
@media (hover: hover) {
  dl > div:hover { z-index: 2; transform: translateY(-16px) rotate(calc(var(--n) * -4deg)); }
  dl > div:hover img { transform: scale(1.07) rotate(-4deg); }
}
@supports (animation-timeline: view()) {
  .statement span { animation: say linear both; animation-timeline: view(); animation-range: entry 40% cover 38%; }
  .statement img { animation: pop linear both; animation-timeline: view(); animation-range: entry 60% cover 34%; }
  @media (min-width: 761px) {
    dl { view-timeline: --deal block; }
    dl > div { animation: deal linear both; animation-timeline: --deal; animation-range: entry 15% cover 42%; }
  }
}
@keyframes say { from { color: #b82c0d; } }
@keyframes pop { from { scale: 0; rotate: -120deg; } 70% { scale: 1.15; } }
@keyframes deal { from { translate: calc(var(--n) * -100%) 0; rotate: calc(var(--n) * 9deg); } }

/* Листы */
.work { padding: 0 var(--edge); scroll-margin-top: 96px; }
.work > h2, .more > h2 { font-size: clamp(72px, 13vw, 220px); margin-bottom: clamp(32px, 4vw, 64px); }
/* Отступ снизу дополняет top, поэтому стопка уезжает целиком и края карточек остаются видны */
.sheet { position: sticky; top: calc(72px + var(--i) * 12px); padding-top: 40px; margin-bottom: calc(76px - var(--i) * 12px); color: var(--fg); }
/* Пауза: собранная стопка немного стоит на месте */
.work::after { content: ''; display: block; height: 8svh; }
.tab { position: absolute; top: 0; --at: calc(var(--i) / 3 * var(--spread, .8)); left: calc(20px + (100% - 40px) * var(--at)); translate: calc(var(--at) * -100%); white-space: nowrap; height: 41px; padding: 10px 24px 0; font-size: 15px; font-weight: 500; line-height: 20px; border-radius: 14px 14px 0 0; background: var(--bg); }
.sheet-body { height: min(calc(100svh - 176px), 860px); min-height: 440px; display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: clamp(24px, 3vw, 56px); align-items: center; padding: clamp(24px, 3vw, 56px); padding-right: 0; border-radius: 20px; background: var(--bg); overflow: hidden; }
.sheet-text { display: flex; flex-direction: column; align-items: flex-start; }
h3 { font-size: clamp(56px, 7.8vw, 150px); overflow-wrap: anywhere; }
.sheet-text p { margin: 28px 0 32px; max-width: 34ch; font-size: clamp(18px, 1.4vw, 22px); }
.open { display: inline-flex; align-items: center; height: 52px; padding: 0 28px; border-radius: 26px; font-weight: 500; text-decoration: none; background: var(--fg); color: var(--bg); transition: transform .35s var(--ease); }
/* Нажимается вся карточка */
.open::after { content: ''; position: absolute; inset: 40px 0 0; }
.sheet:hover .open { transform: translateX(8px); }
.sheet-body img { height: auto; width: 100%; aspect-ratio: 16 / 10; object-fit: cover; object-position: 0 0; border-radius: 12px 0 0 12px; }

/* Список */
.more > h2 { line-height: .96; }
.more { position: sticky; top: min(0px, calc(100svh - var(--tall))); padding: clamp(48px, 5vw, 88px) var(--edge) clamp(96px, 12vw, 200px); }
.more li { border-top: 1px solid var(--line); }
.more li:last-child { border-bottom: 1px solid var(--line); }
.more li a { display: flex; align-items: baseline; justify-content: space-between; gap: 24px; padding: 24px 0 20px; text-decoration: none; transition: opacity .25s; }
.name { font: 900 clamp(44px, 6vw, 104px) / .9 var(--display); text-transform: uppercase; transition: transform .45s var(--ease); }
.what { color: var(--muted); text-align: right; transition: transform .45s var(--ease); }
.preview { display: none; }
@media (hover: hover) {
  .more ul:hover a:not(:hover) { opacity: .35; }
  .more a:hover .name { transform: translateX(20px); }
  .more a:hover .what { transform: translateX(-20px); }
  .preview { display: block; position: fixed; z-index: 5; top: 0; left: 0; width: min(30vw, 460px); aspect-ratio: 16 / 10; margin: calc(min(30vw, 460px) / -3.2) 0 0 calc(min(30vw, 460px) / -2); overflow: hidden; border-radius: 12px; pointer-events: none; opacity: 0; scale: .7; will-change: translate, scale, opacity; transition: scale .35s var(--ease), opacity .2s; }
  .preview.on { opacity: 1; scale: 1; }
}
.reel { height: 100%; will-change: transform; transition: transform .5s var(--ease); }
.slide { height: 100%; display: grid; place-items: center; background: var(--tomato); font: 900 80px / 1 var(--display); text-transform: uppercase; }
.slide img { width: 100%; height: 100%; object-fit: cover; object-position: 0 0; }

@media (max-width: 760px) {
  .role { --role: .243; }
  .statement { font-size: 15.2vw; }
  .note { margin-left: 0; }
  dl { grid-template-columns: 1fr; margin-inline: 4px; }
  dl > div { margin: 0 0 -8px; rotate: calc((var(--n) * var(--n) - .5) * 4deg); translate: none; }
  dt img { width: 72%; margin-inline: auto; }
  .sheet-body { height: auto; min-height: min(620px, calc(100svh - 176px)); align-content: space-between; grid-template-columns: 1fr; padding: 32px 0 0 20px; }
  .sheet-text { padding-right: 20px; }
  .sheet-text p { margin: 20px 0 24px; }
  h3 { font-size: clamp(44px, 15vw, 96px); }
  .sheet-body img { border-radius: 12px 0 0; }
  .tab { --spread: 1; padding-inline: 16px; }
  .more li a { flex-direction: column; gap: 8px; }
  .what { text-align: left; }
}
/* Телефон боком: карточка выше экрана, в стопке её низ никогда бы не показался */
@media (max-height: 590px) { .sheet { position: relative; top: 0; } }
</style>
