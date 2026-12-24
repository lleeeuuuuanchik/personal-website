/// <reference types="node" />
import texts from './texts'

const LANGS = ['en', 'de', 'ka']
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
  hooks: {
    // У каждой страницы есть копии на других языках: /work, /en/work, /de/work, /ka/work
    'pages:extend'(pages) {
      const own = [...pages]
      for (const lang of LANGS) pages.push(...own.map(p => ({ ...p, name: `${lang}-${p.name}`, path: `/${lang}${p.path === '/' ? '' : p.path}` })))
    },
    // Из общей таблицы получается по словарю на язык, браузер скачивает только свой
    'app:templates'(app) {
      LANGS.forEach((lang, i) => app.templates.push({
        filename: `texts-${lang}.mjs`,
        getContents: () => `export default ${JSON.stringify(Object.fromEntries(texts.map(row => [row[0], row[i + 1]])))}`,
      }))
    },
  },
  nitro: { prerender: { routes: ['/robots.txt', ...(siteUrl ? ['/sitemap.xml'] : [])] } },
})
