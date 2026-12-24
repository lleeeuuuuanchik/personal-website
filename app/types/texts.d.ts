// Словари собирает nuxt.config.ts из texts.ts
declare module '#build/texts-*' {
  const texts: Record<string, string>
  export default texts
}
