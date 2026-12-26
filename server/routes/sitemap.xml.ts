import { featured } from '../../app/data/projects'
import { nichesIn } from '../../app/data/niches'
import { services } from '../../app/data/services'
import { LANGS, localize, type Lang } from '../../app/utils/langs'

export default defineEventHandler((event) => {
  setHeader(event, 'content-type', 'application/xml')
  const { siteUrl } = useRuntimeConfig(event).public
  const pages = ['/', '/work', '/services', '/about', '/contacts', ...services.map(s => `/services/${s.id}`), ...featured.map(p => `/work/${p.shot}`)]
  return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${(Object.keys(LANGS) as Lang[]).flatMap(lang => [...pages, ...nichesIn(lang).map(s => `/services/${s.id}`)].map(p => localize(p, lang))).map(p => `<url><loc>${siteUrl}${p.replace(/\/?$/, '/')}</loc></url>`).join('')}</urlset>`
})
