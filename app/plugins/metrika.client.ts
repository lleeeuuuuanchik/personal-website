import { START_LOCATION } from 'vue-router'

interface Ym { (...args: unknown[]): void, a?: unknown[][], l?: number }
declare global { interface Window { ym?: Ym } }

/** Яндекс Метрика. Не считает локальные заходы и тех, кто отключил её на странице /privacy */
export default defineNuxtPlugin(() => {
  if (location.hostname === 'localhost' || metrikaOff()) return
  const ym: Ym = (...args) => { (ym.a ??= []).push(args) }
  ym.l = Date.now()
  window.ym = ym
  const script = document.createElement('script')
  script.async = true
  script.src = `https://mc.yandex.ru/metrika/tag.js?id=${METRIKA}`
  document.head.append(script)
  ym(METRIKA, 'init', { ssr: true, webvisor: true, clickmap: true, ecommerce: 'dataLayer', accurateTrackBounce: true, trackLinks: true, referrer: document.referrer, url: location.href })

  // Страницы меняются без перезагрузки, об этом счётчику надо говорить. Первый заход он отправляет сам
  useRouter().afterEach((to, from, failure) => {
    if (failure || to.path === from.path || from === START_LOCATION) return
    // Заголовок страницы обновляется чуть позже адреса
    setTimeout(() => window.ym!(METRIKA, 'hit', location.origin + to.fullPath, { title: document.title, referer: location.origin + from.fullPath }), 600)
  })
})
