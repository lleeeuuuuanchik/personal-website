export const TELEGRAM = 'https://t.me/lleeeuuuuanchik'

/** Заголовок, описание, картинка для соцсетей и canonical. Абсолютные адреса есть, когда задан NUXT_PUBLIC_SITE_URL */
export function usePageSeo(title: string, description: string, path: string, type: 'profile' | 'website' = 'website') {
  const { siteUrl } = useRuntimeConfig().public
  useSeoMeta({
    title,
    description,
    ogTitle: title,
    ogDescription: description,
    ogType: type,
    ogLocale: 'ru_RU',
    twitterCard: 'summary_large_image',
    ...(siteUrl && { ogUrl: siteUrl + path, ogImage: `${siteUrl}/og.jpg`, ogImageWidth: 1200, ogImageHeight: 630 }),
  })
  if (siteUrl) useHead({ link: [{ rel: 'canonical', href: siteUrl + path }] })
}
