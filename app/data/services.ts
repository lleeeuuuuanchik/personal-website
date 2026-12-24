export interface Service {
  /** Якорь на странице и картинка в public/img/services */
  id: string
  name: string
  about: string
  /** Цена «от» в рублях. Если не указана, на сайте написано «После разговора» */
  from?: number
  /** Похожие проекты, поле shot из projects.ts */
  examples: string[]
}

export const price = (from?: number) => from ? `от\u00A0${from.toLocaleString('ru-RU')}\u00A0₽` : 'После разговора'

export const services: Service[] = [
  { id: 'landing', name: 'Лендинг', from: 30000, about: 'Одна страница под рекламу или запуск продукта: текст по делу, быстрая загрузка, заявки в Телеграм или на почту', examples: ['dzyrd'] },
  { id: 'company', name: 'Сайт компании', from: 60000, about: 'Услуги, команда, цены, новости. С админкой, чтобы менять всё без разработчика', examples: [] },
  { id: 'shop', name: 'Интернет-магазин', from: 100000, about: 'Каталог с поиском и фильтрами, корзина, личный кабинет, оплата', examples: ['obolochka'] },
  { id: 'service', name: 'Веб-сервис', from: 100000, about: 'Личные кабинеты, отчёты, интеграции, ИИ внутри продукта', examples: ['agents-place', 'dzyrd'] },
  { id: 'design', name: 'Дизайн', from: 30000, about: 'Интерфейс и макеты без разработки: отдам вашей команде в понятном виде', examples: [] },
  { id: 'fixes', name: 'Доработка', about: 'Ускорю, починю или обновлю готовый сайт на Vue и Nuxt', examples: [] },
]
