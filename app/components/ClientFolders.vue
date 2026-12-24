<script setup lang="ts">
import { featured, projects, type Project } from '~/data/projects'

const all: Project[] = [...featured, ...projects]
// Названия как в data/projects.ts
const folders = [
  { name: 'Медицина', bg: '#8ccbff', names: ['NGC', 'Клиника МЕГА', 'Доставляя Счастье', 'Avicenna+', 'Статус'] },
  { name: 'Культура и учёба', bg: '#ffc933', names: ['O2 Школа', 'Осетинский календарь', 'Дизайн-коллектор'] },
  { name: 'Магазины', bg: '#ffb5d2', names: ['Оболочка', 'Seneca'] },
  { name: 'ИИ-сервисы', bg: '#a6ebc9', names: ['Agents Place', 'Dzyrd'] },
  { name: 'Бизнес', bg: '#c8b6ff', names: ['Агро ERP', 'Serenity', 'ODVA'] },
].map(f => ({ ...f, items: f.names.map(n => all.find(p => p.name === n)!) }))

const page = (p: Project) => featured.some(f => f.url === p.url) ? `/work/${p.shot}` : null
</script>

<template>
  <ul class="folders">
    <li v-for="f in folders" :key="f.name" :style="{ '--bg': f.bg, '--n': f.items.length }">
      <div class="papers" aria-hidden="true">
        <div v-for="(p, i) in f.items" :key="p.url" class="paper" :style="{ '--k': i - (f.items.length - 1) / 2 }">
          <img v-if="p.shot" :src="`/work/${p.shot}-800.webp`" alt="" width="800" height="500" loading="lazy">
          <span v-else>{{ p.name }}</span>
        </div>
      </div>
      <div class="front">
        <h3>{{ f.name }}</h3>
        <p>
          <template v-for="p in f.items" :key="p.url">
            <NuxtLink v-if="page(p)" :to="page(p)!">{{ p.name }}</NuxtLink>
            <a v-else :href="p.url" target="_blank" rel="noopener">{{ p.name }}</a>
          </template>
        </p>
      </div>
    </li>
  </ul>
</template>

<style scoped>
/* --peek на сколько листы торчат над передней стенкой */
.folders { --peek: clamp(120px, 10.5vw, 200px); --round: clamp(20px, 2vw, 36px); display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: clamp(32px, 4vw, 72px) clamp(12px, 1.3vw, 24px); margin: clamp(40px, 5vw, 88px) 0 clamp(40px, 5vw, 80px); padding: 0; list-style: none; }
li { --back: color-mix(in srgb, var(--bg) 80%, var(--ink)); position: relative; grid-column: span 2; display: flex; flex-direction: column; padding-top: var(--peek); perspective: 1200px; }
li:nth-child(-n + 2) { grid-column: span 3; }
/* Задняя стенка с язычком */
li::before { content: ''; position: absolute; inset: calc(var(--peek) * .55) 0 0; border-radius: 0 var(--round) var(--round) var(--round); background: var(--back); }
li::after { content: ''; position: absolute; left: 0; top: calc(var(--peek) * .55 - 26px); width: 34%; height: 27px; border-radius: 16px 16px 0 0; background: var(--back); }

.papers { position: absolute; z-index: 1; inset: calc(var(--peek) * .28) 5% 40px; overflow: visible; }
.paper { --shot: calc(var(--peek) * 1.75); --step: min((100% - var(--shot)) / max(var(--n) - 1, 1), var(--shot) * .82); position: absolute; top: 0; left: calc(50% - var(--shot) / 2 + var(--k) * var(--step)); width: var(--shot); aspect-ratio: 16 / 10; display: grid; place-items: center; border-radius: 10px; overflow: hidden; background: #fff; box-shadow: 0 2px 14px rgb(21 22 26 / .18); transform-origin: 50% 160%; rotate: calc(var(--k) * 2deg); transition: transform .5s cubic-bezier(.3, 1.6, .5, 1), rotate .5s var(--ease); transition-delay: calc((var(--k) + 2) * 25ms); }
.paper img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 0; }
.paper span { place-self: start; padding: 14px 12px; font: 900 calc(var(--peek) * .32) / .85 var(--display); word-spacing: 100vw; text-transform: uppercase; }

.front { position: relative; z-index: 2; flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: clamp(32px, 4vw, 72px); padding: clamp(20px, 2vw, 36px); border-radius: var(--round); background: var(--bg); transform-origin: 50% 100%; transition: transform .5s var(--ease); }
h3 { font-size: clamp(48px, 5vw, 96px); }
.front p { display: flex; flex-wrap: wrap; gap: 4px 18px; font-size: clamp(16px, 1.25vw, 20px); font-weight: 500; }
.front a { padding: 4px 0; text-decoration-thickness: 1px; text-underline-offset: 4px; }
.front a:hover { text-decoration-thickness: 3px; }

li:is(:hover, :focus-within) .paper { transform: translateY(calc(var(--peek) * -.42)); rotate: calc(var(--k) * 5deg); }
li:is(:hover, :focus-within) .front { transform: rotateX(-14deg); }

@media (max-width: 1000px) { li:nth-child(n) { grid-column: span 3; } li:first-child { grid-column: 1 / -1; } }
@media (max-width: 700px) { li:nth-child(n) { grid-column: 1 / -1; } }
</style>
