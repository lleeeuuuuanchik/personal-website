export interface Project {
  name: string
  url: string
  about: string
  /** Файл в public/work без расширения */
  shot?: string
}

export interface FeaturedProject extends Project {
  kind: string
  bg: string
  ink: string
}

export const featured: FeaturedProject[] = [
  { name: 'Agents Place', kind: 'ИИ-сервис', url: 'https://agents-place.com/', shot: 'agents-place', about: 'Нейросети и ИИ-агенты в одном месте. Оплата за ответ, без подписки.', bg: '#1f4d43', ink: '#c9f2d8' },
  { name: 'Dzyrd', kind: 'ИИ-сервис', url: 'https://dzyrd.io/', shot: 'dzyrd', about: 'Речевая аналитика: записывает, расшифровывает и разбирает звонки колл-центра.', bg: '#2b4bf2', ink: '#ffffff' },
  { name: 'Оболочка', kind: 'Интернет-магазин', url: 'https://obolochkastore.ru/', shot: 'obolochka', about: 'Магазин косметики и всего для маникюра с каталогом, брендами и блогом.', bg: '#e8cdb5', ink: '#4a2412' },
  { name: 'Осетинский календарь', kind: 'Сайт и приложение', url: 'https://os-calendar.ru/', shot: 'os-calendar', about: 'Праздники, обычаи, молитвы и фамилии на русском и осетинском.', bg: '#ffc933', ink: '#15161a' },
]

export const projects: Project[] = [
  { name: 'O2 Школа', url: 'https://o2.school/', shot: 'o2-school', about: 'Школа программирования' },
  { name: 'Serenity', url: 'https://serenity.agency/', shot: 'serenity', about: 'Маркетинговое агентство' },
  { name: 'Дизайн-коллектор', url: 'http://design-collector.ru/', shot: 'design-collector', about: 'Коллекция мирового дизайна' },
  { name: 'Seneca', url: 'https://senecapeople.ru/', shot: 'seneca', about: 'Магазин косметики' },
  { name: 'NGC', url: 'https://ngc-clinic.ru/', shot: 'ngc', about: 'Клиника репродукции и генетики' },
  { name: 'Клиника МЕГА', url: 'https://mega-clinic.ru/', shot: 'mega', about: 'Многопрофильная клиника' },
  { name: 'Доставляя Счастье', url: 'https://roddom-vld.ru/', shot: 'roddom', about: 'Частный роддом' },
  { name: 'Avicenna+', url: 'https://avicennaplusvld.ru/', shot: 'avicenna', about: 'Диагностика и лечение боли' },
  { name: 'Статус', url: 'https://klinikastatus.ru/', shot: 'status', about: 'Медицинский центр' },
  { name: 'Агро ERP', url: 'https://agro-erp.ru/', about: 'ERP для агробизнеса' },
  { name: 'ODVA', url: 'https://odva.pro/', about: 'Цифровое агентство' },
]
