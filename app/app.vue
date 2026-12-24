<script setup lang="ts">
import displayFont from '@fontsource-variable/sofia-sans-extra-condensed/files/sofia-sans-extra-condensed-cyrillic-wght-normal.woff2?url'

useHead({ link: [{ rel: 'preload', as: 'font', type: 'font/woff2', href: displayFont, crossorigin: '' }] })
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
