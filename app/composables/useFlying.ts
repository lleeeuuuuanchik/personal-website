/** Проект, чей лист сейчас летит между страницами. Имена для перехода получает только он */
export const useFlying = () => useState<string | null>('flying', () => null)
