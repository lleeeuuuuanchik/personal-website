<script setup lang="ts">
import { featured } from '~/data/projects'

const slug = String(useRoute().params.slug)
const index = featured.findIndex(p => p.shot === slug)
if (index < 0) throw createError({ status: 404, fatal: true })
const project = featured[index]!
const next = featured[(index + 1) % featured.length]!

usePageSeo(`${project.name}, ${project.kind.replace(/^[А-Я](?=[а-я])/, c => c.toLowerCase())} | Леван Лазаров`, project.lead, `/work/${slug}`, 'website', [
  { '@type': 'CreativeWork', 'name': project.name, 'description': project.lead, 'url': project.url, 'contributor': PERSON },
])

const flying = useFlying()
const name = (shot: string, part: string) => flying.value === shot ? { viewTransitionName: part } : undefined
const story = project.story && [['Задача', project.story.task], ['Что сделал', project.story.done], ['Что вышло', project.story.result]]
</script>

<template>
  <div :style="{ '--bg': project.bg, '--fg': project.ink }">
    <section class="cover" :style="name(slug, 'sheet')">
      <h1 :style="name(slug, 'title')">{{ project.name }}</h1>
      <div class="intro">
        <p class="cover-lead">{{ project.lead }}</p>
        <a class="button" :href="project.url" target="_blank" rel="noopener">Открыть сайт</a>
      </div>
      <img
        :src="`/work/${slug}.webp`" :srcset="`/work/${slug}-800.webp 800w, /work/${slug}.webp 1600w`" sizes="96vw"
        :alt="`Главная страница сайта «${project.name}»`" width="1280" height="800" fetchpriority="high" :style="name(slug, 'shot')"
      >
    </section>

    <main>
      <dl v-if="story" class="story">
        <div v-for="[head, text] in story" :key="head"><dt>{{ head }}</dt><dd>{{ text }}</dd></div>
      </dl>
      <section>
        <h2>Что внутри</h2>
        <dl class="features">
          <div v-for="f in project.features" :key="f.name"><dt>{{ f.name }}</dt><dd>{{ f.about }}</dd></div>
        </dl>
      </section>
      <div class="gallery">
        <img :src="`/work/pages/${slug}-1.webp`" :alt="`${project.name}, экран на компьютере`" width="1200" height="750" loading="lazy">
        <img class="phone" :src="`/work/pages/${slug}-3.webp`" :alt="`${project.name} на телефоне`" width="520" height="1125" loading="lazy">
        <img :src="`/work/pages/${slug}-2.webp`" :alt="`${project.name}, ещё один экран`" width="1200" height="750" loading="lazy">
      </div>
      <section class="made">
        <h2>На&nbsp;чём</h2>
        <ul><li v-for="s in project.stack" :key="s">{{ s }}</li></ul>
        <p>Работал в&nbsp;команде</p>
      </section>
    </main>

    <NuxtLink class="next" :to="`/work/${next.shot}`" :style="{ '--bg': next.bg, '--fg': next.ink }">
      <span class="next-body" :style="name(next.shot, 'sheet')">
        <span>Следующий проект</span>
        <b :style="name(next.shot, 'title')">{{ next.name }}</b>
        <img :src="`/work/${next.shot}-800.webp`" alt="" width="1280" height="800" loading="lazy" :style="name(next.shot, 'shot')">
      </span>
    </NuxtLink>
  </div>
</template>

<style scoped>
.cover { padding-bottom: clamp(24px, 3vw, 56px); background: var(--bg); color: var(--fg); }
.cover h1 { font-size: clamp(64px, 15vw, 290px); width: fit-content; }
.intro { display: flex; flex-wrap: wrap; align-items: end; justify-content: space-between; gap: 32px; margin: clamp(24px, 3vw, 48px) 0 clamp(32px, 5vw, 88px); }
.cover-lead { margin: 0; max-width: 38ch; }
.cover .button { --face: var(--fg); color: var(--bg); }
.cover img { width: 100%; height: auto; border-radius: 16px; }
main { display: grid; gap: clamp(80px, 10vw, 176px); padding: clamp(80px, 10vw, 176px) var(--edge); }
h2 { font-size: clamp(64px, 11vw, 200px); }
dl { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(32px, 4vw, 72px) clamp(24px, 4vw, 72px); }
.features { margin-top: clamp(40px, 5vw, 88px); }
.story { grid-template-columns: repeat(3, 1fr); }
dt { font: 900 clamp(40px, 4.6vw, 84px) / .9 var(--display); text-transform: uppercase; }
dd { margin-top: 12px; max-width: 40ch; font-size: clamp(18px, 1.4vw, 22px); color: var(--muted); }
/* Два экрана в столбик, телефон лежит сверху чуть под углом */
.gallery { position: relative; display: grid; gap: 16px; padding: clamp(20px, 3vw, 56px) 0; }
.gallery img { width: 78%; height: auto; border-radius: 16px; outline: 1px solid var(--line); }
.gallery img:last-child { justify-self: end; }
.gallery .phone { position: absolute; z-index: 1; top: 50%; left: 50%; width: 21%; translate: -50% -50%; rotate: 5deg; border-radius: clamp(14px, 2vw, 36px); outline: clamp(4px, .6vw, 10px) solid var(--ink); }
.made { display: grid; gap: clamp(20px, 2vw, 32px); }
.made ul { display: flex; flex-wrap: wrap; gap: 8px; }
.made li { padding: 10px 22px; border-radius: 16px; background: var(--ink); color: var(--paper); font-size: clamp(18px, 1.7vw, 28px); font-weight: 500; }
.made p { color: var(--muted); }
/* Следующий лист выглядывает снизу, под курсором поднимается */
.next { display: block; height: clamp(300px, 34vw, 600px); padding: 24px var(--edge) 0; overflow: clip; text-decoration: none; }
.next-body { position: relative; display: block; height: 100%; padding: clamp(24px, 3vw, 56px); border-radius: 20px 20px 0 0; background: var(--bg); color: var(--fg); overflow: hidden; transition: transform .5s var(--ease); }
.next:hover .next-body { transform: translateY(-16px); box-shadow: 0 16px 0 var(--bg); }
.next b { position: relative; z-index: 1; display: block; width: min-content; margin-top: 16px; font: 900 clamp(60px, 9vw, 170px) / .82 var(--display); text-transform: uppercase; }
.next img { position: absolute; top: 24%; right: 0; width: 46%; height: auto; border-radius: 12px 0 0; }
@media (max-width: 760px) {
  dl, .story { grid-template-columns: 1fr; }
  .gallery img { width: 100%; }
  .gallery .phone { position: static; justify-self: center; width: 56%; margin: -12% 0; translate: none; }
  .next { height: 380px; }
  .next img { top: 58%; width: 80%; }
}
</style>
