<script setup lang="ts">
const { $t } = useNuxtApp()
const steps = $t([
  { name: 'Разговор', toy: 'chat', bg: '#ffb5d2', about: 'Вы рассказываете о задаче, я задаю вопросы и говорю, что нужно, а без чего можно обойтись' },
  { name: 'Макет', toy: 'picture', bg: '#ffc933', about: 'Рисую, как всё будет выглядеть на компьютере и телефоне. Правим здесь, пока это быстро' },
  { name: 'Код', toy: 'code', bg: '#15161a', ink: '#ffffff', about: 'Собираю сайт и показываю по ходу дела, а не только в конце' },
  { name: 'Запуск', toy: 'rocket', bg: '#8ccbff', about: 'Выкладываю на сервер, проверяю скорость и то, как сайт видят поисковики' },
])
const open = ref(0)
function show(i: number) {
  if (open.value === i) return
  open.value = i
  clack()
}
const hover = (e: PointerEvent, i: number) => e.pointerType === 'mouse' && !e.buttons && show(i)
</script>

<template>
  <section>
    <h2>{{ $t('Как я\u00A0работаю') }}</h2>
    <ol class="toys">
      <li
        v-for="(s, i) in steps" :key="s.name" :class="{ open: open === i }" :style="{ '--bg': s.bg, '--fg': s.ink }"
        @pointerenter="hover($event, i)" @click="show(i)"
      >
        <h3><button type="button" :aria-expanded="open === i" @focus="show(i)">{{ s.name }}</button></h3>
        <p>{{ s.about }}</p>
        <img :data-toy="s.toy" :src="`/img/about/${s.toy}.webp`" alt="" width="480" height="480" loading="lazy">
      </li>
      <LazyToyScene hydrate-on-visible />
    </ol>
  </section>
</template>

<style scoped>
h2 { font-size: clamp(min(64px, 17vw), 11vw, 200px); }
/* Общая ширина не меняется, поэтому под курсором всегда остаётся та же панель */
ol { --move: .7s cubic-bezier(.3, 1.15, .4, 1); --size: min(9.4vw, 21svh, 190px); --pad: clamp(20px, 2.4vw, 44px); position: relative; display: flex; gap: clamp(8px, .8vw, 14px); height: clamp(440px, min(76svh, 66vw), 820px); margin-top: clamp(32px, 4vw, 72px); padding: 0; list-style: none; }
li { position: relative; flex: 1 1 0; min-width: 0; overflow: hidden; border-radius: clamp(24px, 2.6vw, 44px); background: var(--bg); color: var(--fg, var(--ink)); cursor: pointer; transition: flex-grow var(--move); }
li.open { flex-grow: 5; cursor: default; }
/* Название корешка повёрнуто, при открытии ложится горизонтально */
h3 { position: absolute; top: var(--pad); left: calc(50% - var(--size) * .4); font-size: var(--size); line-height: .8; white-space: nowrap; transform-origin: 0 0; transform: translateX(.8em) rotate(90deg); transition: transform var(--move), left var(--move); }
.open h3 { left: var(--pad); transform: none; }
button { padding: 0; border: 0; background: none; color: inherit; font: inherit; text-transform: inherit; cursor: inherit; }
button:focus-visible { outline-color: currentColor; }
p { position: absolute; left: var(--pad); bottom: var(--pad); width: min(27vw, 26em); font-size: clamp(17px, 1.5vw, 25px); font-weight: 500; line-height: 1.4; opacity: 0; transition: opacity .2s; }
.open p { opacity: 1; transition: opacity .4s .3s; }
img { --wide: min(7.4vw, 14svh); position: absolute; right: calc(50% - var(--wide) / 2); bottom: var(--pad); width: var(--wide); height: auto; transition: width var(--move), right var(--move), bottom var(--move); }
.open img { --wide: min(29vw, 50svh); right: 3%; bottom: 5%; }

/* На телефоне корешки лежат стопкой */
@media (max-width: 760px) {
  ol { --size: 58px; flex-direction: column; height: 600px; }
  li.open { flex-grow: 4.6; }
  h3 { top: calc(50% - .4em); left: var(--pad); transform: none; }
  .open h3 { top: 24px; }
  h3 { transition: top var(--move); }
  p { top: 88px; bottom: auto; width: auto; right: var(--pad); }
  img { --wide: 56px; right: var(--pad); bottom: calc(50% - var(--wide) / 2); }
  .open img { --wide: 150px; right: 12px; bottom: 10px; }
}
</style>
