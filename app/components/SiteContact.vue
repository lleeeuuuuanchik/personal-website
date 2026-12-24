<script setup lang="ts">
// Высоту футера знает главная: ровно столько список проектов стоит на месте, пока его накрывают
const foot = useState('foot', () => 0)
const contact = useTemplateRef('contact')
onMounted(() => {
  const size = new ResizeObserver(() => { foot.value = contact.value?.offsetHeight ?? 0 })
  size.observe(contact.value!)
  onBeforeUnmount(() => size.disconnect())
})
</script>

<template>
  <footer id="contact" ref="contact" class="contact">
    <!-- Готовим за полтора экрана до футера, чтобы падение началось сразу -->
    <LazyToyPile :hydrate-on-visible="{ rootMargin: '150% 0px' }" />
    <h2>Есть задача?</h2>
    <div class="contact-row">
      <a class="key" :href="TELEGRAM" target="_blank" rel="noopener" @pointerdown="clack">
        <img src="/img/keycap.webp" alt="" width="480" height="480" loading="lazy">
        <span>Нажмите&nbsp;на&nbsp;Л, откроется Телеграм</span>
      </a>
      <address>
        <a :href="TELEGRAM" target="_blank" rel="noopener">@lleeeuuuuanchik</a>
        <a href="tel:+79631798877">+7 963 179-88-77</a>
        <NuxtLink class="legal" to="/privacy">Персональные данные</NuxtLink>
      </address>
    </div>
  </footer>
</template>

<style scoped>
/* Главная наезжает на футер, остальные страницы стоят над ним */
.home + .contact { margin-top: calc(var(--foot) * -1); }
.contact { --arc: clamp(32px, 6vw, 96px); position: relative; padding: clamp(32px, 3.6vw, 64px) var(--edge) clamp(190px, 25svh, 280px); background: var(--ink); color: var(--paper); }
.contact h2 { font-size: 13vw; white-space: nowrap; }
.contact h2, .contact-row { position: relative; pointer-events: none; }
.contact-row a { pointer-events: auto; }
.contact-row { display: flex; justify-content: space-between; align-items: flex-end; flex-wrap: wrap; gap: 24px 40px; margin-top: clamp(16px, 2vw, 32px); }
.key { display: flex; align-items: center; gap: 24px; text-decoration: none; }
.key img { width: clamp(112px, 11vw, 180px); height: auto; transition: transform .16s var(--ease); }
.key:hover img { transform: translateY(6px); }
.key:active img { transform: translateY(16px) scaleY(.92); }
.key span { max-width: 14ch; font-size: clamp(18px, 1.6vw, 24px); line-height: 1.3; }
address { display: grid; gap: 12px; font-style: normal; font-size: clamp(22px, 2.6vw, 40px); font-weight: 500; letter-spacing: -.02em; }
address a { text-underline-offset: .2em; text-decoration-thickness: 2px; text-decoration-color: rgb(230 232 236 / .3); transition: text-decoration-color .25s; }
address .legal { justify-self: start; font-size: 16px; font-weight: 400; letter-spacing: 0; text-decoration-thickness: 1px; }
address a:hover { text-decoration-color: var(--tomato); }
.contact::before { content: ''; position: absolute; left: 0; right: 0; bottom: calc(100% - 1px); height: var(--arc); background: inherit; clip-path: ellipse(50% 100% at 50% 100%); }
@media (max-width: 760px) { .contact h2 { font-size: 24vw; white-space: normal; } }
</style>
