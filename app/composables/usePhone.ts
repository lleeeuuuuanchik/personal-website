export const PHONE = '+79631798877'

/** С мышью номер по клику копируется, на телефоне ссылка просто звонит */
export function usePhone() {
  const copied = ref(false)
  async function copy(e: MouseEvent) {
    if (!matchMedia('(hover: hover)').matches) return
    e.preventDefault()
    try {
      await navigator.clipboard.writeText(PHONE)
      copied.value = true
      setTimeout(() => { copied.value = false }, 1600)
    }
    catch {
      location.href = `tel:${PHONE}`
    }
  }
  return { copied, copy }
}
