import type { RouterConfig } from '@nuxt/schema'
import { START_LOCATION, type RouteLocationNormalized } from 'vue-router'

function anchor(to: RouteLocationNormalized) {
  const el = document.getElementById(to.hash.slice(1))
  return el ? { el, top: parseFloat(getComputedStyle(el).scrollMarginTop) || 0 } : { top: 0 }
}

export default {
  scrollBehavior(to, from, saved) {
    if (from === START_LOCATION) return saved ?? (to.hash ? anchor(to) : false)
    if (to.path === from.path) return to.hash ? anchor(to) : { top: 0 }
    // На новую страницу скроллит plugins/moves.client.ts: до того, как браузер снимет её для перехода
    landing.saved = saved
    return false
  },
} satisfies RouterConfig
