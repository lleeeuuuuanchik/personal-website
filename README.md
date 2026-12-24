# Сайт Левана Лазарова

Nuxt 4, статическая сборка, без бэкенда.

- `npm run dev`: разработка на http://localhost:3000
- `NUXT_PUBLIC_SITE_URL=https://домен.ru npm run generate`: сборка в `.output/public`. Без адреса сайта не будет canonical, sitemap и картинки для соцсетей.
- Проекты: `app/data/projects.ts`, скриншоты в `public/work`
- 3D-модели: `blender/objects.py` (первый экран), `blender/pile.py` (куча в футере), `blender/logo.py` (логотип) и `blender/about.py` (картинки блока «Обо мне»), команда запуска в начале каждого файла

## Timeweb App Platform

Тип: фронтенд, Nuxt. SSR не включать. Команда сборки `npm run generate`, папка `.output/public`, Node 22 или 24, переменная `NUXT_PUBLIC_SITE_URL`.
