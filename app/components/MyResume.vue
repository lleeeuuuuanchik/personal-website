<script setup lang="ts">
// То же самое написано в resume/resume.html, из него собирается PDF
const { $t } = useNuxtApp()
const jobs = $t([
  { place: 'O2', time: 'Пятый год, работаю сейчас', role: 'Фулстак-разработчик', bg: '#2b4bf2', ink: '#fff' },
  { place: 'O2 Школа', time: '2 года, частная школа программирования', role: 'Преподаватель', bg: '#ffc933' },
  { place: 'Колледж', time: '1,5 года, колледж электроники во\u00A0Владикавказе', role: 'Преподаватель', bg: '#ffb5d2' },
])
const stack = $t([
  { name: 'Фронтенд', main: ['Nuxt', 'Vue', 'TypeScript'], more: 'JavaScript, Pinia, VueUse, Vite, Tiptap, Tailwind CSS, SCSS, HTML, CSS, GSAP, Three.js, Chart.js, i18n, SSR, Vitest, Playwright' },
  { name: 'Бэкенд', main: ['PHP', 'Laravel', 'Node.js'], more: 'Filament, Sanctum, REST API, MySQL, PostgreSQL, Redis, Meilisearch, S3, Docker, Nginx, PHPUnit, Codeception, Git' },
])
const langs = [
  { hello: 'Привет', lang: 'ru', name: $t('Русский, родной'), bg: '#fff' },
  { hello: 'Hello', lang: 'en', name: $t('Английский, B1'), bg: '#a6ebc9' },
  { hello: 'ᲒᲐᲛᲐᲠᲯᲝᲑᲐ', lang: 'ka', name: $t('Грузинский, B1'), bg: '#ff5a36' },
  { hello: 'Hallo', lang: 'de', name: $t('Немецкий, B1'), bg: '#8ccbff' },
]
</script>

<template>
  <section>
    <h2>{{ $t('Опыт') }}</h2>
    <ul class="jobs">
      <li v-for="j in jobs" :key="j.place" :style="{ '--bg': j.bg, '--fg': j.ink }">
        <h3>{{ j.place }}</h3>
        <p><strong>{{ j.role }}</strong>{{ j.time }}</p>
      </li>
    </ul>
    <dl>
      <div v-for="s in stack" :key="s.name">
        <dt>{{ s.name }}</dt>
        <dd><b v-for="i in s.main" :key="i">{{ i }}</b><p>{{ s.more }}</p></dd>
      </div>
    </dl>
    <ul class="langs" :aria-label="$t('Языки')">
      <li v-for="l in langs" :key="l.lang" :style="{ '--bg': l.bg }">
        <b :lang="l.lang">{{ l.hello }}</b>
        <p>{{ l.name }}</p>
      </li>
    </ul>
    <a class="file" :href="$t(RESUME)" download>
      <h3 :style="{ '--letters': $t('Резюме').length }">{{ $t('Резюме') }}</h3>
      <p>{{ $t('Две страницы в\u00A0PDF: опыт, навыки и\u00A0проекты') }}</p>
      <span class="button">{{ $t('Скачать') }}</span>
      <img :src="$t('/img/about/resume.webp')" alt="" width="1000" height="1414" loading="lazy">
    </a>
  </section>
</template>

<style scoped>
/* Только буквы слова «გამარჯობა»: в шрифтах сайта грузинских нет */
@font-face { font-family: Georgian; src: url('~/assets/fonts/georgian.ttf'); font-weight: 900; font-display: swap; unicode-range: U+1C90-1CBF; }
h2 { font-size: clamp(min(64px, 17vw), 11vw, 200px); }
b { font: 900 1em / .8 var(--display); text-transform: uppercase; white-space: nowrap; }

/* Плитки как в контактах: название растянуто по высоте, при наведении вытягивается ещё */
.jobs { display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); grid-auto-rows: clamp(210px, 19.5vw, 400px); gap: clamp(10px, 1.1vw, 22px); margin-top: clamp(32px, 4vw, 72px); }
.jobs li { --tall: 1; --taller: 1.4; display: flex; flex-direction: column; justify-content: space-between; padding: clamp(16px, 1.7vw, 34px); border-radius: clamp(24px, 2.6vw, 48px); background: var(--bg); color: var(--fg, var(--ink)); }
.jobs li:first-child { --taller: 1.08; grid-row: span 2; }
.jobs h3 { font-size: 9vw; line-height: .72; white-space: nowrap; transform: scaleY(var(--tall)); transform-origin: 0 0; transition: transform .5s cubic-bezier(.3, 1.5, .5, 1); }
.jobs li:first-child h3 { margin-left: -.02em; font-size: min(40vw, 820px); }
.jobs p { font-size: clamp(17px, 1.45vw, 26px); line-height: 1.35; }
.jobs strong { display: block; font-size: 1.35em; font-weight: 600; line-height: 1.25; }
@media (hover: hover) { .jobs li:hover h3 { transform: scaleY(var(--taller)); } }

dl { display: grid; gap: clamp(36px, 4vw, 72px); margin-top: clamp(72px, 9vw, 150px); }
dl > div { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 4fr); gap: 12px 24px; }
dt { font-size: clamp(17px, 1.4vw, 24px); font-weight: 500; }
dd { display: flex; flex-wrap: wrap; gap: .1em .3em; margin: 0; }
dd b { margin-right: .26em; font-size: clamp(60px, 9vw, 168px); }
dd p { flex-basis: 100%; max-width: 46em; margin-top: 14px; font-size: clamp(18px, 1.9vw, 32px); font-weight: 500; line-height: 1.4; }

/* Приветствия как сообщения в переписке */
.langs { display: grid; grid-template-columns: repeat(4, auto); justify-content: space-between; gap: 24px 12px; margin-top: clamp(56px, 7vw, 120px); }
.langs b { display: flex; align-items: center; height: 1.55em; padding: 0 .4em; border-radius: .45em .45em .45em .1em; background: var(--bg); font-family: var(--display); font-size: clamp(44px, 6.4vw, 122px); }
.langs [lang='ka'] { font-family: Georgian, sans-serif; font-size: clamp(33px, 4.8vw, 91.5px); height: 2.067em; padding: 0 .53em; border-radius: .6em .6em .6em .13em; text-transform: none; }
.langs p { margin-top: .7em; font-size: clamp(17px, 1.4vw, 24px); font-weight: 500; }

/* Лист выглядывает из плашки, при наведении вытягивается */
.file { position: relative; display: grid; align-content: space-between; justify-items: start; min-height: clamp(360px, 36vw, 700px); margin-top: clamp(72px, 9vw, 150px); padding: clamp(22px, 3.4vw, 60px); border-radius: clamp(28px, 3.4vw, 60px); overflow: hidden; background: #ff5a36; text-decoration: none; }
.file h3 { font-size: clamp(80px, 17vw, 320px); line-height: .76; }
.file p { max-width: 20em; font-size: clamp(18px, 1.7vw, 28px); font-weight: 500; line-height: 1.3; }
.file .button { margin-top: 24px; }
.file img { position: absolute; right: 5%; top: 24%; width: 35%; height: auto; border-radius: 8px; background: #fff; box-shadow: 0 1vw 4vw rgb(21 22 26 / .3); rotate: 7deg; transition: transform .6s cubic-bezier(.3, 1.4, .5, 1); }
@media (hover: hover) { .file:hover img { transform: translateY(-14%) rotate(-3deg); } }

@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .langs b { transform-origin: 0 100%; animation: say linear both; animation-timeline: view(); animation-range: entry 0% cover 25%; }
  }
}
@keyframes say { from { transform: scale(.5); } }

@media (max-width: 760px) {
  .jobs { grid-template: calc(54vw + 130px) / minmax(0, 1fr); grid-auto-rows: 200px; }
  .jobs li h3 { font-size: 19vw; }
  .jobs li:first-child { --taller: 1; grid-row: auto; }
  .jobs li:first-child h3 { font-size: 74vw; }
  dl > div { grid-template-columns: minmax(0, 1fr); }
  .file { min-height: 128vw; }
  .file img { right: 4%; top: 58%; width: 62%; }
  .file h3 { font-size: min(25vw, 200vw / var(--letters)); }
  .file { align-content: start; gap: 18px; }
  .file .button { margin-top: 0; }
  .langs { display: flex; flex-wrap: wrap; justify-content: start; gap: 28px 16px; }
}
</style>
