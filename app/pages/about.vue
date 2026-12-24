<script setup lang="ts">
usePageSeo(
  'Обо мне | Леван Лазаров, дизайнер и фулстак-разработчик',
  'Леван Лазаров: рисую интерфейсы и сам их программирую. Как я работаю, с кем работал и чем могу помочь.',
  '/about',
  'profile',
)
// Своё фото: положить в public/img и указать здесь, например '/img/levan.webp'
const photo = ''

const fields = [
  { name: 'Медицина', about: 'NGC, МЕГА, Доставляя Счастье, Avicenna+, Статус' },
  { name: 'Магазины', about: 'Оболочка, Seneca' },
  { name: 'ИИ-сервисы', about: 'Agents Place, Dzyrd' },
  { name: 'Культура и учёба', about: 'Осетинский календарь, O2 Школа, Дизайн-коллектор' },
  { name: 'Бизнес', about: 'Агро ERP, Serenity, ODVA' },
]
const steps = [
  { name: 'Разговор', about: 'Вы рассказываете о задаче, я задаю вопросы и говорю, что нужно, а без чего можно обойтись', bg: '#ffb5d2' },
  { name: 'Макет', about: 'Рисую, как всё будет выглядеть на компьютере и телефоне. Правим здесь, пока это быстро', bg: '#ffc933' },
  { name: 'Код', about: 'Собираю сайт и показываю по ходу дела, а не только в конце', bg: '#a6ebc9' },
  { name: 'Запуск', about: 'Выкладываю на сервер, проверяю скорость и то, как сайт видят поисковики', bg: '#8ccbff' },
]
</script>

<template>
  <div>
    <section class="cover">
      <div>
        <h1>Привет, я&nbsp;Леван</h1>
        <p class="cover-lead">Дизайнер и&nbsp;фулстак-разработчик. Мне нравится, когда сайтом приятно пользоваться и&nbsp;хочется что-нибудь в&nbsp;нём потрогать</p>
      </div>
      <img :class="{ photo }" :src="photo || '/img/portrait.webp'" :alt="photo && 'Леван Лазаров'" width="900" height="900">
    </section>
    <main class="arc">
      <section>
        <h2>Как я&nbsp;работаю</h2>
        <ol>
          <li v-for="(s, i) in steps" :key="s.name" :style="{ '--i': i, 'background': s.bg }">
            <h3>{{ s.name }}</h3>
            <p>{{ s.about }}</p>
          </li>
        </ol>
      </section>
      <section>
        <h2>С&nbsp;кем работал</h2>
        <dl>
          <div v-for="f in fields" :key="f.name"><dt>{{ f.name }}</dt><dd>{{ f.about }}</dd></div>
        </dl>
        <NuxtLink class="button" to="/#work">Смотреть проекты</NuxtLink>
      </section>
    </main>
  </div>
</template>

<style scoped>
.cover { display: grid; grid-template-columns: 7fr 5fr; gap: clamp(24px, 4vw, 72px); align-items: center; background: #a6ebc9; }
.cover h1 { font-size: clamp(80px, 13.5vw, 260px); }
.cover img { width: 100%; height: auto; }
.cover .photo { aspect-ratio: 4 / 5; object-fit: cover; border-radius: 28px; rotate: 3deg; }
main { display: grid; gap: clamp(96px, 12vw, 208px); padding: clamp(48px, 7vw, 120px) var(--edge) calc(clamp(32px, 6vw, 96px) + clamp(72px, 9vw, 160px)); }
h2 { font-size: clamp(64px, 11vw, 200px); }
ol { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: clamp(40px, 5vw, 88px); padding: 0; list-style: none; }
/* Каждый шаг ниже предыдущего: лесенка к запуску */
li { min-height: clamp(240px, 24vw, 420px); margin-top: calc(var(--i) * 2.4vw); display: flex; flex-direction: column; justify-content: space-between; gap: 32px; padding: clamp(20px, 1.8vw, 32px); border-radius: 28px; }
h3 { font-size: clamp(48px, 5vw, 92px); }
dl { margin: clamp(40px, 5vw, 88px) 0 clamp(32px, 4vw, 64px); }
dl div { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 32px; align-items: baseline; padding: 24px 0 20px; border-top: 1px solid var(--line); }
dt { font: 900 clamp(40px, 4.6vw, 84px) / .9 var(--display); text-transform: uppercase; }
@media (max-width: 1000px) { ol { grid-template-columns: 1fr 1fr; } li { margin-top: 0; } }
@media (max-width: 760px) {
  .cover, ol, dl div { grid-template-columns: 1fr; }
  .cover img { width: 72%; margin-inline: auto; }
  li { min-height: 0; }
}
</style>
