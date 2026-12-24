# Сайт Левана Лазарова

Nuxt 4, статическая сборка, без бэкенда.

- `npm run dev`: разработка на http://localhost:3000
- `NUXT_PUBLIC_SITE_URL=https://домен.ru npm run generate`: сборка в `.output/public`. Без адреса сайта не будет canonical, sitemap и картинки для соцсетей.
- Проекты: `app/data/projects.ts`, скриншоты в `public/work`
- Языки: русский без приставки, `/en`, `/de`, `/ka`. Переводы в `texts.ts`, ключ это русский текст: поменяли его на странице, поменяйте и в таблице. После правки таблицы dev-сервер нужно перезапустить. Без перевода сборка пишет `[texts]`.
- Цены: рубли в `app/data/services.ts`, местные валюты в `app/utils/langs.ts` и словами в `texts.ts`
- 3D-модели: `blender/objects.py` (первый экран), `blender/pile.py` (куча в футере), `blender/logo.py` (логотип) и `blender/about.py` (картинки блока «Обо мне»), команда запуска в начале каждого файла

## Timeweb App Platform

Тип: фронтенд, Nuxt. SSR не включать. Команда сборки `npm run generate`, папка `.output/public`, Node 22 или 24, переменная `NUXT_PUBLIC_SITE_URL`.
