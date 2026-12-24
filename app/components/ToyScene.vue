<script setup lang="ts">
import { Box3, Group, Vector3, type Mesh } from 'three'

const { src = '/models/toys.glb' } = defineProps<{ src?: string }>()

/**
 * Живые 3D-модели на местах картинок с data-toy внутри родителя.
 * Начальное место, размер и наклон задаёт CSS картинки. Перенесённый предмет остаётся там, где его отпустили. У родителя класс toys: картинки скрыты,
 * пока модели не готовы (live), и показываются, только если 3D не запустилось (flat).
 */
interface Toy {
  spot: HTMLElement
  group: Group
  rest: readonly [number, number, number]
  tilt: number
  /** Смещение от места картинки в пикселях и точка, к которой предмет едет, когда его отпустили */
  x: number
  y: number
  toX: number
  toY: number
  /** Место картинки внутри блока и её размер, из последнего кадра */
  spotX: number
  spotY: number
  size: number
  /** Где был в прошлом кадре, по этому считается скорость */
  px: number
  py: number
  vx: number
  vy: number
  /** Докрутка вокруг вертикали и её скорость */
  turn: number
  spin: number
  /** Зрачки, если у предмета есть глаза */
  pupils: Mesh[]
}

const REST: Record<string, readonly [number, number, number]> = {
  pencil: [0.1, -0.2, 0],
  code: [0, -0.32, 0],
  rocket: [0.1, -0.2, 0],
  browser: [0.14, -0.42, 0],
  chat: [0.1, -0.35, 0],
  picture: [0.1, -0.35, 0],
  keycap: [-0.42, -0.35, 0],
  four: [0.08, -0.25, 0],
  zero: [0.08, -0.12, 0],
}

const clamp = (value: number, limit: number) => Math.min(Math.max(value, -limit), limit)

const canvas = useTemplateRef('canvas')
let cleanup = () => {}
onMounted(() => {
  const host = canvas.value!.parentElement!
  start().catch((err) => {
    console.error(err)
    host.classList.add('flat')
  })
})
onBeforeUnmount(() => cleanup())

async function start() {
  const el = canvas.value!
  const host = el.parentElement!
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches
  const abort = new AbortController()
  const { signal } = abort
  cleanup = () => abort.abort()

  await new Promise<void>((resolve) => {
    const near = new IntersectionObserver(([entry]) => {
      if (!entry!.isIntersecting) return
      near.disconnect()
      resolve()
    }, { rootMargin: '100% 0px' })
    near.observe(host)
    signal.addEventListener('abort', () => near.disconnect())
  })
  await landing.settled
  if (signal.aborted) return

  const stage = createStage(el, 2)
  const { renderer, scene, camera, halfH } = stage
  let frame = 0
  signal.addEventListener('abort', () => {
    cancelAnimationFrame(frame)
    renderer.dispose()
    renderer.forceContextLoss()
  })
  await breathe()
  const models = await loadModels(src)
  if (signal.aborted) return

  const toys = [...host.querySelectorAll<HTMLElement>('[data-toy]')].map((spot): Toy => {
    const model = models.getObjectByName(spot.dataset.toy!)!.clone()
    const box = new Box3().setFromObject(model)
    const size = box.getSize(new Vector3())
    model.position.sub(box.getCenter(new Vector3()))
    const fit = new Group()
    fit.add(model)
    fit.scale.setScalar(0.86 / Math.max(size.x, size.y))
    const pupils: Mesh[] = []
    model.traverse((node) => { if (node.name.startsWith('pupil')) pupils.push(node as Mesh) })
    pupils.forEach(pupil => pupil.geometry.computeBoundingSphere())
    const group = new Group()
    group.add(fit)
    scene.add(group)
    return { spot, group, rest: REST[spot.dataset.toy!] ?? [0.12, -0.35, 0], tilt: -(parseFloat(getComputedStyle(spot).rotate) || 0) * Math.PI / 180, x: 0, y: 0, toX: 0, toY: 0, spotX: 0, spotY: 0, size: 0, px: 0, py: 0, vx: 0, vy: 0, turn: 0, spin: 0, pupils }
  })

  let width = host.clientWidth
  const resize = () => {
    stage.resize(host.clientWidth, host.clientHeight)
    // Другая ширина, другая вёрстка: перенесённые предметы могли остаться за краем
    if (width !== host.clientWidth) toys.forEach((toy) => { toy.toX = toy.toY = 0 })
    width = host.clientWidth
  }
  resize()
  await renderer.compileAsync(scene, camera)
  if (signal.aborted) return

  let held: Toy | null = null
  const mouse = { x: 0, y: 0 }
  let from = { x: 0, y: 0, at: 0 }
  let over: Toy | null = null
  /** Предмет под указателем, ищем по самой модели, а не по картинке */
  const hit = (e: { clientX: number, clientY: number }) => {
    const home = host.getBoundingClientRect()
    return toys.findLast(toy => Math.hypot(e.clientX - home.left - toy.spotX - toy.x, e.clientY - home.top - toy.spotY - toy.y) < toy.size * 0.46) ?? null
  }
  const hand = () => {
    host.classList.toggle('grabbing', !!held)
    host.classList.toggle('grab', !held && !!over)
  }
  const drop = (e: PointerEvent) => {
    if (!held) return
    const toy = held
    held = null
    const tap = e.timeStamp - from.at < 250 && Math.hypot(toy.x - toy.toX, toy.y - toy.toY) < 8
    if (tap) {
      toy.vy = -500
      toy.spin += 14
    }
    else {
      // Чуть пролетает по броску, но не за край. Снизу запас под дугу следующего блока
      const half = toy.size / 2
      toy.toX = Math.min(Math.max(toy.x + toy.vx * 0.12, half - toy.spotX), host.clientWidth - half - toy.spotX)
      toy.toY = Math.min(Math.max(toy.y + toy.vy * 0.12, half - toy.spotY), host.clientHeight - Math.max(half, 90) - toy.spotY)
    }
    knock(0.5, 0)
    hand()
  }
  host.addEventListener('pointerdown', (e) => {
    if (e.button !== 0 || held) return
    held = hit(e)
    if (!held) return
    e.preventDefault()
    // Захват ещё и не даёт нажатию дойти до того, что лежит под предметом
    host.setPointerCapture(e.pointerId)
    from = { x: e.clientX - held.x, y: e.clientY - held.y, at: e.timeStamp }
    held.vx = held.vy = held.spin = 0
    hand()
  }, { signal })
  host.addEventListener('pointermove', (e) => {
    if (held) {
      held.x = e.clientX - from.x
      held.y = e.clientY - from.y
      return
    }
    if (e.pointerType !== 'mouse') return
    const now = hit(e)
    if (now && now !== over && !calm) now.spin += 3
    over = now
    hand()
  }, { signal })
  host.addEventListener('pointerleave', () => { over = null; hand() }, { signal })
  host.addEventListener('pointerup', drop, { signal })
  // Браузер забрал палец под прокрутку: предмет возвращается, где стоял
  host.addEventListener('pointercancel', () => { held = null; hand() }, { signal })
  host.addEventListener('dragstart', e => held && e.preventDefault(), { signal })
  // Пальцем: повёл вбок, тащит предмет, повёл вверх или вниз, листает страницу
  let touch: { x: number, y: number, mine: boolean } | null = null
  host.addEventListener('touchstart', (e) => { touch = held && { x: e.touches[0]!.clientX, y: e.touches[0]!.clientY, mine: false } }, { signal, passive: true })
  host.addEventListener('touchmove', (e) => {
    if (!held || !touch) return
    const { clientX, clientY } = e.touches[0]!
    touch.mine ||= Math.abs(clientX - touch.x) > Math.abs(clientY - touch.y)
    if (touch.mine && e.cancelable) e.preventDefault()
  }, { signal, passive: false })
  window.addEventListener('pointermove', (e) => {
    mouse.x = e.clientX / innerWidth * 2 - 1
    mouse.y = e.clientY / innerHeight * 2 - 1
  }, { signal, passive: true })

  let last = 0
  let time = 0
  function loop(now: number) {
    frame = requestAnimationFrame(loop)
    const dt = Math.min((now - (last || now)) / 1000, 1 / 30)
    last = now
    if (!calm) time += dt
    // До замеров: с этого класса начинаются анимации появления
    host.classList.add('live')
    const home = host.getBoundingClientRect()
    const unit = 2 * halfH / home.height
    toys.forEach((toy, i) => {
      if (toy !== held) {
        toy.vx = (toy.vx - (toy.x - toy.toX) * 60 * dt) * Math.exp(-9 * dt)
        toy.vy = (toy.vy - (toy.y - toy.toY) * 60 * dt) * Math.exp(-9 * dt)
        toy.x += toy.vx * dt
        toy.y += toy.vy * dt
      }
      else if (dt) {
        // Скорость считаем по кадрам, а не по событиям мыши: их число за кадр разное, а без движения их нет вовсе
        const soft = 1 - Math.exp(-12 * dt)
        toy.vx += (clamp((toy.x - toy.px) / dt, 2000) - toy.vx) * soft
        toy.vy += (clamp((toy.y - toy.py) / dt, 2000) - toy.vy) * soft
      }
      toy.px = toy.x
      toy.py = toy.y
      toy.spin = (toy.spin - toy.turn * 14 * dt) * Math.exp(-2 * dt)
      toy.turn += toy.spin * dt

      const box = toy.spot.getBoundingClientRect()
      const lean = Math.abs(Math.cos(toy.tilt)) + Math.abs(Math.sin(toy.tilt))
      const size = box.width / lean
      toy.group.visible = size > 1
      toy.size = size
      toy.spotX = box.left + box.width / 2 - home.left
      toy.spotY = box.top + box.height / 2 - home.top
      toy.group.scale.setScalar(Math.max(size * unit, 0.001))
      if (toy.pupils.length) {
        const dx = (mouse.x + 1) / 2 * innerWidth - box.left - box.width / 2 - toy.x
        const dy = (mouse.y + 1) / 2 * innerHeight - box.top - box.height / 2 - toy.y
        const far = 0.8 * toy.pupils[0]!.geometry.boundingSphere!.radius / Math.max(Math.hypot(dx, dy), box.width * 0.3)
        for (const pupil of toy.pupils) pupil.position.set(dx * far, -dy * far, 0)
      }
      const bob = Math.sin(time * 1.2 + i * 2) * box.width * 0.03
      toy.group.position.set(
        (box.left + box.width / 2 - home.left - home.width / 2 + toy.x) * unit,
        -(box.top + box.height / 2 - home.top - home.height / 2 + toy.y + bob) * unit, 0)
      toy.group.rotation.set(
        toy.rest[0] + mouse.y * 0.25 + Math.sin(time * 0.9 + i) * 0.12,
        toy.rest[1] + mouse.x * 0.3 + Math.sin(time * 0.7 + i * 1.7) * 0.26 + toy.turn + clamp(toy.vx * 0.0004, 0.25),
        toy.tilt - clamp(toy.vx * 0.0004, 0.35))
    })
    renderer.render(scene, camera)
  }

  const measure = new ResizeObserver(resize)
  measure.observe(host)
  const seen = new IntersectionObserver(([entry]) => {
    cancelAnimationFrame(frame)
    last = 0
    if (entry!.isIntersecting) frame = requestAnimationFrame(loop)
  })
  seen.observe(host)
  signal.addEventListener('abort', () => {
    measure.disconnect()
    seen.disconnect()
  })
}
</script>

<template>
  <canvas ref="canvas" class="toy-scene" aria-hidden="true" />
</template>

<style>
.toy-scene { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
/* Модель нарисована, картинка только держит её место */
.live [data-toy] { opacity: 0; pointer-events: none; }
.grab, .grab * { cursor: grab !important; }
.grabbing, .grabbing * { cursor: grabbing !important; user-select: none; }
</style>
