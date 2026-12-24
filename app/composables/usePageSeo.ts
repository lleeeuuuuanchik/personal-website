import type { Service } from '~/data/services'

export const TELEGRAM = 'https://t.me/lleeeuuuuanchik'
export const GITHUB = 'https://github.com/lleeeuuuuanchik'
export const INSTAGRAM = 'https://www.instagram.com/levan.lazarov/'
export const EMAIL = 'levanlazarov20@gmail.com'
/** Собирается из resume/resume.html */
export const RESUME = '/levan-lazarov-resume.pdf'

/** Одна и та же запись о человеке на всех страницах, поисковик склеивает их по @id */
export const PERSON = { '@id': '#levan' }

export const serviceSchema = (s: Service) => ({
  '@type': 'Service',
  'name': s.name,
  'description': s.about,
  'provider': PERSON,
  ...(s.from && { offers: { '@type': 'Offer', 'priceCurrency': 'RUB', 'priceSpecification': { '@type': 'PriceSpecification', 'priceCurrency': 'RUB', 'minPrice': s.from } } }),
})

/**
 * Заголовок, описание, картинка для соцсетей, canonical и разметка schema.org.
 * Абсолютные адреса есть, когда задан NUXT_PUBLIC_SITE_URL. Картинки лежат в public/og по адресу страницы.
 */
export function usePageSeo(title: string, description: string, path: string, type: 'profile' | 'website' = 'website', schema: object[] = [], crumbs = [[title.split(/ \||, /)[0]!, path]]) {
  const { siteUrl } = useRuntimeConfig().public
  // Хостинг отдаёт страницы только со слэшем на конце, без него отвечает переадресацией
  const full = (to: string) => siteUrl + to.replace(/\/?$/, '/')
  useSeoMeta({
    title,
    description,
    ogTitle: title,
    ogDescription: description,
    ogType: type,
    ogLocale: 'ru_RU',
    ogSiteName: 'Леван Лазаров',
    twitterCard: 'summary_large_image',
    ...(siteUrl && { ogUrl: full(path), ogImage: `${siteUrl}/og${path === '/' ? '' : path}.jpg`, ogImageWidth: 1200, ogImageHeight: 630 }),
  })
  if (!siteUrl) return

  const id = `${siteUrl}/${PERSON['@id']}`
  const graph = [
    {
      '@type': 'Person',
      '@id': id,
      'name': 'Леван Лазаров',
      'alternateName': 'Levan Lazarov',
      'jobTitle': 'Дизайнер и фулстак-разработчик',
      'telephone': PHONE,
      'email': EMAIL,
      'address': { '@type': 'PostalAddress', 'addressLocality': 'Тбилиси', 'addressCountry': 'GE' },
      'knowsLanguage': ['ru', 'en', 'ka', 'de'],
      'url': `${siteUrl}/`,
      'image': `${siteUrl}/img/me.webp`,
      'sameAs': [TELEGRAM, GITHUB, INSTAGRAM],
    },
    ...schema,
    ...(path === '/' ? [] : [{
      '@type': 'BreadcrumbList',
      'itemListElement': [['Главная', '/'], ...crumbs].map(([name, to], i) => ({
        '@type': 'ListItem', 'position': i + 1, name, 'item': full(to!),
      })),
    }]),
  ]
  useHead({
    link: [{ rel: 'canonical', href: full(path) }],
    script: [{
      type: 'application/ld+json',
      innerHTML: JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }).replaceAll('"#levan"', `"${id}"`).replaceAll('<', '\\u003c'),
    }],
  })
}
