<script setup lang="ts">
const { $t, $lang } = useNuxtApp()
usePageSeo(
  $t('Контакты | Леван Лазаров, дизайнер и фулстак-разработчик'),
  $t('Напишите Левану Лазарову в Телеграм, WhatsApp или на почту либо позвоните: +7 963 179-88-77. Тбилиси, на связи с 9 до 21.'),
  '/contacts',
  'website',
  [{ '@type': 'ContactPage', 'mainEntity': PERSON }],
)

const { copied, copy } = usePhone()
const { reachGoal } = useMetrika()
const flipped = ref(false)
function flip() {
  flipped.value = !flipped.value
  clack()
}

const ways: { name: string, value: string, href: string, action?: string, bg: string, ink?: string }[] = $t<{ name: string, value: string, href: string, action?: string, bg: string, ink?: string }[]>([
  { name: 'Телеграм', value: '@lleeeuuuuanchik', href: TELEGRAM, action: 'Написать', bg: '#2b4bf2', ink: '#fff' },
  { name: 'WhatsApp', value: '+7\u00A0963\u00A0179-88-77', href: `https://wa.me/${PHONE.slice(1)}`, action: 'Написать', bg: '#a6ebc9' },
  { name: 'Телефон', value: '+7\u00A0963\u00A0179-88-77', href: `tel:${PHONE}`, bg: '#ffc933' },
  { name: 'Почта', value: EMAIL, href: `mailto:${EMAIL}`, action: 'Написать', bg: '#ff5a36' },
  { name: 'Инстаграм*', value: '@levan.lazarov', href: INSTAGRAM, action: 'Открыть', bg: '#ffb5d2' },
  { name: 'Гитхаб', value: 'lleeeuuuuanchik', href: GITHUB, action: 'Открыть', bg: '#15161a', ink: '#fff' },
])

// Время в Тбилиси идёт только в браузере: в готовом HTML осталось бы время сборки
const clock = ref('')
const away = computed(() => !!clock.value && (clock.value < '09:00' || clock.value >= '21:00'))
onMounted(() => {
  const format = new Intl.DateTimeFormat('ru-RU', { timeZone: 'Asia/Tbilisi', hour: '2-digit', minute: '2-digit' })
  const tick = () => { clock.value = format.format() }
  tick()
  const timer = setInterval(tick, 1000)
  onBeforeUnmount(() => clearInterval(timer))
})

/** Готовые первые сообщения: по нажатию Телеграм открывается уже с текстом */
const starters = $t([
  { text: 'Привет! Есть идея, нужен сайт', bg: '#2b4bf2', ink: '#fff' },
  { text: 'Привет! Макет готов, надо сделать по нему сайт', bg: '#ffc933' },
  { text: 'Привет! Сайт уже есть, хочу его доработать', bg: '#a6ebc9' },
  { text: 'Привет! Просто хочу спросить', order: false, bg: '#ffb5d2' },
])
</script>

<template>
  <div>
    <div class="follow">
      <section class="hello toys" @pointermove="look">
        <h1>{{ $t('Контакты') }}</h1>
        <div class="table">
          <button class="card" type="button" :class="{ flipped }" :aria-pressed="flipped" :aria-label="$t('Визитка, перевернуть')" @click="flip">
            <span class="turn">
              <span class="side front">
                <span class="name">{{ $t('Леван Лазаров') }}</span>
                <span class="role">{{ $t('Дизайнер и\u00A0фулстак-разработчик') }}</span>
                <span class="ways"><span>@lleeeuuuuanchik</span><span>+7&nbsp;963&nbsp;179-88-77</span></span>
              </span>
              <span class="side reverse">
                <img src="/img/qr.svg" :alt="$t('QR-код с моим Телеграмом')" width="250" height="250">
                <span class="scan">{{ $t('Наведите камеру, откроется Телеграм') }}</span>
              </span>
            </span>
          </button>
          <img class="toy chat" data-toy="chat" src="/img/services/small/chat.webp" alt="" width="320" height="320">
          <img class="toy key" data-toy="keycap" src="/img/keycap.webp" alt="" width="480" height="480">
        </div>
        <p>{{ $t('Это визитка. Нажмите, на\u00A0обороте') }} <span class="code">{{ $t('QR-код') }}</span></p>
        <a class="button" :href="$t('/levan-lazarov.vcf')" download>{{ $t('Сохранить контакт') }}</a>
        <LazyToyScene hydrate-on-idle />
      </section>
    </div>

    <main class="arc">
      <section>
        <ul class="tiles">
          <li v-for="w in ways" :key="w.name">
            <a
              :href="w.href" :target="w.href.startsWith('http') ? '_blank' : undefined" rel="noopener" :style="{ '--bg': w.bg, '--fg': w.ink ?? 'var(--ink)', '--n': w.value.length }"
              @click="w.href.startsWith('tel:') && copy($event)"
            >
              <span class="channel" :style="{ '--n': w.name.length }">{{ w.name }}</span>
              <i v-if="w.href.startsWith('tel:')" role="status"><span class="mouse">{{ $t(copied ? 'Скопировано' : 'Скопировать') }}</span><span class="touch">{{ $t('Позвонить') }}</span></i>
              <i v-else>{{ w.action }}</i>
              <b>{{ w.value }}</b>
            </a>
          </li>
        </ul>
        <p class="cv"><a :href="$t(RESUME)" download>{{ $t('Скачать резюме') }}</a></p>
        <!-- Сноску требует российский закон -->
        <p v-if="$lang === 'ru'" class="meta">* Принадлежит компании Meta, она признана экстремистской и&nbsp;запрещена в&nbsp;России</p>
      </section>

      <section class="place" :class="{ away }">
        <h2>{{ $t('Тбилиси') }}</h2>
        <p class="clock" aria-hidden="true">{{ clock || '00:00' }}</p>
        <p>{{ $t('На\u00A0связи с\u00A09:00 до\u00A021:00 по\u00A0Тбилиси, это плюс час к\u00A0Москве') }}</p>
        <p class="now" :class="{ ready: clock }">{{ $t(away ? 'Сейчас отдыхаю, но написать можно' : 'Сейчас на связи') }}</p>
      </section>

      <section class="start">
        <h2>{{ $t('С\u00A0чего начать') }}</h2>
        <p>{{ $t('Выберите сообщение, оно откроется в\u00A0Телеграме. Останется отправить') }}</p>
        <ul>
          <li v-for="s in starters" :key="s.text">
            <a :href="`${TELEGRAM}?text=${encodeURIComponent(s.text)}`" target="_blank" rel="noopener" :style="{ '--bg': s.bg, '--fg': s.ink ?? 'var(--ink)' }" @click="s.order !== false && reachGoal('discuss_click', { service_type: 'none', button_location: 'contacts_starter' })">{{ s.text }}</a>
          </li>
        </ul>
      </section>
    </main>
  </div>
</template>

<style scoped>
/* Слово во всю ширину, поверх него лежит визитка */
.hello { --size: min((100vw - 2 * var(--edge)) / 3.74, var(--screen) * .44); display: grid; grid-template: auto minmax(0, 1fr) / 1fr auto 1fr; column-gap: 24px; padding: 92px var(--edge) calc(clamp(32px, 6vw, 96px) + 20px); overflow: hidden; background: #ff5a36; }
h1 { grid-column: 1 / -1; justify-self: center; font-size: var(--size); line-height: .78; white-space: nowrap; animation: rise .8s var(--ease) both; }
.table { --w: min(47vw, var(--screen) * .8); position: relative; grid-column: 2; align-self: end; width: var(--w); perspective: 1500px; }
.card { position: relative; display: block; width: 100%; aspect-ratio: 1.68; padding: 0; border: 0; background: none; color: var(--ink); font: inherit; text-align: left; cursor: pointer; transform-style: preserve-3d; transform: rotate(-4deg) rotateX(calc(var(--y, 0) * -18deg)) rotateY(calc(var(--x, 0) * 26deg)); transition: transform .4s var(--ease); animation: deal .9s .15s cubic-bezier(.3, 1.2, .4, 1) backwards; }
/* Переворот отдельным слоем: наклон за мышью меняет transform визитки и сбивал бы его на полпути */
.turn { position: absolute; inset: 0; transform-style: preserve-3d; transition: transform .8s cubic-bezier(.3, 1.2, .4, 1); }
.flipped .turn { transform: rotateY(180deg); }
.side { position: absolute; inset: 0; display: flex; border-radius: calc(var(--w) * .04); background: #fff; box-shadow: 0 1.6vw 4vw rgb(21 22 26 / .28); backface-visibility: hidden; -webkit-backface-visibility: hidden; }
.front { flex-direction: column; padding: calc(var(--w) * .055); }
.name { font: 900 calc(var(--w) * .185) / .8 var(--display); text-transform: uppercase; }
.role { margin-top: calc(var(--w) * .03); font-size: calc(var(--w) * .035); font-weight: 500; }
.ways { display: grid; gap: .25em; margin-top: auto; font-size: calc(var(--w) * .035); font-weight: 500; }
.reverse { align-items: center; gap: calc(var(--w) * .06); padding: calc(var(--w) * .06); background: #ffc933; transform: rotateY(180deg); }
.reverse img { flex: none; width: auto; height: 100%; }
.scan { font: 900 calc(var(--w) * .088) / .88 var(--display); text-transform: uppercase; }
/* Вырастают, когда модели готовы и карточка почти легла */
.toy { position: absolute; width: 23%; height: auto; animation: grow .7s .3s cubic-bezier(.3, 1.7, .5, 1) backwards; }
.chat { left: -15%; top: -14%; rotate: -10deg; }
.key { right: -7%; bottom: -7%; width: 21%; rotate: 12deg; animation-delay: .45s; }
.hello > p { position: relative; grid-area: 2 / 1; align-self: end; max-width: 14ch; font-size: clamp(17px, 1.6vw, 26px); font-weight: 500; line-height: 1.3; }
.code { white-space: nowrap; }
.hello .button { grid-area: 2 / 3; place-self: end; }
/* Без прозрачности: иначе браузер считает заголовок показанным только после анимации */
@keyframes rise { from { transform: translateY(24%); } }
@keyframes grow { from { scale: 0; } }
@keyframes deal { from { transform: translateY(80svh) rotate(24deg) rotateY(-120deg); } }

main { display: grid; gap: clamp(88px, 11vw, 190px); padding: clamp(24px, 4vw, 72px) var(--edge) calc(clamp(32px, 6vw, 96px) + clamp(72px, 9vw, 160px)); }
/* Плитки: Телеграм главный. Название растянуто по высоте, при наведении вытягивается ещё */
.tiles { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); grid-auto-rows: clamp(190px, 19.5vw, 400px); gap: clamp(10px, 1.1vw, 22px); }
.tiles li { --tall: 1; --taller: 1.4; grid-column: span 5; container-type: inline-size; }
.tiles li:first-child { --tall: 2.2; --taller: 2.75; grid-column: span 7; grid-row: span 2; }
.tiles li:nth-child(5) { grid-column: span 4; }
.tiles li:nth-child(6) { grid-column: span 3; }
.tiles a { display: flex; flex-direction: column; align-items: flex-start; height: 100%; padding: clamp(16px, 1.7vw, 34px); border-radius: clamp(24px, 2.6vw, 48px); background: var(--bg); color: var(--fg); text-decoration: none; }
.channel { font: 900 min(84cqi / (var(--n) * .45), var(--cap, 9vw)) / .72 var(--display); text-transform: uppercase; white-space: nowrap; transform: scaleY(var(--tall)); transform-origin: 0 0; transition: transform .5s cubic-bezier(.3, 1.5, .5, 1); }
.tiles li:first-child .channel { --cap: 20vw; }
.tiles i { margin-top: auto; font-size: clamp(16px, 1.3vw, 24px); font-style: normal; font-weight: 500; line-height: 1.3; text-decoration: underline; text-underline-offset: .25em; }
.tiles b { margin-top: .15em; font: 900 min(84cqi / (var(--n) * .42), clamp(20px, 3.3vw, 64px)) / 1 var(--display); white-space: nowrap; }
.tiles .touch { display: none; }
@media (hover: hover) { .tiles a:hover .channel { transform: scaleY(var(--taller)); } }
.tiles a:focus-visible .channel { transform: scaleY(var(--taller)); }
@media (hover: none) { .tiles .mouse { display: none; } .tiles .touch { display: inline; } }

.cv { margin: 24px 0; font-size: clamp(18px, 1.6vw, 26px); font-weight: 500; }
.cv a { text-underline-offset: .25em; }
.meta { margin-top: 14px; color: var(--muted); font-size: 15px; }

/* Днём панель жёлтая, а когда Леван отдыхает, ночная */
.place { display: grid; grid-template-columns: 1fr auto; align-items: end; gap: clamp(20px, 3vw, 52px) 32px; padding: clamp(22px, 3.4vw, 60px); border-radius: clamp(28px, 3.4vw, 60px); background: #ffc933; font-size: clamp(18px, 1.6vw, 26px); font-weight: 500; line-height: 1.35; transition: background-color .4s, color .4s; }
.place.away { background: #2a2c36; color: #fff; }
.place h2, .clock { font: 900 clamp(64px, 14vw, 270px) / .8 var(--display); }
.clock { font-variant-numeric: tabular-nums; }
.clock:not(:has(~ .ready)) { visibility: hidden; }
.place p:nth-of-type(2) { max-width: 28ch; }
.now { display: flex; align-items: center; gap: .6em; justify-self: end; visibility: hidden; }
.now.ready { visibility: visible; }
.now::before { content: ''; flex: none; width: .7em; height: .7em; border-radius: 50%; background: #17664a; }
.away .now::before { background: #ff5a36; }

.start { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 20px clamp(24px, 5vw, 96px); }
h2 { font-size: clamp(min(64px, 17vw), 11vw, 200px); }
.start > p { grid-row: 2; align-self: start; max-width: 26ch; font-size: clamp(18px, 1.6vw, 26px); font-weight: 500; line-height: 1.35; }
.start ul { grid-column: 2; grid-row: 1 / 3; display: grid; justify-items: end; gap: clamp(10px, 1vw, 18px); }
/* Сообщения с хвостиком, как в переписке */
.start li a { display: block; padding: .6em .95em .7em; border-radius: 1em 1em .2em; background: var(--bg); color: var(--fg); font-size: clamp(20px, 2.3vw, 40px); font-weight: 500; line-height: 1.2; text-decoration: none; transform-origin: 100% 100%; transition: scale .4s cubic-bezier(.3, 1.8, .5, 1), rotate .4s cubic-bezier(.3, 1.8, .5, 1); }
@media (hover: hover) { .start li a:hover { scale: 1.05; rotate: -1.5deg; } }
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .start li { transform-origin: 100% 100%; animation: say linear both; animation-timeline: view(); animation-range: entry 0% cover 20%; }
  }
}
@keyframes say { from { transform: scale(.4); opacity: 0; } }

@media (max-width: 860px) {
  .place { grid-template-columns: minmax(0, 1fr); }
  .place h2, .clock { font-size: 24vw; }
  .now { justify-self: start; }
  .start { grid-template-columns: minmax(0, 1fr); }
  .start > p, .start ul { grid-row: auto; grid-column: 1; }
  .start ul { margin-top: 16px; }
}
@media (max-width: 860px) {
  .tiles { grid-auto-rows: clamp(150px, 40vw, 300px); }
  .tiles li:nth-child(n) { --cap: 18vw; --tall: 1.4; --taller: 1.4; grid-column: span 6; grid-row: auto; }
  .tiles li:nth-child(3n + 1) { --tall: 1; --taller: 1; grid-column: span 12; }
  .channel { font-size: min(76cqi / (var(--n) * .45), var(--cap)); }
  .tiles b { font-size: min(84cqi / (var(--n) * .4), 8vw); }
}
@media (max-aspect-ratio: 1) {
  .hello { grid-template: auto minmax(0, 1fr) auto auto / minmax(0, 1fr); row-gap: 16px; }
  .table { --w: min(88vw, var(--screen) * .6); grid-area: 2 / 1; place-self: center; }
  .chat { left: -2%; top: -26%; }
  .key { right: -2%; bottom: -22%; }
  .hello > p { grid-area: 3 / 1; max-width: 26ch; }
  .hello .button { grid-area: 4 / 1; justify-self: start; }
}
</style>
