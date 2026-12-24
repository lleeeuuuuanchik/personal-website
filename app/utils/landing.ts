/** Общее для scrollBehavior, плагина переходов и 3D-сцен */
export const landing = {
  saved: null as { left?: number, top?: number } | null,
  /** Конец текущего перехода: тяжёлые сцены ждут его, чтобы анимация не дёргалась */
  settled: Promise.resolve() as Promise<unknown>,
}
