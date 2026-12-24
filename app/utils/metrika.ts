/** Номер счётчика Яндекс Метрики */
export const METRIKA = 115552750

/** Посетитель отключил Метрику в этом браузере */
export function metrikaOff() {
  try { return localStorage.metrika === '0' } catch { return false } // приватный режим
}
