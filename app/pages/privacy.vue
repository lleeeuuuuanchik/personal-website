<script setup lang="ts">
const { $t } = useNuxtApp()
usePageSeo($t('Персональные данные | Леван Лазаров'), $t('Какие данные собирает этот сайт, зачем они нужны и как отказаться.'), '/privacy')
const off = ref(false)
onMounted(() => { off.value = metrikaOff() })
function toggle() {
  try { localStorage.metrika = off.value ? '1' : '0' } catch { /* приватный режим */ }
  location.reload() // работающий счётчик выключается только с перезагрузкой
}
</script>

<template>
  <div>
    <section class="cover"><h1>{{ $t('Персональные данные') }}</h1></section>
    <main>
      <p class="short">{{ $t('Коротко: на\u00A0сайте нет форм и\u00A0регистрации. Посещения считает Яндекс Метрика, её можно отключить кнопкой ниже.') }}</p>

      <h2>{{ $t('Кто отвечает') }}</h2>
      <p>{{ $t('Леван Лазаров. Написать можно в') }}&nbsp;<a :href="TELEGRAM" target="_blank" rel="noopener">{{ $t('Телеграм') }}</a>{{ $t(', позвонить по\u00A0номеру') }} <a href="tel:+79631798877">+7&nbsp;963&nbsp;179-88-77</a>.</p>

      <h2>{{ $t('Что собирается') }}</h2>
      <p>{{ $t('Яндекс Метрика включается при открытии сайта, ставит cookie и\u00A0получает:') }}</p>
      <ul>
        <li>{{ $t('адреса страниц, которые вы\u00A0открыли, и\u00A0откуда пришли;') }}</li>
        <li>{{ $t('IP-адрес, примерный город, браузер, устройство и\u00A0размер экрана;') }}</li>
        <li>{{ $t('запись действий на\u00A0странице: прокрутку, клики и\u00A0движения мыши;') }}</li>
        <li>{{ $t('что вы\u00A0выбрали в\u00A0блоке «Прикинем заказ» и\u00A0какие кнопки нажали.') }}</li>
      </ul>

      <h2>{{ $t('Зачем') }}</h2>
      <p>{{ $t('Чтобы видеть, какие страницы полезны, а\u00A0где люди путаются, и\u00A0исправлять сайт.') }}</p>

      <h2>{{ $t('Кому передаётся') }}</h2>
      <p>{{ $t('Данные обрабатывает ООО\u00A0«Яндекс» по\u00A0своим') }} <a href="https://yandex.ru/legal/confidential/" target="_blank" rel="noopener">{{ $t('правилам') }}</a>{{ $t('. Больше я\u00A0их никому не\u00A0передаю.') }}</p>

      <h2>{{ $t('Как отказаться') }}</h2>
      <p>{{ $t('Нажмите кнопку, и\u00A0счётчик больше не\u00A0загрузится в\u00A0этом браузере. Cookie, которые он\u00A0уже поставил, можно удалить в\u00A0настройках браузера. Попросить удалить данные или узнать, что собрано, можно по\u00A0контактам выше.') }}</p>
      <button class="button" type="button" @click="toggle">{{ $t(off ? 'Включить Метрику' : 'Отключить Метрику') }}</button>

      <h2>{{ $t('Если вы\u00A0мне напишете') }}</h2>
      <p>{{ $t('Сообщения в\u00A0Телеграме остаются в\u00A0нашей переписке. Использую их, только чтобы ответить и\u00A0сделать заказ.') }}</p>

      <h2>{{ $t('Что хранится в\u00A0браузере') }}</h2>
      <p>{{ $t('Отключена\u00A0ли Метрика, включён\u00A0ли звук и\u00A0какой язык вы\u00A0выбрали, а\u00A0до\u00A0закрытия вкладки ещё и\u00A0отметка, что вы\u00A0меняли расчёт заказа. На\u00A0сервер это не\u00A0отправляется.') }}</p>
    </main>
  </div>
</template>

<style scoped>
.cover { background: #a6ebc9; padding-bottom: clamp(32px, 4vw, 72px); }
.cover h1 { font-size: clamp(48px, 12vw, 230px); }
main { max-width: 860px; padding: clamp(40px, 5vw, 88px) var(--edge) calc(clamp(32px, 6vw, 96px) + clamp(72px, 9vw, 160px)); font-size: clamp(18px, 1.3vw, 20px); }
.short { font-size: clamp(22px, 2vw, 30px); font-weight: 500; line-height: 1.3; }
h2 { margin: clamp(40px, 4vw, 64px) 0 16px; font-size: clamp(40px, 4vw, 64px); }
ul { padding-left: 1.2em; list-style: disc; }
.button { margin-top: 24px; border: 0; background: none; font: inherit; font-weight: 500; cursor: pointer; }
</style>
