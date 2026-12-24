export default defineEventHandler((event) => {
  setHeader(event, 'content-type', 'text/plain')
  const { siteUrl } = useRuntimeConfig(event).public
  return `User-agent: *\nDisallow:\n${siteUrl ? `\nSitemap: ${siteUrl}/sitemap.xml\n` : ''}`
})
