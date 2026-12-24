import type { Project } from '~/data/projects'
import type { Service } from '~/data/services'

/** Номер счётчика Яндекс Метрики */
export const METRIKA = 115552750

interface Ym { (...args: unknown[]): void, a?: unknown[][], l?: number }
declare global { interface Window { ym?: Ym } }

type ServiceType = Service['id'] | 'none'

/** Цели заведены в кабинете Метрики, названия менять нельзя. page_path добавляет reachGoal */
export interface Goals {
  estimate_start: object
  estimate_telegram: {
    service_type: ServiceType
    /** Цена «от» в рублях на всех языках, у доработки цены нет */
    estimated_price: number | 'on_request'
    screens_count: string
    /** Через запятую: массив Метрика разложила бы по номерам */
    selected_features: string
  }
  discuss_click: {
    service_type: ServiceType
    button_location: 'services_hero' | 'service_hero' | 'about_hero' | 'contacts_starter' | 'footer'
  }
  project_outbound: {
    project_name: string
    project_domain: string
    button_location: 'case_hero' | 'projects_hero' | 'project_tile' | 'home_ring' | 'home_list' | 'about_folders'
  }
}

/** Посетитель отключил Метрику в этом браузере на странице /privacy */
export function metrikaOff() {
  try { return localStorage.metrika === '0' } catch { return false } // приватный режим
}

/** Счётчик работает только на боевом домене: не локально, не по сети и не на тестовых адресах */
export const metrikaLive = () => import.meta.client && !import.meta.dev && /^(www\.)?lazarov\.ru$/.test(location.hostname) && !metrikaOff()

function reachGoal<G extends keyof Goals>(goal: G, params: Goals[G]) {
  if (import.meta.server) return
  const full = { ...params, page_path: location.pathname }
  if (import.meta.dev) console.info('[metrika]', goal, full)
  else if (metrikaLive()) window.ym?.(METRIKA, 'reachGoal', goal, full)
}

let started = false
/** Первое изменение расчёта, один раз за сессию вкладки */
function estimateStart() {
  if (started || (!import.meta.dev && !metrikaLive())) return
  started = true
  try {
    if (sessionStorage.estimate_start) return
    sessionStorage.estimate_start = '1'
  } catch { /* приватный режим: хватит переменной */ }
  reachGoal('estimate_start', {})
}

/** Переход на сайт проекта */
function outbound(project: Project, button_location: Goals['project_outbound']['button_location']) {
  reachGoal('project_outbound', { project_name: project.name, project_domain: new URL(project.url).hostname, button_location })
}

export const useMetrika = () => ({ reachGoal, estimateStart, outbound })
