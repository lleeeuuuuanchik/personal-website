const load = {
  en: () => import('#build/texts-en.mjs'),
  de: () => import('#build/texts-de.mjs'),
  ka: () => import('#build/texts-ka.mjs'),
}

/**
 * Язык страницы. Ключ перевода это сам русский текст: $t('Проекты').
 * Язык меняется только с перезагрузкой, поэтому словарь один на всю загрузку и ничего не пересчитывается
 */
export default defineNuxtPlugin(async () => {
  const lang = langOf(useRequestURL().pathname)
  const texts: Record<string, string> | null = lang === 'ru' ? null : (await load[lang]()).default

  /** Переводит строку, а в списке или объекте все строки внутри. Адреса, цвета и названия без перевода остаются как есть */
  function t<T>(value: T): T {
    if (!texts) return value
    if (typeof value === 'string') {
      const text = texts[value.replaceAll('\u00A0', ' ')]
      if (!text && /[а-яё]/i.test(value) && (import.meta.dev || import.meta.prerender)) console.warn(`[texts] ${lang}: ${value}`)
      return (text ?? value) as T
    }
    if (Array.isArray(value)) return value.map(v => t(v)) as T
    if (value && typeof value === 'object') return Object.fromEntries(Object.entries(value).map(([k, v]) => [k, t(v)])) as T
    return value
  }
  /** «30 000 ₽», $350, 350 € или 950 ₾, в грузинском «от» это окончание, \u2060 не даёт ему уехать на другую строку, exact его убирает. Знак и разделитель ставим сами: Node и браузер пишут лари по-разному */
  const money = (rub: number, exact = false) => {
    const sum = String(inLocal(rub, lang)).replace(/\B(?=(\d{3})+$)/g, { ru: '\u00A0', en: ',', de: '.', ka: '\u00A0' }[lang])
    return { ru: `${sum}\u00A0₽`, en: `$${sum}`, de: `${sum}\u00A0€`, ka: `${sum}\u00A0₾${exact ? '' : '-\u2060დან'}` }[lang]
  }
  const price = (from?: number) => from ? `${t('от')}\u00A0${money(from)}` : t('После разговора')

  return { provide: { lang, t, money, price, to: (path: string) => localize(path, lang) } }
})
