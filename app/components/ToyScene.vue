<script setup lang="ts">
import { Box3, Group, Vector3 } from 'three'

/**
 * Живые 3D-модели на местах картинок с data-toy внутри родителя.
 * Место, размер и наклон задаёт CSS картинки, поэтому без 3D остаётся она сама.
 */
interface Toy {
  spot: HTMLElement
  group: Group
  rest: readonly [number, number, number]
  tilt: number
  /** Смещение от места в пикселях, когда предмет тащат или бросили */
  x: number
  y: number
  vx: number
  vy: number
  /** Докрутка вокруг вертикали и её скорость */
  turn: number
  spin: number
}

const REST: Record<string, readonly [number, number, number]> = {
  pencil: [0.1, -0.2, 0],
  code: [0, -0.32, 0],
  rocket: [0.1, -0.2, 0],
  browser: [0.14, -0.42, 0],
  bag: [0.17, -0.42, 0],
  keycap: [-0.42, -0.35, 0],
}

const canvas = useTemplateRef('canvas')
let cleanup = () => {}
onMounted(() => start().catch(console.error)) // без 3D остаются картинки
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
  const models = await loadModels('/models/toys.glb')
  if (signal.aborted) return

  const toys = [...host.querySelectorAll<HTMLElement>('[data-toy]')].map((spot): Toy => {
    const model = models.getObjectByName(spot.dataset.toy!)!
    const box = new Box3().setFromObject(model)
    const size = box.getSize(new Vector3())
    model.position.sub(box.getCenter(new Vector3()))
    const fit = new Group()
    fit.add(model)
    fit.scale.setScalar(0.86 / Math.max(size.x, size.y))
    const group = new Group()
    group.add(fit)
    scene.add(group)
    return { spot, group, rest: REST[spot.dataset.toy!]!, tilt: -(parseFloat(getComputedStyle(spot).rotate) || 0) * Math.PI / 180, x: 0, y: 0, vx: 0, vy: 0, turn: 0, spin: 0 }
  })

  const resize = () => stage.resize(host.clientWidth, host.clientHeight)
  resize()
  await renderer.compileAsync(scene, camera)
  if (signal.aborted) return

  let held: Toy | null = null
  const mouse = { x: 0, y: 0 }
  for (const toy of toys) {
    const { spot } = toy
    let from = { x: 0, y: 0, at: 0 }
    spot.addEventListener('pointerenter', () => { if (!calm && !held) toy.spin += 5 }, { signal })
    spot.addEventListener('pointerdown', (e) => {
      if (e.button !== 0) return
      e.preventDefault()
      spot.setPointerCapture(e.pointerId)
      held = toy
      from = { x: e.clientX - toy.x, y: e.clientY - toy.y, at: e.timeStamp }
      toy.vx = toy.vy = 0
    }, { signal })
    spot.addEventListener('pointermove', (e) => {
      if (held !== toy) return
      const [x, y] = [e.clientX - from.x, e.clientY - from.y]
      // Скорость сглажена: по ней предмет летит после броска
      toy.vx += ((x - toy.x) * 60 - toy.vx) * 0.4
      toy.vy += ((y - toy.y) * 60 - toy.vy) * 0.4
      toy.spin += (x - toy.x) * 0.03
      toy.x = x
      toy.y = y
    }, { signal })
    const drop = (e: PointerEvent) => {
      if (held !== toy) return
      held = null
      if (e.timeStamp - from.at < 250 && Math.hypot(toy.x, toy.y) < 8) {
        toy.vy = -500
        toy.spin += 14
      }
      knock(0.5, 0)
    }
    spot.addEventListener('pointerup', drop, { signal })
    spot.addEventListener('pointercancel', drop, { signal })
  }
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
    const home = host.getBoundingClientRect()
    const unit = 2 * halfH / home.height
    toys.forEach((toy, i) => {
      if (toy !== held) {
        toy.vx = (toy.vx - toy.x * 60 * dt) * Math.exp(-3 * dt)
        toy.vy = (toy.vy - toy.y * 60 * dt) * Math.exp(-3 * dt)
        toy.x += toy.vx * dt
        toy.y += toy.vy * dt
      }
      toy.spin = (toy.spin - toy.turn * 14 * dt) * Math.exp(-2 * dt)
      toy.turn += toy.spin * dt

      const box = toy.spot.getBoundingClientRect()
      // Картинка внутри блока, который проявляется, растёт вместе с ним
      const shown = 'fade' in toy.spot.dataset ? Number(getComputedStyle(toy.spot.parentElement!).opacity) : 1
      const lean = Math.abs(Math.cos(toy.tilt)) + Math.abs(Math.sin(toy.tilt))
      const size = box.width / lean * shown
      toy.group.visible = size > 1
      toy.group.scale.setScalar(Math.max(size * unit, 0.001))
      const bob = Math.sin(time * 1.2 + i * 2) * box.width * 0.03
      toy.group.position.set(
        (box.left + box.width / 2 - home.left - home.width / 2 + toy.x) * unit,
        -(box.top + box.height / 2 - home.top - home.height / 2 + toy.y + bob) * unit, 0)
      toy.group.rotation.set(
        toy.rest[0] + mouse.y * 0.25 + Math.sin(time * 0.9 + i) * 0.12,
        toy.rest[1] + mouse.x * 0.3 + Math.sin(time * 0.7 + i * 1.7) * 0.26 + toy.turn,
        toy.tilt - toy.vx * 0.0004)
    })
    renderer.render(scene, camera)
    host.classList.add('live')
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
/* Модель нарисована, картинка остаётся невидимой ручкой для мыши и пальца */
.live [data-toy] { opacity: 0; pointer-events: auto; cursor: grab; touch-action: pan-y; user-select: none; }
.live [data-toy]:active { cursor: grabbing; }
</style>
