<script setup lang="ts">
const { $lang, $t } = useNuxtApp()
/** Ширина самой длинной строки заголовка в кеглях */
const wide = { ru: 2.95, en: 3.35, de: 4.7, ka: 4.4 }[$lang]
usePageSeo(
  $t('Обо мне | Леван Лазаров, дизайнер и фулстак-разработчик'),
  $t('Леван Лазаров: рисую интерфейсы и сам их программирую. Как я работаю, с кем работал и чем могу помочь.'),
  '/about',
  'profile',
  [{ '@type': 'ProfilePage', 'mainEntity': PERSON }],
)

const { reachGoal } = useMetrika()
const skills = $t(['Дизайн', 'Фронтенд', 'Бэкенд', '3D', 'Анимации', 'Скорость'])
</script>

<template>
  <div>
    <div class="follow">
      <section class="me toys" :style="{ '--wide': wide }" @pointermove="look">
        <!-- Лента за головой, декоративная: то же самое сказано в тексте -->
        <div class="back" aria-hidden="true">
          <span class="line">
            <template v-for="i in 4" :key="i"><span v-for="w in skills" :key="w">{{ w }}</span></template>
          </span>
        </div>
        <div class="photo">
          <img src="/img/me.webp" srcset="/img/me-680.webp 680w, /img/me.webp 1254w" sizes="(max-aspect-ratio: 5/4) 118vw, 48vw" :alt="$t('Леван Лазаров')" width="1254" height="1254" fetchpriority="high">
        </div>
        <LazyToyScene hydrate-on-idle />
        <img class="toy pencil" data-toy="pencil" src="/img/about/pencil.webp" alt="" width="480" height="480">
        <img class="toy code" data-toy="code" src="/img/about/code.webp" alt="" width="480" height="480">
        <img class="toy window" data-toy="browser" src="/img/services/company.webp" alt="" width="480" height="480">
        <img class="toy key" data-toy="keycap" src="/img/keycap.webp" alt="" width="480" height="480">
        <h1><span>{{ $t('Привет,') }}</span> <span>{{ $t('я\u00A0Леван') }}</span></h1>
        <p>{{ $t('Дизайнер и\u00A0фулстак-разработчик. Делаю сайты, которые хочется потрогать') }}</p>
        <div class="act">
          <a class="button" :href="TELEGRAM" target="_blank" rel="noopener" @click="reachGoal('discuss_click', { service_type: 'none', button_location: 'about_hero' })">{{ $t('Написать мне') }}</a>
          <a :href="$t(RESUME)" download>{{ $t('Скачать резюме') }}</a>
        </div>
      </section>
    </div>
    <main class="arc">
      <HowIWork />
      <section>
        <h2>{{ $t('С\u00A0кем работал') }}</h2>
        <ClientFolders />
        <NuxtLink class="button" :to="$to('/work')">{{ $t('Смотреть проекты') }}</NuxtLink>
      </section>
      <TeachCard />
      <MyResume />
    </main>
  </div>
</template>

<style scoped>
/* --w ширина фото, его нижний край прячет дуга следующего блока. Слова встают по бокам от головы, --size подобран под остаток ширины */
.me { --w: min(58vw, var(--screen) * .82); --size: min((50vw - var(--w) * .4 - var(--edge)) / var(--wide), var(--screen) * .3); --row: calc(var(--screen) * .47); overflow: hidden; background: #c8b6ff; }
.me h1 { font-size: var(--size); line-height: .8; white-space: nowrap; }
.me h1 span { position: absolute; top: var(--row); left: var(--edge); animation: slide .8s .3s var(--ease) both; }
.me h1 span + span { --from: 60vw; left: auto; right: var(--edge); }
.back { --tall: calc(var(--screen) * .115); position: absolute; left: -5vw; top: calc(var(--screen) * .25); width: 110vw; height: var(--tall); display: flex; align-items: center; overflow: hidden; background: #ffc933; font: 900 calc(var(--tall) * .84) / .8 var(--display); text-transform: uppercase; white-space: nowrap; rotate: 4deg; animation: tape .7s .1s var(--ease) both; }
.line { flex: none; animation: ride 60s linear infinite; }
.line span { padding-right: .7em; }
.photo, .toy { position: absolute; pointer-events: none; translate: calc(var(--x, 0) * var(--deep) * 1px) calc(var(--y, 0) * var(--deep) * .4px); transition: translate .6s var(--ease); }
.photo { --deep: -28; left: calc(50% - var(--w) / 2); bottom: clamp(20px, 4vw, 68px); width: var(--w); }
.photo img { display: block; width: 100%; height: auto; animation: peek .9s .3s var(--ease) both; }
.toy { --deep: 50; width: calc(var(--w) * .2); height: auto; animation: pop .7s .1s cubic-bezier(.3, 1.8, .5, 1) both; }
.pencil { left: 21%; top: 10%; rotate: -16deg; }
.window { --deep: 30; left: 5%; top: 31%; width: calc(var(--w) * .16); rotate: -8deg; }
.code { --deep: 70; left: 71%; top: 11%; rotate: 10deg; }
.key { --deep: 36; left: 86%; top: 10%; rotate: 12deg; }
.me p, .act { position: absolute; top: calc(var(--row) + var(--size) * .8 + clamp(16px, 3svh, 36px)); }
.me p { left: var(--edge); width: calc(50% - var(--w) * .5 - var(--edge)); max-width: 15em; font-size: clamp(18px, 1.7vw, 28px); font-weight: 500; line-height: 1.3; }
.act { right: var(--edge); display: grid; justify-items: center; gap: 14px; font-weight: 500; }
.act a + a { text-underline-offset: .25em; }
@keyframes ride { from { transform: translateX(-50%); } }
@keyframes slide { from { transform: translateX(var(--from, -60vw)); } }
@keyframes tape { from { transform: translateX(100%); } }
@keyframes peek { from { transform: translateY(100%); } }
@keyframes pop { from { transform: scale(0) rotate(-90deg); } }
@media (max-height: 600px) and (min-aspect-ratio: 5/4) { .window { display: none; } }
/* На телефоне сверху имя, под ним подпись, ниже фото */
@media (max-aspect-ratio: 5/4) {
  .me { --w: min(118vw, var(--screen) * .47); --size: min(91vw / var(--wide), var(--screen) * .155); padding: 84px var(--edge) 0; }
  .me h1 { line-height: .9; }
  .me h1 span { position: static; display: block; }
  .me p { position: static; width: auto; max-width: 22em; margin-top: 12px; }
  .act { position: relative; z-index: 1; top: auto; right: auto; justify-items: start; margin-top: 8px; }
  .act .button, .window, .key { display: none; }
  .photo { bottom: 0; }
  .back { --tall: calc(var(--screen) * .07); top: auto; bottom: calc(var(--w) * .66); }
  .pencil { left: 2%; top: auto; bottom: calc(var(--w) * .36); }
  .code { left: auto; right: 1%; top: auto; bottom: calc(var(--w) * .38); }
}
main { display: grid; grid-template-columns: minmax(0, 1fr); gap: clamp(96px, 12vw, 208px); padding: clamp(48px, 7vw, 120px) var(--edge) calc(clamp(32px, 6vw, 96px) + clamp(72px, 9vw, 160px)); }
h2 { font-size: clamp(min(64px, 17vw), 11vw, 200px); }
</style>
