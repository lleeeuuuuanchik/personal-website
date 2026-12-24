export interface Project {
  name: string
  url: string
  about: string
  /** Файл в public/work без расширения */
  shot: string
}

export interface FeaturedProject extends Project {
  /** Он же адрес страницы: /work/shot, длинные снимки сайта лежат в public/work/pages: shot-long (1400×3270) и shot-phone (560×3940) */
  shot: string
  lead: string
  /** Заголовок для поисковиков: что это и на чём сделано */
  title: string
  features: { name: string, about: string }[]
  stack: string[]
  /** Что было нужно, что сделал именно ты и что вышло. Пока пусто, блок не показывается */
  story?: { task: string, done: string, result: string }
  kind: string
  bg: string
  /** Два предмета на первом экране страницы, модели собирает blender/services.py */
  toys: [string, string]
  ink: string
}

export const featured: FeaturedProject[] = [
  {
    name: 'Agents Place', kind: 'ИИ-сервис', url: 'https://agents-place.com/', shot: 'agents-place', toys: ['chat', 'bolt'], about: 'Нейросети и ИИ-агенты в одном месте. Оплата за ответ, без подписки.',
    bg: '#1f4d43', ink: '#c9f2d8',
    title: 'Agents Place: каталог ИИ-агентов на Nuxt и Laravel',
    lead: 'Каталог ИИ-агентов и больше 30 моделей в одном окне: тексты, картинки, видео и музыка. Платишь за ответ, а не за подписку.',
    features: [
      { name: 'Каталог агентов', about: 'Юристы, финансы, медицина, учёба: готовые помощники по темам, каждый на своей модели' },
      { name: 'Конструктор', about: 'Своего агента можно собрать без кода: модель, инструкция, файлы и инструменты' },
      { name: 'Оплата', about: 'Российская карта или СБП, цена каждого ответа видна сразу' },
      { name: 'Приложения', about: 'Кроме сайта есть версии для iOS, Android, Mac и Windows' },
    ],
    stack: ['Nuxt 4', 'Vue 3', 'Tiptap', 'Laravel'],
  },
  {
    name: 'Dzyrd', kind: 'ИИ-сервис', url: 'https://dzyrd.io/', shot: 'dzyrd', toys: ['headphones', 'chart'], about: 'Речевая аналитика: записывает, расшифровывает и разбирает звонки колл-центра.',
    bg: '#2b4bf2', ink: '#ffffff',
    title: 'Dzyrd: сервис речевой аналитики на Nuxt',
    lead: 'Сервис слушает звонки колл-центра вместо руководителя: записывает, расшифровывает и показывает, где операторы теряют клиентов.',
    features: [
      { name: 'Разбор звонков', about: 'ИИ расшифровывает каждый разговор и отмечает возражения, причины отказов и эмоции' },
      { name: 'Отчёты', about: 'Оценки операторов и ключевые показатели собраны в графики' },
      { name: 'Сайт продукта', about: 'Объясняет сложный сервис за три шага: подключение, анализ, результат' },
      { name: 'Языки', about: 'Интерфейс переключается на другой язык прямо в шапке' },
    ],
    stack: ['Nuxt 4', 'Vue 3', 'Tailwind CSS', 'Chart.js'],
  },
  {
    name: 'Оболочка', kind: 'Интернет-магазин', url: 'https://obolochkastore.ru/', shot: 'obolochka', toys: ['bag', 'heart'], about: 'Магазин косметики и всего для маникюра с каталогом, брендами и блогом.',
    bg: '#e8cdb5', ink: '#4a2412',
    title: 'Оболочка: интернет-магазин косметики на Nuxt',
    lead: 'Магазин косметики и всего для маникюра. Каталог большой, поэтому главное здесь быстро найти нужное и не потеряться.',
    features: [
      { name: 'Каталог', about: 'Разделы от тональных средств до гель-лаков, отдельные страницы брендов и новинок' },
      { name: 'Покупка', about: 'Поиск, избранное, корзина и личный кабинет всегда под рукой в шапке' },
      { name: 'Бонусы', about: 'Кешбэк с покупок, о нём рассказывает первый экран' },
      { name: 'Для бизнеса', about: 'Отдельный раздел для поставщиков и блог о косметике' },
    ],
    stack: ['Nuxt 3', 'Vue 3', 'Pinia', 'Laravel'],
  },
  {
    name: 'Осетинский календарь', kind: 'Сайт и приложение', url: 'https://os-calendar.ru/', shot: 'os-calendar', toys: ['calendar', 'heart'], about: 'Праздники, обычаи, молитвы и фамилии на русском и осетинском.',
    bg: '#ffc933', ink: '#15161a',
    title: 'Осетинский календарь: сайт и приложение на Nuxt',
    lead: 'Все осетинские праздники, обычаи, молитвы и фамилии в одном месте. На русском и на осетинском.',
    features: [
      { name: 'Праздники', about: 'Ближайшие даты на главной, у каждого праздника своя страница с историей' },
      { name: 'Справочник', about: 'Обычаи, молитвы, фамилии и книги, разложенные по разделам' },
      { name: 'Два языка', about: 'Русский и ирон переключаются в шапке' },
      { name: 'Приложения', about: 'Есть в App Store и Google Play, чтобы не пропускать даты' },
    ],
    stack: ['Nuxt 3', 'Vue 3', 'Pinia', 'i18n'],
  },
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
  { name: 'Агро ERP', url: 'https://agro-erp.ru/', shot: 'agro-erp', about: 'ERP для агробизнеса' },
  { name: 'ODVA', url: 'https://odva.pro/', shot: 'odva', about: 'Цифровое агентство' },
]
