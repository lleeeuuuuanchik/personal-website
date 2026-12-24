import { featured } from '~/data/projects'

/**
 * Какой переход играть между страницами.
 * card: лист проекта раскрывается в страницу и складывается обратно, page: старая страница падает вниз.
 * Сами анимации в assets/moves.css.
 */
export default defineNuxtPlugin((nuxtApp) => {
  const router = useRouter()
  const flying = useFlying()
  const root = document.documentElement
  // Номер записи в истории меняется до перехода только у кнопок «Назад» и «Вперёд»
  const place = () => window.history.state?.position as number | undefined
  let position = place()
  /** Страницы, на которых лежат карточки проектов */
  const cards = (path: string) => /^\/($|work\/?$|services\/.)/.test(bare(path))
  router.afterEach(() => { position = place() })

  router.beforeEach(async (to, from) => {
    if (to.path === from.path || !from.matched.length) return
    const popped = place() !== position
    // Приветствие только при первом заходе, а не при возврате на главную
    root.classList.add('greeted')
    const slug = (path: string) => bare(path).match(/^\/work\/([^/]+)/)?.[1] ?? null
    const [next, was] = [slug(to.path), slug(from.path)]
    // Вперёд летит карточка проекта, назад она складывается туда, где лежала
    flying.value = !popped ? next : cards(to.path) ? was : cards(from.path) ? next : null
    landing.saved = null
    root.dataset.move = flying.value ? 'card' : 'page'
    delete root.dataset.arrived
    root.dataset.way = flying.value && flying.value === was ? 'back' : 'open'
    root.style.setProperty('--fly', featured.find(p => p.shot === flying.value)?.bg ?? '')
    await nextTick()
  })

  nuxtApp.hook('page:view-transition:start', (transition) => {
    landing.settled = transition.finished.catch(() => {}).then(() => { flying.value = null })
  })
  nuxtApp.hook('page:finish', () => {
    const { hash, path } = router.currentRoute.value
    if (path === shown) return
    shown = path
    // Только когда старой страницы уже нет, иначе её заголовок тоже начнёт появляться заново
    root.dataset.arrived = root.dataset.move
    const target = () => hash ? document.getElementById(hash.slice(1)) : null
    const el = target()
    if (landing.saved) window.scrollTo({ ...landing.saved, behavior: 'instant' })
    else if (el) el.scrollIntoView({ behavior: 'instant' })
    else {
      window.scrollTo({ top: 0, behavior: 'instant' })
      // После страницы ошибки приложение монтируется заново, нужный блок появляется чуть позже
      if (hash) requestAnimationFrame(() => target()?.scrollIntoView({ behavior: 'instant' }))
    }
  })
  let shown = router.currentRoute.value.path
})
