import { START_LOCATION } from 'vue-router'

/** Яндекс Метрика. Где она работает, решает metrikaLive, события отправляет useMetrika */
export default defineNuxtPlugin(() => {
  if (!metrikaLive()) return
  const ym: NonNullable<typeof window.ym> = (...args) => { (ym.a ??= []).push(args) }
  ym.l = Date.now()
  window.ym = ym
  const script = document.createElement('script')
  script.async = true
  script.src = `https://mc.yandex.ru/metrika/tag.js?id=${METRIKA}`
  document.head.append(script)
  // После перехода на язык посетителя браузер считает источником саму страницу, настоящий запомнил DETECT
  let referrer: string | undefined
  try {
    referrer = sessionStorage.referrer
    delete sessionStorage.referrer
  } catch { /* приватный режим */ }
  ym(METRIKA, 'init', { ssr: true, webvisor: true, clickmap: true, ecommerce: 'dataLayer', accurateTrackBounce: true, trackLinks: true, referrer: referrer ?? document.referrer, url: location.href })

  // trackLinks отправляет адрес нажатой ссылки целиком, а в ссылках на Телеграм лежит текст сообщения.
  // Пока клик идёт по странице, адрес без текста. Браузер открывает ссылку уже после, с полным
  let link: Element | null = null
  let href = ''
  for (const type of ['click', 'auxclick']) {
    addEventListener(type, (e) => {
      link = (e.target as Element).closest('a[href*="?text="]')
      if (!link) return
      href = link.getAttribute('href')!
      link.setAttribute('href', href.split('?')[0]!)
    }, true)
    addEventListener(type, () => { link?.setAttribute('href', href) })
  }

  // Страницы меняются без перезагрузки, об этом счётчику надо говорить. Первый заход он отправляет сам
  useRouter().afterEach((to, from, failure) => {
    if (failure || to.path === from.path || from === START_LOCATION) return
    // Заголовок страницы обновляется чуть позже адреса
    setTimeout(() => window.ym!(METRIKA, 'hit', location.origin + to.path, { title: document.title, referer: location.origin + from.path }), 600)
  })
})
