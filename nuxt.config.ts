/// <reference types="node" />
// Адрес сайта берётся из NUXT_PUBLIC_SITE_URL во время сборки, например https://example.ru
const siteUrl = (process.env.NUXT_PUBLIC_SITE_URL || '').replace(/\/+$/, '')
// Nuxt сам перечитывает переменную при сборке страниц, поэтому слэш убираем и в ней
if (siteUrl) process.env.NUXT_PUBLIC_SITE_URL = siteUrl

export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: true },
  css: [
    '@fontsource-variable/onest/wght.css',
    '@fontsource-variable/sofia-sans-extra-condensed/wght.css',
    '~/assets/main.css',
    '~/assets/moves.css',
  ],
  // Адреса со слэшем на конце: без него хостинг отвечает переадресацией
  experimental: { viewTransition: true, defaults: { nuxtLink: { trailingSlash: 'append' } } },
  runtimeConfig: { public: { siteUrl } },
  app: {
    head: {
      htmlAttrs: { lang: 'ru' },
      meta: [{ name: 'theme-color', content: '#ffb5d2' }],
      link: [{ rel: 'icon', type: 'image/png', href: '/icon.png' }],
    },
  },
  nitro: { prerender: { routes: ['/robots.txt', ...(siteUrl ? ['/sitemap.xml'] : [])] } },
})
