<script setup lang="ts">
import { services as source } from '~/data/services'

const { $t, $lang } = useNuxtApp()
const services = $t(source)

const { service } = defineProps<{ service?: string }>()

/** Значения по-русски, они же уходят в Метрику, на экране и в сообщении перевод */
const SCREENS = ['Один', 'До 5', 'До 15', 'Больше']
/** Слово во фразе и предмет, который выпрыгивает рядом с заказом */
const INSIDE = { 'Оплата': 'card', 'Личный кабинет': 'smiley', 'Админка': 'gear', 'Связь с CRM': 'envelope', 'Второй язык': 'chat', 'Анимации и 3D': 'star' }
const READY = { 'Тексты': 'pencil', 'Фото': 'picture', 'Фирменный стиль': 'palette', 'Макет': 'folder' }
const TOYS = { ...INSIDE, ...READY }

const kind = ref(service ?? services[0]!.name)
const screens = ref(SCREENS[0]!)
const inside = ref<string[]>([])
const ready = ref<string[]>([])

const current = computed(() => services.find(s => s.name === kind.value)!)
/** В немецком существительные и посреди фразы с большой буквы */
const small = (s: string) => $lang === 'de' ? s : s.toLowerCase()
const pick = (all: object, on: string[]) => Object.keys(all).filter(o => on.includes(o)).map(o => $t(o)).join(', ')
const link = computed(() => {
  const text = [
    `${$t('Привет! Хочу обсудить:')} ${small(kind.value)}.`,
    `${$t('Разных экранов')}: ${small($t(screens.value))}.`,
    inside.value.length && `${$t('Нужно:')} ${pick(INSIDE, inside.value)}.`,
    ready.value.length && `${$t('Уже есть:')} ${pick(READY, ready.value)}.`,
  ].filter(Boolean).join('\n')
  return `${TELEGRAM}?text=${encodeURIComponent(text)}`
})

const { reachGoal, estimateStart } = useMetrika()
function change() {
  clack()
  estimateStart()
}
const sent = () => reachGoal('estimate_telegram', {
  service_type: current.value.id,
  estimated_price: current.value.from ?? 'on_request',
  screens_count: screens.value,
  selected_features: Object.keys(INSIDE).filter(o => inside.value.includes(o)).join(', ') || 'none',
})
</script>

<template>
  <section class="order">
    <h2>{{ $t('Прикинем заказ') }}</h2>
    <form class="panel" :style="{ '--panel': current.bg, '--on-panel': current.ink ?? 'var(--ink)' }" @submit.prevent @change="change">
      <fieldset class="kinds">
        <legend class="sr">{{ $t('Что делаем') }}</legend>
        <label v-for="s in services" :key="s.id">
          <input v-model="kind" type="radio" name="kind" :value="s.name">
          <span><img :src="`/img/services/${s.id}.webp`" alt="" width="480" height="480" loading="lazy">{{ s.name }}</span>
        </label>
      </fieldset>

      <div class="words">
        <fieldset>
          <legend>{{ $t('Разных экранов') }}</legend>
          <label v-for="s in SCREENS" :key="s"><input v-model="screens" type="radio" name="screens" :value="s"><span>{{ $t(s) }}</span></label>
        </fieldset>
        <fieldset>
          <legend>{{ $t('Добавить') }}</legend>
          <label v-for="(_, o) in INSIDE" :key="o"><input v-model="inside" type="checkbox" :value="o"><span>{{ $t(o) }}</span></label>
        </fieldset>
        <fieldset>
          <legend>{{ $t('Уже есть, это сэкономит деньги') }}</legend>
          <label v-for="(_, o) in READY" :key="o"><input v-model="ready" type="checkbox" :value="o"><span>{{ $t(o) }}</span></label>
        </fieldset>
      </div>

      <div class="deal">
        <div class="scene" aria-hidden="true">
          <Transition name="swap" mode="out-in"><img :key="current.id" class="main" :src="`/img/services/${current.id}.webp`" alt="" width="480" height="480" loading="lazy"></Transition>
          <img
            v-for="(toy, o, i) in TOYS" :key="o" class="toy" :class="{ on: inside.includes(o) || ready.includes(o) }" :style="{ '--i': i }"
            :src="`/img/services/small/${toy}.webp`" alt="" width="320" height="320" loading="lazy"
          >
        </div>
        <p class="price" aria-live="polite">{{ $price(current.from) }}</p>
        <p v-if="current.from">{{ $t('Точную сумму назову после разговора') }}</p>
        <a class="button" :href="link" target="_blank" rel="noopener" @click="sent">{{ $t('Отправить в\u00A0Телеграм') }}</a>
      </div>
    </form>
  </section>
</template>

<style scoped>
/* Переходят сами переменные, поэтому фон, текст и плашки перекрашиваются вместе. Своих переходов цвета внутри панели быть не должно, иначе они отстают */
@property --panel { syntax: '<color>'; inherits: true; initial-value: #fff; }
@property --on-panel { syntax: '<color>'; inherits: true; initial-value: #15161a; }
.order { margin-top: clamp(96px, 12vw, 208px); }
h2 { margin-bottom: clamp(24px, 3vw, 56px); font-size: clamp(min(56px, 15vw), 13vw, 240px); }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
.panel { display: grid; grid-template-columns: minmax(0, 8fr) minmax(0, 5fr); gap: clamp(28px, 3.4vw, 60px) clamp(24px, 4vw, 72px); padding: clamp(16px, 2vw, 36px); border-radius: clamp(28px, 3.4vw, 60px); background: var(--panel); color: var(--on-panel); transition: --panel .35s, --on-panel .35s; }
fieldset { margin: 0; padding: 0; border: 0; min-width: 0; }
label { position: relative; cursor: pointer; }
input { position: absolute; z-index: 1; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: pointer; }
input:focus-visible + span { outline: 3px solid currentColor; outline-offset: 3px; }

/* Услуги: выбранная закрашена, как и нажатые слова, её предмет подрастает */
.kinds { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 6px; }
.kinds span { display: grid; justify-items: center; gap: 4px; height: 100%; padding: 10px 6px 14px; border-radius: clamp(16px, 1.8vw, 30px); font-size: clamp(14px, 1.15vw, 18px); font-weight: 500; line-height: 1.2; text-align: center; }
.kinds img { width: clamp(56px, 6.4vw, 112px); height: auto; transition: transform .45s cubic-bezier(.3, 1.8, .5, 1); }
.kinds label:hover img { transform: translateY(-4px) rotate(-6deg); }
.kinds input:checked + span { background: var(--on-panel); color: var(--panel); }
.kinds input:checked + span img { transform: scale(1.14) rotate(-6deg); }

/* Крупные слова: нажатое закрашено */
.words { display: grid; align-content: start; gap: clamp(22px, 2vw, 40px); padding: 0 0 clamp(4px, 1vw, 16px) clamp(4px, 1vw, 20px); }
.words fieldset { display: flex; flex-wrap: wrap; gap: clamp(4px, .5vw, 8px); }
legend { margin-bottom: 10px; padding: 0; font-size: clamp(16px, 1.25vw, 20px); font-weight: 500; }
.words span { display: block; padding: .08em .26em .13em; border-radius: .24em; box-shadow: inset 0 0 0 2px color-mix(in srgb, var(--on-panel) 32%, transparent); font: 900 clamp(32px, 3.5vw, 68px) / 1 var(--display); text-transform: uppercase; transition: scale .35s cubic-bezier(.3, 1.8, .5, 1), rotate .35s cubic-bezier(.3, 1.8, .5, 1); }
.words input:checked + span { background: var(--on-panel); color: var(--panel); box-shadow: none; }
.words label:active span { scale: .94; }
@media (hover: hover) { .words label:hover span { rotate: -1.5deg; } }

/* Заказ: предмет услуги, вокруг выпрыгивает всё, что добавили */
.deal { display: flex; flex-direction: column; justify-content: flex-end; padding: 0 clamp(4px, 1vw, 20px) clamp(4px, 1vw, 16px) 0; }
.scene { position: relative; width: min(100%, 26vw); aspect-ratio: 1.2; margin: auto; }
.main { position: absolute; inset: 14% 0 0; width: 72%; height: auto; margin: 0 auto; }
.toy { position: absolute; left: calc(50% - 12%); top: calc(50% - 13%); width: 24%; height: auto; opacity: 0; scale: .2; --a: calc(var(--i) * 36deg - 90deg); transition: transform .55s cubic-bezier(.3, 1.6, .5, 1), scale .45s cubic-bezier(.3, 1.8, .5, 1), opacity .15s; }
.toy.on { opacity: 1; scale: 1; transform: translate(calc(cos(var(--a)) * 165%), calc(sin(var(--a)) * 150%)) rotate(calc((mod(var(--i), 3) - 1) * 14deg)); }
.price { margin-top: 12px; font: 900 clamp(min(60px, 15vw), 6.4vw, 124px) / .86 var(--display); text-transform: uppercase; }
.price:lang(ka) { font-size: clamp(min(48px, 12vw), 5.2vw, 100px); }
.price + p { margin-top: 12px; }
.button { --face: var(--on-panel); justify-content: center; margin-top: 24px; padding-inline: 12px; color: var(--panel); white-space: nowrap; transition: scale var(--spring); }
.button::before { transition: clip-path var(--spring); }
.button:hover { --face: var(--tomato); color: var(--ink); }
.swap-enter-active { transition: transform .45s cubic-bezier(.3, 1.8, .5, 1); }
.swap-leave-active { transition: transform .12s ease-in; }
.swap-enter-from, .swap-leave-to { transform: scale(0) rotate(-30deg); }

@media (max-width: 860px) {
  .panel { grid-template-columns: minmax(0, 1fr); padding: 12px 12px 20px; }
  .kinds { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .words, .deal { padding-inline: 6px; }
  .scene { width: min(100%, 340px); }
}
</style>
