<script setup lang="ts">
import latinFont from '@fontsource-variable/sofia-sans-extra-condensed/files/sofia-sans-extra-condensed-latin-wght-normal.woff2?url'
import displayFont from '@fontsource-variable/sofia-sans-extra-condensed/files/sofia-sans-extra-condensed-cyrillic-wght-normal.woff2?url'
import georgianFont from '~/assets/fonts/georgian-display.woff2?url'

const { $lang } = useNuxtApp()
const fonts = { ru: displayFont, en: latinFont, de: latinFont, ka: georgianFont }
useHead({
  htmlAttrs: { lang: $lang },
  script: $lang === 'ru' ? [{ innerHTML: DETECT, tagPosition: 'head', tagPriority: 'critical' }] : [],
  link: [{ rel: 'preload', as: 'font', type: 'font/woff2', href: fonts[$lang], crossorigin: '' }],
  noscript: [{ innerHTML: `<div><img src="https://mc.yandex.ru/watch/${METRIKA}" style="position:absolute;left:-9999px" alt=""></div>`, tagPosition: 'bodyClose' }],
})
// Шапка и футер живут вне страниц: куча предметов не собирается заново при каждом переходе
const foot = useState('foot', () => 0)
</script>

<template>
  <div id="top" :style="{ '--foot': `${foot}px` }">
    <SiteHeader />
    <NuxtPage />
    <SiteContact />
  </div>
</template>
