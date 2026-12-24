/// <reference types="node" />
import texts from './texts'

const LANGS = ['en', 'de', 'ka']
// Полный адрес нужен картинкам для соцсетей, canonical и sitemap. NUXT_PUBLIC_SITE_URL меняет его при переезде
const siteUrl = (process.env.NUXT_PUBLIC_SITE_URL || 'https://lazarov.ru').replace(/\/+$/, '')
// Nuxt сам перечитывает переменную при сборке страниц, поэтому слэш убираем и в ней
process.env.NUXT_PUBLIC_SITE_URL = siteUrl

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
      meta: [
        { name: 'theme-color', content: '#ffb5d2' },
        // Запасная, для 404. Остальным страницам свою ставит usePageSeo
        { property: 'og:image', content: `${siteUrl}/og.jpg` },
      ],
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
  nitro: {
    prerender: {
      routes: ['/robots.txt', '/sitemap.xml'],
      // Nuxt сам добавляет /work, а по ссылкам находит /work/. Обе версии писались в один файл одновременно,
      // и иногда под футером оставался хвост «/html>». Собираем только адреса со слэшем, на них ведут все ссылки
      ignore: [/^\/[^.]*[^/.]$/],
    },
  },
})
