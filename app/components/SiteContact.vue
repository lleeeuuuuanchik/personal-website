<script setup lang="ts">
// Высоту футера знает главная: ровно столько последний блок стоит на месте, пока его накрывают
const foot = useState('foot', () => 0)
const contact = useTemplateRef('contact')
onMounted(() => {
  const size = new ResizeObserver(() => { foot.value = contact.value?.offsetHeight ?? 0 })
  size.observe(contact.value!)
  onBeforeUnmount(() => size.disconnect())
})

const { copied, copy } = usePhone()
const { reachGoal } = useMetrika()
const { $lang, $t } = useNuxtApp()
const words = $t('Напишите мне').split(' ')
/** Ширина надписи в кеглях: на широком экране одной строкой, на телефоне самое длинное слово */
const [wide, tall] = { ru: [5.5, 3.74], en: [4.35, 3.1], de: [4.6, 2.2], ka: [6.15, 3.95] }[$lang] as [number, number]
</script>

<template>
  <footer id="contact" ref="contact" class="contact" :style="{ '--wide': wide, '--long': tall }">
    <!-- Готовим за полтора экрана до футера, чтобы падение началось сразу -->
    <LazyToyPile :hydrate-on-visible="{ rootMargin: '150% 0px' }" />
    <h2>
      <a :href="TELEGRAM" target="_blank" rel="noopener" :aria-label="$t('Напишите мне в Телеграм')" @click="reachGoal('discuss_click', { service_type: 'none', button_location: 'footer' })">
        <!-- На буквах лежат предметы: data-solid для ToyPile -->
        <span v-for="word in words" :key="word" class="word" aria-hidden="true"><span v-for="(letter, i) in word" :key="i" class="letter" data-solid><span>{{ letter }}</span></span></span>
      </a>
    </h2>
    <button class="button shake" type="button" data-burst @pointerdown="clack">{{ $t('Встряхнуть') }}</button>
    <address>
      <a :href="TELEGRAM" target="_blank" rel="noopener">@lleeeuuuuanchik</a>
      <a :href="`tel:${PHONE}`" class="phone" @click="copy">+7 963 179-88-77<span class="done" :class="{ on: copied }" role="status">{{ copied ? $t('Скопировано') : '' }}</span></a>
    </address>
    <nav :aria-label="$t('Разделы внизу страницы')">
      <NuxtLink :to="$to('/work')">{{ $t('Проекты') }}</NuxtLink>
      <NuxtLink :to="$to('/services')">{{ $t('Услуги') }}</NuxtLink>
      <NuxtLink :to="$to('/about')">{{ $t('Обо мне') }}</NuxtLink>
      <NuxtLink :to="$to('/contacts')">{{ $t('Контакты') }}</NuxtLink>
      <NuxtLink :to="$to('/privacy')">{{ $t('Персональные данные') }}</NuxtLink>
    </nav>
  </footer>
</template>

<style scoped>
/* Главная наезжает на футер, остальные страницы стоят над ним */
.home + .contact { margin-top: calc(var(--foot) * -1); }
/* Отступ сверху занимает куча предметов, лежащая на буквах */
.contact { --arc: clamp(32px, 6vw, 96px); --pit: clamp(150px, 24svh, 250px); position: relative; display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: clamp(20px, 2.6vw, 44px) clamp(24px, 4vw, 72px); padding: var(--pit) var(--edge) clamp(20px, 2vw, 32px); background: var(--ink); color: var(--paper); }
.contact::before { content: ''; position: absolute; left: 0; right: 0; bottom: calc(100% - 1px); height: var(--arc); background: inherit; clip-path: ellipse(50% 100% at 50% 100%); }
h2, address, nav { position: relative; }
h2 { grid-column: 1 / -1; font-size: calc((100vw - 2 * var(--edge)) / var(--wide)); line-height: .82; white-space: nowrap; pointer-events: none; }
h2 a { display: flex; justify-content: space-between; text-decoration: none; }
.word { display: flex; }
/* Коробка буквы ровно по высоте заглавной, на ней и лежат предметы */
.letter { display: block; pointer-events: auto; text-box: trim-both cap alphabetic; }
.letter > span { display: block; transition: color .25s; }
h2 a:hover .letter > span { color: var(--tomato); }
@media (hover: hover) { .letter:hover > span { animation: hop .5s var(--ease); } }
@keyframes hop { 35% { transform: translateY(-.09em) scaleY(1.05); } 70% { transform: translateY(.015em) scaleY(.98); } }

.shake { --face: var(--paper); justify-self: start; border: 0; background: none; color: var(--ink); font: inherit; font-weight: 500; cursor: pointer; }
.shake:hover { --face: var(--tomato); }
address { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px clamp(20px, 3vw, 52px); font-style: normal; font-size: clamp(21px, 2vw, 32px); font-weight: 500; letter-spacing: -.02em; }
address a, nav a { text-underline-offset: .25em; text-decoration-color: rgb(230 232 236 / .3); transition: text-decoration-color .25s; }
address a { text-decoration-thickness: 2px; }
address a:hover, nav a:hover { text-decoration-color: var(--tomato); }
.phone { position: relative; white-space: nowrap; }
.done { position: absolute; left: 50%; bottom: calc(100% + 8px); padding: 6px 12px; border-radius: 99px; background: var(--paper); color: var(--ink); font-size: 15px; line-height: 20px; letter-spacing: 0; opacity: 0; translate: -50% 8px; transition: opacity .2s, translate .2s var(--ease); pointer-events: none; }
.done.on { opacity: 1; translate: -50% 0; }
nav { display: flex; flex-wrap: wrap; gap: 6px 20px; font-size: 16px; }

@media (max-width: 1180px) {
  .contact { grid-template-columns: auto 1fr; }
  address { justify-content: flex-end; }
  nav { grid-column: 1 / -1; justify-content: space-between; }
}
/* На телефоне надпись в две строки, кнопка встаёт справа от «мне» */
@media (max-width: 760px) {
  h2 { font-size: calc((100vw - 2 * var(--edge)) / var(--long)); }
  h2 a { display: grid; gap: .1em; }
  .word:first-child { justify-content: space-between; }
  h2, .shake { grid-row: 1; }
  .shake { grid-column: 1 / -1; place-self: end; margin-bottom: calc((9.2vw - 52px) / 2 + 2vw); }
  address { grid-column: 1 / -1; justify-content: space-between; }
}
</style>
