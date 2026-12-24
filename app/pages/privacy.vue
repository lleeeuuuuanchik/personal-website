<script setup lang="ts">
usePageSeo('Персональные данные | Леван Лазаров', 'Какие данные собирает этот сайт, зачем они нужны и как отказаться.', '/privacy')
const off = ref(false)
onMounted(() => { off.value = metrikaOff() })
function toggle() {
  try { localStorage.metrika = off.value ? '1' : '0' } catch { /* приватный режим */ }
  location.reload() // работающий счётчик выключается только с перезагрузкой
}
</script>

<template>
  <div>
    <section class="cover"><h1>Персональные данные</h1></section>
    <main>
      <p class="short">Коротко: на&nbsp;сайте нет форм и&nbsp;регистрации. Посещения считает Яндекс Метрика, её можно отключить кнопкой ниже.</p>

      <h2>Кто отвечает</h2>
      <p>Леван Лазаров. Написать можно в&nbsp;<a :href="TELEGRAM" target="_blank" rel="noopener">Телеграм</a>, позвонить по&nbsp;номеру <a href="tel:+79631798877">+7&nbsp;963&nbsp;179-88-77</a>.</p>

      <h2>Что собирается</h2>
      <p>Яндекс Метрика включается при открытии сайта, ставит cookie и&nbsp;получает:</p>
      <ul>
        <li>адреса страниц, которые вы&nbsp;открыли, и&nbsp;откуда пришли;</li>
        <li>IP-адрес, примерный город, браузер, устройство и&nbsp;размер экрана;</li>
        <li>запись действий на&nbsp;странице: прокрутку, клики и&nbsp;движения мыши;</li>
        <li>что вы&nbsp;выбрали в&nbsp;блоке «Прикинем заказ» и&nbsp;какие кнопки нажали.</li>
      </ul>

      <h2>Зачем</h2>
      <p>Чтобы видеть, какие страницы полезны, а&nbsp;где люди путаются, и&nbsp;исправлять сайт.</p>

      <h2>Кому передаётся</h2>
      <p>Данные обрабатывает ООО&nbsp;«Яндекс» по&nbsp;своим <a href="https://yandex.ru/legal/confidential/" target="_blank" rel="noopener">правилам</a>. Больше я&nbsp;их никому не&nbsp;передаю.</p>

      <h2>Как отказаться</h2>
      <p>Нажмите кнопку, и&nbsp;счётчик больше не&nbsp;загрузится в&nbsp;этом браузере. Cookie, которые он&nbsp;уже поставил, можно удалить в&nbsp;настройках браузера. Попросить удалить данные или узнать, что собрано, можно по&nbsp;контактам выше.</p>
      <button class="button" type="button" @click="toggle">{{ off ? 'Включить Метрику' : 'Отключить Метрику' }}</button>

      <h2>Если вы&nbsp;мне напишете</h2>
      <p>Сообщения в&nbsp;Телеграме остаются в&nbsp;нашей переписке. Использую их, только чтобы ответить и&nbsp;сделать заказ.</p>

      <h2>Что хранится в&nbsp;браузере</h2>
      <p>Отключена&nbsp;ли Метрика и&nbsp;включён&nbsp;ли звук, а&nbsp;до&nbsp;закрытия вкладки ещё и&nbsp;отметка, что вы&nbsp;меняли расчёт заказа. На&nbsp;сервер это не&nbsp;отправляется.</p>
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
