<script setup lang="ts">
import { price, services } from '~/data/services'

const { service } = defineProps<{ service?: string }>()

const SCREENS = ['Один', 'До пяти', 'До пятнадцати', 'Больше']
const INSIDE = ['Оплата', 'Личный кабинет', 'Админка', 'Связь с CRM', 'Второй язык', 'Анимации и 3D']
const READY = ['Тексты', 'Фото', 'Фирменный стиль', 'Макет']

const kind = ref(service ?? services[0]!.name)
const screens = ref(SCREENS[0]!)
const inside = ref<string[]>([])
const ready = ref<string[]>([])

const from = computed(() => services.find(s => s.name === kind.value)!.from)
// Плюс добавляет работы, минус экономит время
const lines = computed(() => [
  { key: 'kind', text: kind.value, sign: '' },
  { key: 'screens', text: `Разных экранов: ${screens.value.toLowerCase()}`, sign: '' },
  ...INSIDE.filter(o => inside.value.includes(o)).map(o => ({ key: o, text: o, sign: '+' })),
  ...READY.filter(o => ready.value.includes(o)).map(o => ({ key: o, text: `${o}: уже есть`, sign: '−' })),
])
const link = computed(() => {
  const text = [
    `Привет! Хочу обсудить: ${kind.value.toLowerCase()}.`,
    `Разных экранов: ${screens.value.toLowerCase()}.`,
    inside.value.length && `Нужно: ${INSIDE.filter(o => inside.value.includes(o)).join(', ')}.`,
    ready.value.length && `Уже есть: ${READY.filter(o => ready.value.includes(o)).join(', ')}.`,
  ].filter(Boolean).join('\n')
  return `${TELEGRAM}?text=${encodeURIComponent(text)}`
})
</script>

<template>
  <section class="order">
    <h2>Прикинем заказ</h2>
    <form @submit.prevent @change="clack">
      <fieldset>
        <legend>Что делаем</legend>
        <label v-for="s in services" :key="s.id"><input v-model="kind" type="radio" name="kind" :value="s.name"><span>{{ s.name }}</span></label>
      </fieldset>
      <fieldset>
        <legend>Сколько разных экранов</legend>
        <p>Десять страниц по&nbsp;одному шаблону считаются за&nbsp;один</p>
        <label v-for="s in SCREENS" :key="s"><input v-model="screens" type="radio" name="screens" :value="s"><span>{{ s }}</span></label>
      </fieldset>
      <fieldset class="plus">
        <legend>Что внутри</legend>
        <p>Каждый пункт добавляет работы</p>
        <label v-for="o in INSIDE" :key="o"><input v-model="inside" type="checkbox" :value="o"><span>{{ o }}</span></label>
      </fieldset>
      <fieldset class="minus">
        <legend>Что уже есть</legend>
        <p>А&nbsp;это, наоборот, экономит время и&nbsp;деньги</p>
        <label v-for="o in READY" :key="o"><input v-model="ready" type="checkbox" :value="o"><span>{{ o }}</span></label>
      </fieldset>
    </form>
    <div class="printer">
      <div class="paper">
        <p class="shop">Леван Лазаров</p>
        <TransitionGroup tag="ul" name="line" aria-live="polite">
          <li v-for="l in lines" :key="l.key"><span>{{ l.text }}</span><b :class="{ save: l.sign === '−' }">{{ l.sign }}</b></li>
        </TransitionGroup>
        <p class="total"><span>Итого</span> <span>{{ price(from) }}</span></p>
        <p v-if="from" class="note">Точную сумму назову после разговора</p>
        <a class="button" :href="link" target="_blank" rel="noopener">Отправить в&nbsp;Телеграм</a>
      </div>
    </div>
  </section>
</template>

<style scoped>
.order { display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: clamp(32px, 4vw, 64px) clamp(32px, 6vw, 112px); align-items: start; margin-top: clamp(96px, 12vw, 208px); }
h2 { grid-column: 1 / -1; font-size: clamp(56px, 13vw, 240px); }
form { display: grid; gap: clamp(36px, 3.4vw, 60px); }
fieldset { display: flex; flex-wrap: wrap; gap: 14px 8px; margin: 0; padding: 0; border: 0; min-width: 0; }
legend { margin-bottom: 14px; padding: 0; font: 900 clamp(36px, 3.6vw, 64px) / .9 var(--display); text-transform: uppercase; }
fieldset p { width: 100%; margin: -6px 0 8px; color: var(--muted); }
label { position: relative; cursor: pointer; }
input { position: absolute; z-index: 1; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: pointer; }
/* Варианты похожи на клавиши: нажатая утоплена */
label span { display: block; padding: 12px 20px; border-radius: 14px; background: #fff; box-shadow: 0 5px 0 rgb(21 22 26 / .16); font-size: clamp(16px, 1.3vw, 20px); font-weight: 500; line-height: 1.3; transition: transform .15s var(--ease), box-shadow .15s var(--ease), background-color .2s, color .2s; }
label:hover span { transform: translateY(2px); box-shadow: 0 3px 0 rgb(21 22 26 / .16); }
input:checked + span { transform: translateY(5px); box-shadow: none; background: #2b4bf2; color: #fff; }
.plus input:checked + span { background: var(--tomato); color: var(--ink); }
.minus input:checked + span { background: #a6ebc9; color: var(--ink); }
input:focus-visible + span { outline: 3px solid var(--tomato); outline-offset: 4px; }

/* Чек выезжает из прорези */
.printer { position: sticky; top: 88px; }
.printer::before { content: ''; display: block; height: 28px; border-radius: 14px; background: var(--ink); }
.paper { --tooth: 14px; position: relative; margin: -14px 24px 0; padding: 48px clamp(20px, 2.2vw, 36px) calc(32px + var(--tooth)); background: #fff; mask: conic-gradient(from -45deg at 50% 100%, #000 90deg, #0000 0) 50% 100% / calc(var(--tooth) * 2) 100%; }
.paper::before { content: ''; position: absolute; inset: 0 0 auto; height: 26px; background: linear-gradient(rgb(21 22 26 / .9) 14px, rgb(21 22 26 / .18) 14px, transparent); }
.shop { padding-bottom: 20px; border-bottom: 2px dashed var(--line); font: 900 clamp(40px, 3.6vw, 64px) / .9 var(--display); text-align: center; text-transform: uppercase; }
ul { padding: 12px 0; font-size: clamp(17px, 1.3vw, 20px); }
li { display: flex; justify-content: space-between; gap: 16px; height: 40px; align-items: center; overflow: hidden; }
li b { font: 900 34px / 1 var(--display); color: #b82c0d; }
li .save { color: #17664a; }
.line-enter-active, .line-leave-active { transition: height .35s var(--ease), opacity .25s; }
.line-enter-from, .line-leave-to { height: 0; opacity: 0; }
.total { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 16px; padding-top: 20px; border-top: 2px dashed var(--line); font: 900 clamp(36px, 3vw, 52px) / .9 var(--display); text-transform: uppercase; }
.note { margin-top: 8px; color: var(--muted); }
.button { justify-content: center; width: 100%; margin-top: 24px; padding-inline: 12px; white-space: nowrap; }
@media (max-width: 860px) {
  .order { grid-template-columns: minmax(0, 1fr); }
  .printer { position: static; }
  .paper { margin-inline: 12px; }
}
</style>
