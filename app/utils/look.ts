/** Положение мыши на экране в переменных --x и --y блока, от -0.5 до 0.5: по ним сдвигаются предметы */
export function look(e: PointerEvent) {
  if (e.pointerType !== 'mouse') return
  // Не ref: во время перехода старая страница ещё ловит мышь, а ref уже пустой
  const { style } = e.currentTarget as HTMLElement
  style.setProperty('--x', String(e.clientX / innerWidth - 0.5))
  style.setProperty('--y', String(e.clientY / innerHeight - 0.5))
}
