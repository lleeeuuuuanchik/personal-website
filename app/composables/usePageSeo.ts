import type { Service } from '~/data/services'

export const TELEGRAM = 'https://t.me/lleeeuuuuanchik'
export const GITHUB = 'https://github.com/lleeeuuuuanchik'
export const INSTAGRAM = 'https://www.instagram.com/levan.lazarov/'
export const EMAIL = 'levanlazarov20@gmail.com'
/** Собирается из resume/resume.html */
export const RESUME = '/levan-lazarov-resume.pdf'

/** Одна и та же запись о человеке на всех страницах, поисковик склеивает их по @id */
export const PERSON = { '@id': '#levan' }

export const serviceSchema = (s: Service, lang: Lang) => ({
  '@type': 'Service',
  'name': s.name,
  'description': s.about,
  'provider': PERSON,
  ...(s.from && { offers: { '@type': 'Offer', 'priceCurrency': LANGS[lang].currency, 'priceSpecification': { '@type': 'PriceSpecification', 'priceCurrency': LANGS[lang].currency, 'minPrice': inLocal(s.from, lang) } } }),
})

/**
 * Заголовок, описание, картинка для соцсетей, canonical и разметка schema.org.
 * Тексты приходят уже на языке страницы, path всегда без языка.
 * Картинки лежат в public/og по адресу страницы.
 */
export function usePageSeo(title: string, description: string, path: string, type: 'profile' | 'website' = 'website', schema: object[] = [], crumbs = [[title.split(/ \||, /)[0]!, path]]) {
  const { siteUrl } = useRuntimeConfig().public
  const { $lang, $t } = useNuxtApp()
  // Хостинг отдаёт страницы только со слэшем на конце, без него отвечает переадресацией
  const full = (to: string, lang = $lang) => siteUrl + localize(to, lang).replace(/\/?$/, '/')
  useSeoMeta({
    title,
    description,
    ogTitle: title,
    ogDescription: description,
    ogType: type,
    ogLocale: LANGS[$lang].og,
    ogSiteName: $t('Леван Лазаров'),
    twitterCard: 'summary_large_image',
    ogUrl: full(path),
    ogImage: `${siteUrl}/og${localize(path, $lang).replace(/^\/$/, '')}.jpg`,
    ogImageWidth: 1200,
    ogImageHeight: 630,
    // Перед стилями: мессенджеры читают только начало страницы, а стили на «Обо мне» весят 27 КБ
  }, { tagPriority: 20 })

  const id = `${siteUrl}/${PERSON['@id']}`
  const graph = [
    {
      '@type': 'Person',
      '@id': id,
      'name': $t('Леван Лазаров'),
      'alternateName': 'Levan Lazarov',
      'jobTitle': $t('Дизайнер и фулстак-разработчик'),
      'telephone': PHONE,
      'email': EMAIL,
      'address': { '@type': 'PostalAddress', 'addressLocality': $t('Тбилиси'), 'addressCountry': 'GE' },
      'knowsLanguage': ['ru', 'en', 'ka', 'de'],
      'url': `${siteUrl}/`,
      'image': `${siteUrl}/img/me.webp`,
      'sameAs': [TELEGRAM, GITHUB, INSTAGRAM],
    },
    ...schema,
    ...(path === '/' ? [] : [{
      '@type': 'BreadcrumbList',
      'itemListElement': [[$t('Главная'), '/'], ...crumbs].map(([name, to], i) => ({
        '@type': 'ListItem', 'position': i + 1, name, 'item': full(to!),
      })),
    }]),
  ]
  useHead({
    link: [
      { rel: 'canonical', href: full(path) },
      ...(RU_ONLY.test(path) ? [] : Object.keys(LANGS) as Lang[]).map(lang => ({ rel: 'alternate', hreflang: lang, href: full(path, lang) } as const)),
      ...(RU_ONLY.test(path) ? [] : [{ rel: 'alternate', hreflang: 'x-default', href: full(path, 'en') } as const]),
    ],
    script: [{
      type: 'application/ld+json',
      innerHTML: JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }).replaceAll('"#levan"', `"${id}"`).replaceAll('<', '\\u003c'),
    }],
  })
}
