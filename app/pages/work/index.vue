<script setup lang="ts">
import { everything as source, topics } from '~/data/projects'

const { $t } = useNuxtApp()
const everything = $t(source)

usePageSeo(
  $t('Портфолио: сайты клиник, магазинов и ИИ-сервисов | Леван Лазаров'),
  `${everything.length} ${$t('проектов: сайты клиник, интернет-магазины, ИИ-сервисы, школа программирования и ERP. Каждый сайт можно открыть и посмотреть вживую.')}`,
  '/work',
  'website',
  [{ '@type': 'CollectionPage', 'name': $t('Проекты'), 'author': PERSON, 'mainEntity': { '@type': 'ItemList', 'itemListElement': everything.map((p, i) => ({ '@type': 'ListItem', 'position': i + 1, 'name': p.name, 'url': p.url })) } }],
  [[$t('Проекты'), '/work']],
)

const filters = $t([{ name: 'Все', bg: '#ff5a36', shots: everything.map(p => p.shot) }, ...topics])
/** Помнит выбор, когда возвращаются из проекта: иначе страница другой высоты и скролл промахнётся */
const topic = useState('topic', () => $t('Все'))
const shown = computed(() => {
  const { shots } = filters.find(f => f.name === topic.value)!
  return everything.filter(p => shots.includes(p.shot))
})
function pick(name: string) {
  topic.value = name
  clack()
}
</script>

<template>
  <div>
    <div class="follow">
      <WorkLetters />
    </div>
    <main class="arc">
      <h2 class="sr">{{ $t('Все проекты') }}</h2>
      <p class="lead">{{ $t('Здесь не\u00A0все, но\u00A0каждый из\u00A0этих сайтов можно открыть и\u00A0потрогать') }}</p>
      <div class="filters" role="group" :aria-label="$t('Тема проектов')">
        <button v-for="f in filters" :key="f.name" type="button" :aria-pressed="topic === f.name" :style="{ '--bg': f.bg }" @click="pick(f.name)">{{ f.name }} <sup>{{ f.shots.length }}</sup></button>
      </div>
      <WorkTiles :key="topic" class="tiles" :projects="shown" />
    </main>
  </div>
</template>

<style scoped>
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
main { padding: clamp(24px, 4vw, 72px) var(--edge) calc(clamp(32px, 6vw, 96px) + clamp(72px, 9vw, 160px)); }
.lead { max-width: 26ch; margin-bottom: clamp(24px, 2.6vw, 44px); font-size: clamp(20px, 2.2vw, 36px); font-weight: 500; line-height: 1.25; }
.filters { display: flex; flex-wrap: wrap; gap: clamp(6px, .6vw, 10px); margin-bottom: clamp(24px, 3vw, 52px); }
button { padding: .12em .34em .18em; border: 0; border-radius: .3em; background: #fff; color: var(--ink); font: 900 clamp(34px, 4.4vw, 84px) / 1 var(--display); text-transform: uppercase; cursor: pointer; transition: rotate .35s cubic-bezier(.3, 1.8, .5, 1), scale .35s cubic-bezier(.3, 1.8, .5, 1); }
button:active { scale: .95; }
button[aria-pressed='true'] { background: var(--bg); }
@media (hover: hover) { button:hover { rotate: -1.5deg; } }
sup { font: 500 .3em / 1 'Onest Variable', system-ui, sans-serif; vertical-align: 1.35em; }
/* Новый набор плиток подпрыгивает по очереди, при первом заходе анимации нет */
.filters:has(:focus, :active) + .tiles :deep(li) { animation: pop .5s cubic-bezier(.3, 1.5, .5, 1) backwards; }
.filters:has(:focus, :active) + .tiles :deep(li:nth-child(2)) { animation-delay: .06s; }
.filters:has(:focus, :active) + .tiles :deep(li:nth-child(n + 3)) { animation-delay: .12s; }
@keyframes pop { from { opacity: 0; transform: translateY(60px) scale(.94); } }
</style>
