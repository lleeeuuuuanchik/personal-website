<script setup lang="ts">
const { $lang, $t } = useNuxtApp()
const title = $t('Леван Лазаров — дизайнер и фулстак-разработчик')
const description = $t('Проектирую интерфейсы и сам довожу их до запуска: дизайн, фронтенд на Vue и Nuxt, бэкенд. Больше 15 проектов: клиники, магазины, ИИ-сервисы.')

usePageSeo(title, description, '/', 'profile', [{ '@type': 'ProfilePage', 'mainEntity': PERSON }])

// Предмет стоит перед словом и не отрывается от него при переносе строки
const statement: { word: string, toy?: string }[] = $t<{ word: string, toy?: string }[]>([
  { word: 'Рисую' }, { word: 'интерфейс,', toy: 'pencil' }, { word: 'пишу' }, { word: 'код', toy: 'code' },
  { word: 'и' }, { word: 'сам' }, { word: 'довожу' }, { word: 'проект', toy: 'rocket' }, { word: 'до\u00A0запуска' },
])
const skills = $t([
  { name: 'Дизайн', about: 'Интерфейсы, сайты и\u00A0магазины от\u00A0идеи до\u00A0готовых макетов', image: 'design', bg: '#ffb5d2' },
  { name: 'Фронтенд', about: 'Vue и\u00A0Nuxt, анимации, скорость загрузки и\u00A0SEO', image: 'frontend', bg: '#ffc933' },
  { name: 'Бэкенд', about: 'API, базы данных, админки и\u00A0выкладка на\u00A0сервер', image: 'backend', bg: '#a6ebc9' },
])

/** Ширина «Лазаров» и роли в кеглях: у каждого языка своя */
const [NAME, ROLE] = { ru: [3.1, 12.8], en: [3.03, 12.93], de: [3.03, 13.59], ka: [3.9, 13.96] }[$lang] as [number, number]

// Палитры первого экрана, переключает клавиша «Л»
const palettes = [
  { bg: '#ffb5d2', name: '#f03a17', text: '#15161a' },
  { bg: '#ffc933', name: '#2b4bf2', text: '#15161a' },
  { bg: '#1f4d43', name: '#c9f2d8', text: '#ffffff' },
  { bg: '#ff5a36', name: '#15161a', text: '#15161a' },
]
const vars = (i: number) => {
  const { bg, name, text } = palettes[i % palettes.length]!
  return { '--name': NAME, '--role': ROLE, '--hero-bg': bg, '--hero-name': name, '--hero-text': text }
}
/**
 * Новый цвет расходится кругом от клавиши: поверх экрана ложится его копия в следующей палитре.
 * Плавно перекрашивать нельзя: на полпути буквы сливаются с фоном и имя моргает
 */
const palette = ref(0)
const waves = ref<{ palette: number, x: number, y: number }[]>([])
function repaint(x: number, y: number) {
  const next = (waves.value.at(-1)?.palette ?? palette.value) + 1
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) palette.value = next
  else waves.value.push({ palette: next, x, y })
}
/** Волна закрыла экран: он сам берёт её цвет, а она и всё, что под ней, больше не нужны */
function settle(next: number) {
  palette.value = next
  waves.value = waves.value.filter(w => w.palette > next)
}

// Блок бывает выше экрана, поэтому он прилипает нижним краем: для этого нужна его высота
const more = useTemplateRef('more')
const tall = ref(1e6)
onMounted(() => {
  const size = new ResizeObserver(() => { tall.value = more.value?.offsetHeight ?? 1e6 })
  size.observe(more.value!)
  onBeforeUnmount(() => size.disconnect())
})
</script>

<template>
  <div class="home">
    <HelloIntro />
    <div class="follow">
      <section class="hero" :style="vars(palette)">
        <div class="hero-text">
          <p class="role">{{ $t('Дизайнер и\u00A0фулстак-разработчик') }}</p>
          <h1 class="name"><span>{{ $t('Леван') }}</span> <span>{{ $t('Лазаров') }}</span></h1>
        </div>
        <div v-for="w in waves" :key="w.palette" class="wave" aria-hidden="true" :style="{ ...vars(w.palette), '--at': `${w.x}px ${w.y}px` }" @animationend="settle(w.palette)">
          <div class="hero-text">
            <p class="role">{{ $t('Дизайнер и\u00A0фулстак-разработчик') }}</p>
            <p class="name"><span>{{ $t('Леван') }}</span> <span>{{ $t('Лазаров') }}</span></p>
          </div>
        </div>
        <LazyToyObjects hydrate-on-idle @palette="repaint" />
      </section>
    </div>

    <main>
      <section id="about" class="about">
        <h2 class="sr">{{ $t('Обо мне') }}</h2>
        <p class="statement">
          <template v-for="(s, i) in statement" :key="i">
            <span><img v-if="s.toy" :class="s.toy" :src="`/img/about/${s.toy}.webp`" alt="" width="320" height="320" loading="lazy">{{ s.word }}</span>{{ ' ' }}
          </template>
        </p>
        <p class="note">{{ $t('Между макетом и\u00A0готовым сайтом ничего не\u00A0теряется') }}</p>
        <dl>
          <div v-for="(s, i) in skills" :key="s.name" :style="{ '--n': i - 1, 'background': s.bg }">
            <dt><img :src="`/img/about/${s.image}.webp`" alt="" width="720" height="640" loading="lazy">{{ s.name }}</dt>
            <dd>{{ s.about }}</dd>
          </div>
        </dl>
      </section>

      <section id="work" class="work">
        <h2>{{ $t('Проекты') }}</h2>
        <WorkRide />
      </section>

      <section ref="more" class="more arc" :style="{ '--tall': `${tall}px` }">
        <WorkRing />
      </section>
    </main>

  </div>
</template>

<style scoped>
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }

main { position: relative; background: var(--paper); }
/* Запас высотой с футер: последний блок стоит на месте, пока его накрывает футер */
main::after { content: ''; display: block; height: var(--foot); }
.hero, .wave { display: flex; flex-direction: column; justify-content: flex-end; overflow: hidden; user-select: none; background: var(--hero-bg); color: var(--hero-text); }
.wave { position: absolute; inset: 0; animation: wave .8s cubic-bezier(.4, 0, .2, 1) both; }
/* Буквы копии сразу на своих местах, даже после перехода с другой страницы */
.wave .hero-text > * { animation: none !important; }
@keyframes wave { from { clip-path: circle(0 at var(--at)); } to { clip-path: circle(150% at var(--at)); } }
.hero-text { --size: min(93vw / var(--name), 44svh, (100svh - 96px - clamp(32px, 6vw, 96px)) / 1.8); padding: 0 var(--edge) calc(clamp(32px, 6vw, 96px) + 16px); }
/* Кегль считается от имени: строка ровно в ширину «Леван», на телефоне в ширину «Лазаров» */
.role { width: max-content; font: 900 calc(var(--size) * var(--name) / var(--role) * var(--part, .708)) / .9 var(--display); text-transform: uppercase; margin-bottom: calc(var(--size) * .06); }
/* Грузинская строка длиннее и заезжала под компьютер */
.role:lang(ka) { --part: .6; }
.name { font: 900 var(--size) / .78 var(--display); text-transform: uppercase; letter-spacing: -.01em; margin-left: -.02em; color: var(--hero-name); }
.name span { display: block; }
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

/* Проекты */
.work { scroll-margin-top: 96px; }
.work > h2 { padding: 0 var(--edge); }
.work > h2 { font-size: clamp(72px, 13vw, 220px); margin-bottom: calc(clamp(32px, 6vw, 96px) + 32px); }

/* Остальные проекты */
.more { position: sticky; top: min(0px, calc(100svh - var(--tall))); }

@media (max-width: 760px) {
  .role, .role:lang(ka) { --part: 1; }
  .statement { font-size: 15.2vw; }
  .note { margin-left: 0; }
  dl { grid-template-columns: 1fr; margin-inline: 4px; }
  dl > div { margin: 0 0 -8px; rotate: calc((var(--n) * var(--n) - .5) * 4deg); translate: none; }
  dt img { width: 72%; margin-inline: auto; }
}
</style>
