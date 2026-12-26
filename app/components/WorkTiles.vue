<script setup lang="ts">
import { featured, type Project } from '~/data/projects'

const { projects } = defineProps<{ projects: Project[] }>()

// У проектов без своей страницы нет и своего цвета
const PAPERS = ['#8ccbff', '#ffb5d2', '#a6ebc9', '#c8b6ff', '#fff']
const tiles = computed(() => projects.map((p, i) => {
  const own = featured.find(f => f.shot === p.shot)
  return {
    ...p,
    own,
    vars: { '--bg': own?.bg ?? PAPERS[i % PAPERS.length], '--fg': own?.ink ?? 'var(--ink)', '--long': Math.max(...p.name.split(' ').map(w => w.length)) },
    // Широкая каждая третья и та, что осталась в ряду одна
    wide: i % 3 === 0 || (i % 3 === 1 && i === projects.length - 1),
    flip: i % 6 === 3,
  }
}))

const { outbound } = useMetrika()
const flying = useFlying()
const name = (shot: string, part: string) => flying.value === shot ? { viewTransitionName: part } : undefined
</script>

<template>
  <ul>
    <li v-for="p in tiles" :id="p.shot" :key="p.shot" :class="{ wide: p.wide, flip: p.flip }" :style="p.vars">
      <NuxtLink :to="p.own ? $to(`/work/${p.shot}`) : p.url" :target="p.own ? undefined : '_blank'" :style="name(p.shot, 'sheet')" @click="p.own || outbound(p, 'project_tile')">
        <div>
          <h3><span :style="name(p.shot, 'title')">{{ p.name }}</span></h3>
          <p>{{ p.about }}</p>
          <span class="go">{{ $t(p.own ? 'Смотреть проект' : 'Открыть сайт') }}</span>
        </div>
        <img
          :src="`/work/${p.shot}-800.webp`" :srcset="`/work/${p.shot}-800.webp 800w, /work/${p.shot}.webp 1600w`" sizes="(max-width: 760px) 92vw, 54vw"
          alt="" width="1280" height="800" loading="lazy" :style="name(p.shot, 'shot')"
        >
      </NuxtLink>
    </li>
  </ul>
</template>

<style scoped>
/* Плитки в цветах проектов: первая из трёх во всю ширину, сайт выглядывает из-за края и под курсором выезжает */
ul { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(8px, .9vw, 16px); }
li { container-type: inline-size; }
.wide { grid-column: 1 / -1; }
a { --pad: clamp(22px, 2.8vw, 52px); display: grid; align-content: space-between; gap: clamp(28px, 3vw, 52px); height: 100%; padding: var(--pad) var(--pad) 0; border-radius: clamp(28px, 3.4vw, 60px); background: var(--bg); color: var(--fg); text-decoration: none; overflow: hidden; }
/* Буква этого шрифта занимает около .44 своей высоты */
h3 { font-size: min(clamp(64px, 10vw, 190px), (100cqw - 2 * var(--pad)) / (var(--long) * .46)); }
p { margin-top: clamp(12px, 1.2vw, 22px); max-width: 30ch; font-size: clamp(17px, 1.4vw, 24px); font-weight: 500; line-height: 1.35; }
.go { display: inline-block; margin-top: clamp(16px, 1.6vw, 28px); padding: 12px 22px; border-radius: 26px; background: var(--fg); color: var(--bg); font-weight: 500; line-height: 1.3; }
img { width: 100%; height: auto; margin-bottom: -14%; border-radius: clamp(10px, 1vw, 18px); box-shadow: 0 1vw 3vw rgb(21 22 26 / .25); rotate: -3deg; translate: 0 6%; transition: rotate .5s cubic-bezier(.3, 1.6, .5, 1), translate .5s cubic-bezier(.3, 1.6, .5, 1); }
a:hover img, a:focus-visible img { rotate: 0deg; translate: 0 0; }
@container (min-width: 700px) {
  /* Широкие плитки через одну показывают сайт слева */
  .wide.flip a { grid-template-columns: minmax(0, 6fr) minmax(0, 5fr); padding-right: var(--pad); padding-left: 0; }
  .wide.flip img { order: -1; width: calc(100% - var(--pad)); margin-left: var(--pad); rotate: 3deg; }
  .wide a { grid-template-columns: minmax(0, 5fr) minmax(0, 6fr); align-content: normal; padding-right: 0; }
  .wide a > div { display: flex; flex-direction: column; align-items: flex-start; padding-bottom: var(--pad); }
  .wide h3 { font-size: min(clamp(64px, 11vw, 210px), (45cqw - 1.5 * var(--pad)) / (var(--long) * .46)); }
  .wide .go { margin-top: auto; }
  .wide p { margin-bottom: clamp(20px, 2vw, 36px); }
  .wide img { width: 108%; max-width: none; height: calc(100% + 48px); margin-bottom: -8%; object-fit: cover; object-position: 0 0; }
}
h3 span { display: inline-block; }
li { scroll-margin-top: 88px; }
@media (max-width: 760px) { ul { grid-template-columns: minmax(0, 1fr); } }
</style>
