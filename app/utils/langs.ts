/** Языки сайта. Русский живёт на адресах без приставки, остальные на /en, /de и /ka. Тексты лежат в texts.ts */
export const LANGS = {
  ru: { name: 'Русский', og: 'ru_RU', currency: 'RUB' },
  en: { name: 'English', og: 'en_US', currency: 'USD' },
  de: { name: 'Deutsch', og: 'de_DE', currency: 'EUR' },
  ka: { name: 'ქართული', og: 'ka_GE', currency: 'GEL' },
} as const
export type Lang = keyof typeof LANGS

/** Цены из services.ts в местной валюте: курс ЦБ на 25.12.2026, округлено до 50, цена урока до целых. Те же суммы стоят словами в texts.ts */
const LOCAL: Record<number, Record<Exclude<Lang, 'ru'>, number>> = {
  1500: { en: 18, de: 17, ka: 47 },
  30000: { en: 350, de: 350, ka: 950 },
  60000: { en: 750, de: 700, ka: 1900 },
  100000: { en: 1200, de: 1150, ka: 3150 },
}
export function inLocal(rub: number, lang: Lang) {
  if (lang === 'ru') return rub
  const sum = LOCAL[rub]?.[lang]
  if (!sum) throw new Error(`Нет цены ${rub} ₽ для языка ${lang}, допишите её в langs.ts`)
  return sum
}

export const langOf = (path: string) => (path.match(/^\/(en|de|ka)(?=\/|$)/)?.[1] ?? 'ru') as Lang
/** Эти страницы из niches.ts есть только на русском, спрос на них проверен по России */
export const RU_ONLY = /^\/services\/(clinics|ai|chatbots|ai-agents)\/?$/
/** Адрес без языка: /en/work/ и /work/ это одна страница */
export const bare = (path: string) => path.replace(/^\/(en|de|ka)(?=\/|$)/, '') || '/'
export const localize = (path: string, lang: Lang) => lang === 'ru' ? path : `/${lang}${path === '/' ? '' : path}`

/**
 * Первый заход на русскую страницу: у кого русского нет в настройках браузера, уходит на свой язык, по умолчанию на английский.
 * Срабатывает до отрисовки. Выбор в переключателе главнее. Роботов не трогаем, иначе русские страницы пропадут из поиска.
 */
export const DETECT = `try{if(!${RU_ONLY}.test(location.pathname)){var l=localStorage.lang,n=(navigator.languages||[navigator.language]).map(function(x){return x.slice(0,2).toLowerCase()});if(!l&&!/bot|crawl|spider|yandex|lighthouse|pagespeed|headless/i.test(navigator.userAgent)&&!n.some(function(x){return/^(ru|uk|be|kk|ky|os)$/.test(x)}))l=/^(de|ka)$/.test(n[0])?n[0]:'en';if(/^(en|de|ka)$/.test(l)){sessionStorage.referrer=document.referrer;location.replace('/'+l+location.pathname+location.search+location.hash)}}}catch(e){}`
