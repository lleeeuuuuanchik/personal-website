<script setup lang="ts">
const steps = [
  { name: 'Разговор', about: 'Вы рассказываете о задаче, я задаю вопросы и говорю, что нужно, а без чего можно обойтись' },
  { name: 'Макет', about: 'Рисую, как всё будет выглядеть на компьютере и телефоне. Правим здесь, пока это быстро' },
  { name: 'Код', about: 'Собираю сайт и показываю по ходу дела, а не только в конце' },
  { name: 'Запуск', about: 'Выкладываю на сервер, проверяю скорость и то, как сайт видят поисковики' },
]
// Четыре блока проходят все шаги: реплика, прямоугольник макета, строка кода, часть готового сайта
const blocks = [
  { say: 'Хочу продавать сумки в интернете', draft: 'Шапка', code: '<header>' },
  { say: 'А где продаёте сейчас?', draft: 'Заголовок', code: '<h1>Сумки с характером</h1>' },
  { say: 'В соцсетях, но заявки теряются', draft: 'Картинка', code: '<img src="bag.webp">' },
  { say: 'Тогда начнём с каталога и корзины', draft: 'Кнопка', code: '<button>Выбрать</button>' },
]

const step = ref(0)
const list = useTemplateRef('list')
onMounted(() => {
  // Шаг включается, когда пересекает линию чуть ниже середины экрана
  const seen = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) step.value = [...list.value!.children].indexOf(e.target)
  }, { rootMargin: '-60% 0px -40% 0px' })
  for (const li of list.value!.children) seen.observe(li)
  onBeforeUnmount(() => seen.disconnect())
})
</script>

<template>
  <section>
    <h2>Как я&nbsp;работаю</h2>
    <div class="how">
      <div class="side" aria-hidden="true">
        <div class="stage" :class="`s${step}`">
          <div class="window">
            <div class="bar"><i /><i /><i /></div>
            <div class="body">
              <div v-for="(b, i) in blocks" :key="b.draft" class="block" :class="`b${i}`">
                <span class="say">{{ b.say }}</span>
                <span class="draft">{{ b.draft }}</span>
                <span class="code">{{ b.code }}</span>
                <span class="site">
                  <template v-if="i === 0"><b>Сумочная</b> <span>Каталог</span> <span>Корзина</span></template>
                  <template v-else-if="i === 1">Сумки с&nbsp;характером</template>
                  <img v-else-if="i === 2" data-toy="bag" data-fade src="/img/services/shop.webp" alt="" width="480" height="480" loading="lazy">
                  <template v-else>Выбрать</template>
                </span>
              </div>
            </div>
          </div>
          <LazyToyScene hydrate-on-visible />
          <img class="prop pencil" data-toy="pencil" src="/img/about/pencil.webp" alt="" width="480" height="480" loading="lazy">
          <img class="prop tags" data-toy="code" src="/img/about/code.webp" alt="" width="480" height="480" loading="lazy">
          <img class="prop rocket" data-toy="rocket" src="/img/about/rocket.webp" alt="" width="480" height="480" loading="lazy">
        </div>
      </div>
      <ol ref="list">
        <li v-for="s in steps" :key="s.name">
          <h3>{{ s.name }}</h3>
          <p>{{ s.about }}</p>
        </li>
      </ol>
    </div>
  </section>
</template>

<style scoped>
h2 { font-size: clamp(64px, 11vw, 200px); }
.how { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: clamp(32px, 5vw, 96px); margin-top: clamp(24px, 3vw, 56px); }
ol { padding: 0; list-style: none; }
li { display: flex; flex-direction: column; justify-content: center; min-height: 82svh; }
li:first-child, li:last-child { min-height: calc(100svh - 112px); }
h3 { font-size: clamp(64px, 9vw, 176px); }
li p { max-width: 26em; margin-top: clamp(16px, 1.6vw, 28px); font-size: clamp(18px, 1.6vw, 26px); font-weight: 500; line-height: 1.4; }

.side { grid-column: 2; grid-row: 1; }
.stage { --move: .7s cubic-bezier(.3, 1.25, .4, 1); position: sticky; top: 88px; height: calc(100svh - 112px); min-height: 360px; display: grid; place-items: center; overflow: clip; border-radius: clamp(28px, 3vw, 52px); transition: background-color .6s; }
.s0 { background: #ffb5d2; }
.s1 { background: #ffc933; }
.s2 { background: #a6ebc9; }
.s3 { background: #8ccbff; }
.window { width: min(84%, 96svh); height: min(74%, 620px); display: flex; flex-direction: column; border-radius: clamp(16px, 1.6vw, 28px); overflow: hidden; background: #fff; transition: background-color .5s, rotate var(--move); }
.s0 .window { rotate: -2deg; }
.s1 .window { rotate: 1.5deg; }
.s2 .window { rotate: -1deg; background: var(--ink); }
.bar { display: flex; gap: 7px; padding: 14px 16px; }
.bar i { width: 11px; height: 11px; border-radius: 50%; background: #ff4a26; }
.bar i + i { background: #ffc933; }
.bar i + i + i { background: #4fc48d; }
.body { container-type: size; position: relative; flex: 1; }

/* Блок меняет место и размер, а его лица сменяют друг друга */
.block { position: absolute; left: var(--l); top: var(--t); width: var(--wd); height: var(--h); border-radius: 14px; transition: left var(--move), top var(--move), width var(--move), height var(--move), background-color .4s, box-shadow .4s; transition-delay: calc(var(--d) * 50ms); }
.b0 { --d: 0; } .b1 { --d: 1; } .b2 { --d: 2; } .b3 { --d: 3; }
.block > span { position: absolute; inset: 0; display: flex; align-items: center; padding: 0 1em; opacity: 0; font-size: clamp(10px, min(3.7cqw, 6.4cqh), 24px); font-weight: 500; line-height: 1.2; transition: opacity .25s; }
.s0 .say, .s1 .draft, .s2 .code, .s3 .site { opacity: 1; transition-delay: .2s; }

.s0 .block { background: #eceef2; border-bottom-left-radius: 3px; }
.s0 :is(.b1, .b3) { background: #2b4bf2; color: #fff; border-radius: 14px 14px 3px 14px; }
.s0 .b0 { --l: 4%; --t: 4%; --wd: 66%; --h: 18%; }
.s0 .b1 { --l: 44%; --t: 27%; --wd: 52%; --h: 18%; }
.s0 .b2 { --l: 4%; --t: 50%; --wd: 62%; --h: 18%; }
.s0 .b3 { --l: 28%; --t: 73%; --wd: 68%; --h: 18%; }

:is(.s1, .s3) .b0 { --l: 4%; --t: 2%; --wd: 92%; --h: 13%; }
:is(.s1, .s3) .b1 { --l: 4%; --t: 21%; --wd: 46%; --h: 46%; }
:is(.s1, .s3) .b2 { --l: 54%; --t: 21%; --wd: 42%; --h: 71%; }
:is(.s1, .s3) .b3 { --l: 4%; --t: 75%; --wd: 34%; --h: 17%; }
.s1 .block { background: #eef1ff; box-shadow: inset 0 0 0 2px #2b4bf2; border-radius: 4px; }
.draft { justify-content: center; color: #2b4bf2; }

.s2 .b0 { --l: 4%; --t: 6%; --wd: 92%; --h: 16%; }
.s2 .b1 { --l: 10%; --t: 28%; --wd: 88%; --h: 16%; }
.s2 .b2 { --l: 10%; --t: 50%; --wd: 88%; --h: 16%; }
.s2 .b3 { --l: 10%; --t: 72%; --wd: 88%; --h: 16%; }
.block > .code { font-family: ui-monospace, Menlo, Consolas, monospace; white-space: nowrap; color: #a6ebc9; }
.b1 > .code { color: #ffc933; }
.b2 > .code { color: #ffb5d2; }
.b3 > .code { color: #8ccbff; }

.s3 .b2 { background: #ffc933; }
.s3 .b3 { background: var(--ink); color: #fff; border-radius: 99px; }
.b0 > .site { gap: 1.2em; padding: 0; font-size: clamp(11px, 2.8cqw, 18px); }
.b0 b { margin-right: auto; font: 900 1.8em / 1 var(--display); text-transform: uppercase; }
.block.b1 > .site { padding: 0; font: 900 min(8.8cqw, 18cqh) / .86 var(--display); text-transform: uppercase; }
.b2 > .site { justify-content: center; padding: 0; }
.b2 img { width: min(100%, 60cqh); height: auto; }
.b3 > .site { justify-content: center; }

/* Предмет шага выглядывает из-за угла окна */
.prop { position: absolute; width: clamp(84px, 24%, 200px); height: auto; transform: scale(0) rotate(-60deg); transition: transform .5s cubic-bezier(.3, 1.7, .5, 1); }
.pencil { right: 1%; bottom: 3%; rotate: 14deg; }
.tags { right: 2%; bottom: 3%; rotate: 8deg; }
.rocket { right: 0; bottom: 2%; rotate: 16deg; }
.s1 .pencil, .s2 .tags, .s3 .rocket { transform: none; transition-delay: .3s; }

/* На телефоне окно прилипает сверху, шаги проезжают под ним */
@media (max-width: 860px) {
  .how { display: block; margin-top: 0; }
  .side { position: sticky; z-index: 1; top: 0; margin-inline: calc(var(--edge) * -1); padding: 76px var(--edge) 0; background: var(--paper); }
  .stage { position: relative; top: 0; height: 44svh; min-height: 250px; }
  .window { width: 88%; height: 80%; }
  .bar { padding: 9px 12px; }
  .bar i { width: 8px; height: 8px; }
  li:nth-child(n) { justify-content: flex-start; min-height: 44svh; padding-top: 28px; }
}
</style>
