<script setup lang="ts">
import { Box3, Group, Vector3, type Mesh } from 'three'

interface Ball {
  group: Group
  x: number
  y: number
  /** Прошлое положение: из разницы получается скорость (интегратор Верле) */
  px: number
  py: number
  angle: number
  /** Касается соседа или пола: в куче скорость гаснет быстрее */
  touching: boolean
  /** Где был при прошлой проверке на покой */
  sx: number
  sy: number
  /** Время нажатия, от него дёргается */
  poked: number
}

const STEP = 1 / 120
// Скорость падения: меньше GRAVITY и AIR, медленнее летят
const GRAVITY = 12
const AIR = 0.985

const canvas = useTemplateRef('canvas')
let cleanup = () => {}
onMounted(() => start().catch(console.error)) // без 3D футер остаётся просто тёмным
onBeforeUnmount(() => cleanup())

async function start() {
  const el = canvas.value!
  const host = el.parentElement!
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches
  const stage = createStage(el, 1.5)
  const { renderer, scene, camera, halfH } = stage
  const abort = new AbortController()
  const { signal } = abort
  let frame = 0
  cleanup = () => {
    abort.abort()
    cancelAnimationFrame(frame)
    renderer.dispose()
    renderer.forceContextLoss()
  }

  // На новой странице ждём, пока до футера останется полтора экрана, и конца перехода
  await new Promise<void>((resolve) => {
    const near = new IntersectionObserver(([entry]) => {
      if (!entry!.isIntersecting) return
      near.disconnect()
      resolve()
    }, { rootMargin: '150% 0px' })
    near.observe(host)
    signal.addEventListener('abort', () => near.disconnect())
  })
  await landing.settled
  if (signal.aborted) return

  let radius = 1
  /** Верх футера в координатах сцены: выше предметы не утащить */
  let lid = halfH

  const pile = await loadModels('/models/pile.glb')
  if (signal.aborted) return
  // Каждая модель падает один раз, порядок каждый раз новый
  const models = [...pile.children].sort(() => Math.random() - 0.5).map((model) => {
    const box = new Box3().setFromObject(model)
    const size = box.getSize(new Vector3())
    model.position.sub(box.getCenter(new Vector3()))
    const fit = new Group()
    fit.add(model)
    fit.scale.setScalar(2.15 / Math.max(size.x, size.y))
    fit.rotation.set(0.12, 0.25, 0)
    return fit
  })

  function resize() {
    const w = el.clientWidth
    const h = el.clientHeight
    lid = halfH - (h - host.clientHeight) * (2 * halfH / h)
    stage.resize(w, h)
    // Размер такой, чтобы куча заняла пустое место под контактами
    const pit = parseFloat(getComputedStyle(host).paddingBottom)
    const px = Math.sqrt((pit * w * 0.42) / (Math.PI * models.length))
    radius = Math.min(px, 84) * (2 * halfH / h)
  }
  resize()

  const balls: Ball[] = models.map((model, i) => {
    const group = new Group()
    group.add(model)
    scene.add(group)
    const x = (Math.random() * 2 - 1) * stage.halfW * 0.6
    const y = halfH + radius + i * radius * 0.9
    return { group, x, y, px: x + (Math.random() - 0.5) * 0.02, py: y, angle: (Math.random() - 0.5) * 2, touching: false, sx: x, sy: y, poked: -Infinity }
  })

  let held: Ball | null = null
  // Улеглась, значит спит, пока кто-нибудь не потащит предмет
  let asleep = false
  let steps = 0
  let dragged = false
  const mouse = { x: 0, y: 0 }
  const grab = { x: 0, y: 0 }
  const from = { x: 0, y: 0 }
  function track(e: PointerEvent) {
    const box = el.getBoundingClientRect()
    mouse.x = (((e.clientX - box.left) / box.width) * 2 - 1) * stage.halfW
    mouse.y = (1 - ((e.clientY - box.top) / box.height) * 2) * halfH
  }
  const under = () => balls.find(b => Math.hypot(b.x - mouse.x, b.y - mouse.y) < radius) ?? null
  const fixed = (b: Ball) => b === held && dragged

  window.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse' || (!held && !host.contains(e.target as Node))) return
    track(e)
    if (held && Math.hypot(e.clientX - from.x, e.clientY - from.y) > 5) {
      dragged = true
      asleep = false
    }
    const over = e.target instanceof Element && !e.target.closest('a')
    host.style.cursor = held ? 'grabbing' : over && under() ? 'grab' : ''
  }, { signal, passive: true })
  host.addEventListener('pointerdown', (e) => {
    if (e.button !== 0 || (e.target as Element).closest('a')) return
    track(e)
    const ball = under()
    if (!ball) return
    ball.poked = performance.now()
    // Пальцем только нажимаем: движение пальца листает страницу
    if (e.pointerType !== 'mouse') return
    held = ball
    dragged = false
    grab.x = ball.x - mouse.x
    grab.y = ball.y - mouse.y
    host.style.cursor = 'grabbing'
    e.preventDefault()
  }, { signal })
  const release = () => {
    held = null
    dragged = false
    host.style.cursor = ''
  }
  window.addEventListener('pointerup', release, { signal })
  window.addEventListener('pointercancel', release, { signal })

  // ponytail: все предметы для физики круглые, для куч из палок и коробок нужен Rapier
  function simulate() {
    if (asleep) return
    for (const b of balls) {
      const damp = b.touching ? 0.94 : AIR
      b.touching = false
      const vx = Math.min(Math.max((b.x - b.px) * damp, -0.3), 0.3)
      const vy = Math.min(Math.max((b.y - b.py) * damp, -0.3), 0.3)
      b.px = b.x
      b.py = b.y
      if (b === held && dragged) {
        const top = lid - radius
        b.x += (mouse.x + grab.x - b.x) * 0.15
        b.y += (Math.min(mouse.y + grab.y, top) - b.y) * 0.15
        continue
      }
      b.x += vx
      b.y += vy - GRAVITY * STEP * STEP
    }
    const push = 2 * radius
    for (let pass = 0; pass < 4; pass++) {
      for (let i = 0; i < balls.length; i++) {
        const a = balls[i]!
        for (let j = i + 1; j < balls.length; j++) {
          const b = balls[j]!
          const dx = b.x - a.x
          const dy = b.y - a.y
          const d = Math.hypot(dx, dy) || 0.001
          if (d >= push) continue
          if (!pass) {
            // Скорость сближения: лежащие рядом предметы молчат
            const hit = ((a.x - a.px - b.x + b.px) * dx + (a.y - a.py - b.y + b.py) * dy) / d / radius
            if (hit > 0.045) knock(hit * 2, a.x / stage.halfW)
          }
          a.touching = b.touching = true
          const still = fixed(a)
          const other = fixed(b)
          const k = ((push - d) / d) * (still || other ? 1 : 0.5)
          if (!still) {
            a.x -= dx * k
            a.y -= dy * k
          }
          if (!other) {
            b.x += dx * k
            b.y += dy * k
          }
        }
        a.x = Math.min(Math.max(a.x, radius - stage.halfW), stage.halfW - radius)
        const floor = radius - halfH
        // Стена слегка отталкивает, иначе вдоль неё вырастает столб
        if (stage.halfW - Math.abs(a.x) < radius * 1.05 && a.y > floor + radius) a.x -= Math.sign(a.x) * radius * 0.006
        if (a.y < floor) {
          const fall = a.y - a.py
          a.y = floor
          a.touching = true
          if (fall < -0.02) {
            a.py = a.y + fall * 0.35
            knock(-fall * 12, a.x / stage.halfW)
          }
          a.px += (a.x - a.px) * 0.12 // трение о пол: где упал, там и лежит
        }
      }
    }
    for (const b of balls) {
      if (fixed(b)) continue
      const roll = b.x - b.px
      if (Math.abs(roll) > 0.0008) b.angle -= roll / radius
    }
    if (++steps % 60 || dragged) return
    asleep = true
    for (const b of balls) {
      if (Math.hypot(b.x - b.sx, b.y - b.sy) > radius * 0.08) asleep = false
      b.sx = b.x
      b.sy = b.y
    }
  }

  function draw() {
    const now = performance.now()
    for (const b of balls) {
      const t = (now - b.poked) / 1000
      const jerk = t < 0.8 && !calm ? Math.sin(t * 38) * Math.exp(-t * 6) : 0
      b.group.position.set(b.x, b.y, 0)
      b.group.rotation.z = b.angle + jerk * 0.45
      b.group.scale.setScalar(radius * (1 + jerk * 0.12))
    }
    renderer.render(scene, camera)
  }
  if (calm) for (let i = 0; i < 1800; i++) simulate()

  await renderer.compileAsync(scene, camera)
  if (signal.aborted) return

  // Если дуга уже ушла за верх экрана, очередь ждёт у края экрана, чтобы не было паузы
  let edge = halfH
  function follow() {
    const box = el.getBoundingClientRect()
    const top = halfH - Math.max(-box.top, 0) * (2 * halfH / box.height)
    if (top >= edge) return
    for (const b of balls) {
      if (b.y < edge + radius * 0.9) continue
      b.y -= edge - top
      b.py -= edge - top
    }
    edge = top
  }

  let last = 0
  let debt = 0
  function loop(now: number) {
    frame = requestAnimationFrame(loop)
    debt = Math.min(debt + (now - (last || now)) / 1000, 0.05)
    last = now
    // Куча спит и никто не дёргается: картинка не меняется, видеокарту не трогаем
    if (asleep && balls.every(b => now - b.poked > 1000)) return
    follow()
    for (; debt >= STEP; debt -= STEP) simulate()
    draw()
  }

  // После потери контекста холст пустой, рисуем заново
  el.addEventListener('webglcontextrestored', () => { asleep = false }, { signal })
  const size = new ResizeObserver(() => {
    resize()
    asleep = false
    draw()
  })
  size.observe(host)
  // Старт, как только показалась четверть футера
  const seen = new IntersectionObserver(([entry]) => {
    cancelAnimationFrame(frame)
    last = 0
    if (entry!.isIntersecting) frame = requestAnimationFrame(loop)
  }, { rootMargin: '0px 0px -25% 0px' })
  seen.observe(host)
  signal.addEventListener('abort', () => {
    size.disconnect()
    seen.disconnect()
    scene.traverse(o => (o as Mesh).geometry?.dispose())
  })
}
</script>

<template>
  <canvas ref="canvas" class="pile" aria-hidden="true" />
</template>

<style scoped>
/* Холст повторяет форму чёрного блока вместе с дугой (--arc из index.vue): предметы появляются из-за её края */
.pile { position: absolute; left: 0; bottom: 0; width: 100%; height: calc(100% + var(--arc) - 1px); clip-path: inset(0 round 50% 50% 0 0 / var(--arc) var(--arc) 0 0); pointer-events: none; }
</style>
