<template>
  <section class="teach">
    <div>
      <h2>{{ $t('Ещё я преподаю') }}</h2>
      <p>{{ $t('Учу программировать с нуля, и детей, и взрослых. За 3 года вёл занятия в частной школе и колледже, сейчас беру и личные уроки, можно онлайн.') }}</p>
      <NuxtLink class="button" :to="$to('/services/teaching')">{{ $t('Про уроки и цену') }}</NuxtLink>
    </div>
    <img src="/img/services/teaching.webp" alt="" width="480" height="480" loading="lazy">
  </section>
</template>

<style scoped>
.teach { display: grid; grid-template-columns: 3fr 2fr; align-items: center; gap: clamp(16px, 3vw, 56px); padding: clamp(24px, 4vw, 72px); border-radius: clamp(28px, 3.4vw, 60px); background: #ffc933; }
.teach h2 { font-size: clamp(52px, 8.4vw, 160px); }
.teach p { max-width: 34ch; margin: clamp(18px, 2vw, 36px) 0; font-size: clamp(18px, 1.7vw, 28px); font-weight: 500; line-height: 1.35; text-wrap: pretty; }
.teach img { width: 100%; height: auto; transition: transform .5s cubic-bezier(.3, 1.8, .5, 1); }
.teach:hover img { transform: translateY(-10px) rotate(-6deg); }
@media (max-width: 760px) { .teach { grid-template-columns: minmax(0, 1fr); } .teach img { justify-self: center; width: 70%; } }
</style>
