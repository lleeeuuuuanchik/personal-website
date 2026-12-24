<script setup lang="ts">
import {
  Box3, Color, Group, Raycaster, Vector2, Vector3,
  type Mesh, type MeshStandardMaterial, type Object3D,
} from 'three'

const emit = defineEmits<{ palette: [x: number, y: number] }>()

type ToyName = keyof typeof TOYS
interface Body {
  toy: ToyName
  group: Group
  home: Vector3
  pos: Vector3
  vel: Vector3
  rest: Vector3
  turn: Vector3
  spin: Vector3
  radius: number
}

// Место: доля половины ширины и высоты экрана; size: радиус в долях меньшей стороны
const TOYS = {
  computer: { wide: [0.56, 0.34], tall: [0.12, 0.42], size: 0.2, rest: [0.2, -0.42, 0] },
  cursor: { wide: [0.1, 0.02], tall: [-0.55, 0.02], size: 0.135, rest: [0, 0.35, 0.18] },
  keycap: { wide: [0.84, 0], tall: [0.6, -0.06], size: 0.11, rest: [-0.42, -0.35, -0.2] },
} as const
const ANNOYED = ['Ну хватит', 'Меня укачивает', 'Я всё запоминаю']
const FURIOUS = ['Всё, не трогай меня', 'Руки прочь', 'Сейчас отформатирую что-нибудь']
const PHRASES = ['Кидай, я крепкий', 'Л на клавише меняет цвета', 'Курсор покажет сетку', 'Проекты ниже, глянь', 'Ну всё, пиши в Телеграм']

const { $t } = useNuxtApp()
const canvas = useTemplateRef('canvas')
const bubble = useTemplateRef('bubble')
const phrase = ref('')
const talking = ref(false)
const failed = ref(false)
let cleanup = () => {}

onMounted(() => start().catch((err) => {
  // Без 3D сайт остаётся рабочим: имя в HTML и готовый рендер
  console.error(err)
  failed.value = true
}))
onBeforeUnmount(() => cleanup())

async function start() {
  const el = canvas.value!
  const host = el.parentElement!
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches

  // Видеокарта занята переходом между страницами, сцену собираем после него
  let gone = false
  cleanup = () => { gone = true }
  await landing.settled
  if (gone) return

  const stage = createStage(el, 2)
  const { renderer, scene, camera, halfH } = stage
  const abort = new AbortController()
  const { signal } = abort
  let frame = 0
  let hush: ReturnType<typeof setTimeout> | undefined
  cleanup = () => {
    abort.abort()
    cancelAnimationFrame(frame)
    clearTimeout(hush)
    renderer.dispose()
    renderer.forceContextLoss()
  }

  await breathe()
  const models = await loadModels('/models/objects.glb')
  if (signal.aborted) return
  await breathe()
  // Запоминаем детали сразу: дальше предметы переезжают в другую сцену
  const parts = new Map<string, Object3D>()
  models.traverse(o => parts.set(o.name, o))
  const part = (name: string) => parts.get(name)!

  const toys: Body[] = (Object.keys(TOYS) as ToyName[]).map((toy) => {
    const model = part(toy)
    model.position.sub(new Box3().setFromObject(model).getCenter(new Vector3()))
    const group = new Group()
    group.add(model)
    scene.add(group)
    return {
      toy, group, rest: new Vector3(...TOYS[toy].rest), home: new Vector3(), pos: new Vector3(),
      vel: new Vector3(), turn: new Vector3(), spin: new Vector3(), radius: 1,
    }
  })
  const computer = toys[0]!
  const face = part('face')
  const eyes = [part('eye_l'), part('eye_r')]
  const brows = [part('brow_l'), part('brow_r')]
  // Глаза и брови двигаются вокруг своего центра, а не вокруг центра компьютера
  for (const eye of [...eyes, ...brows]) {
    const mesh = eye as Mesh
    mesh.geometry.computeBoundingBox()
    const c = mesh.geometry.boundingBox!.getCenter(new Vector3())
    mesh.geometry.translate(-c.x, -c.y, -c.z)
    mesh.position.add(c)
  }

  // Злой компьютер краснеет: у корпуса и экрана свои копии материалов
  const blush = [['case', '#ff5a3c', 0.55], ['foot', '#ff5a3c', 0.55], ['screen', '#7a0d05', 1]].map(([name, hot, power]) => {
    const mesh = part(name as string) as Mesh
    const material = (mesh.material as MeshStandardMaterial).clone()
    mesh.material = material
    const cold = material.color.clone()
    return { material, cold, hot: cold.clone().lerp(new Color(hot), power as number) }
  })

  function resize() {
    stage.resize(host.clientWidth, host.clientHeight)
    const { halfW } = stage
    const tall = camera.aspect < 0.9
    for (const body of toys) {
      const cfg = TOYS[body.toy]
      const [x, y] = tall ? cfg.tall : cfg.wide
      body.home.set(x * halfW, y * halfH, 0)
      body.radius = cfg.size * 2 * Math.min(halfH, halfW * (tall ? 1.15 : 0.62))
    }
  }
  resize()
  for (const body of toys) body.pos.copy(body.home)

  const rand = (n: number) => (Math.random() - 0.5) * 2 * n
  function burst() {
    if (calm) return
    for (const toy of toys) {
      toy.vel.set(rand(14), 6 + rand(6), 0)
      toy.spin.set(rand(14), rand(14), rand(8))
    }
  }
  function say(text: string) {
    phrase.value = $t(text)
    talking.value = true
    clearTimeout(hush)
    hush = setTimeout(() => talking.value = false, 3600)
  }
  let said = 0
  // Терпение компьютера: растёт от кликов и тряски, со временем проходит
  let anger = 0
  let furious = false
  function pick(list: string[]) {
    say(list[said++ % list.length]!)
  }
  function flee() {
    held = null
    host.style.cursor = ''
    pick(FURIOUS)
    if (calm) return
    computer.vel.set(target.x > computer.pos.x ? -22 : 22, 9, 0)
    computer.spin.y += 12
  }

  const wired = new Set<MeshStandardMaterial>()
  scene.traverse((o) => {
    const material = (o as Mesh).material as MeshStandardMaterial | undefined
    if (material) wired.add(material)
  })
  const ACTIONS: Record<ToyName, () => void> = {
    computer: () => {
      anger += 0.25
      if (anger < 1) pick(anger > 0.5 ? ANNOYED : PHRASES)
    },
    cursor: () => {
      for (const material of wired) material.wireframe = !material.wireframe
    },
    keycap: () => {
      const box = host.getBoundingClientRect()
      emit('palette', pressed.x - box.left, pressed.y - box.top)
      clack()
      burst()
    },
  }

  // Шейдеры собираются в фоне, страница не подвисает
  await renderer.compileAsync(scene, camera)
  if (signal.aborted) return

  // Ждём, пока приветствие начнёт уезжать, чтобы падение было видно
  const lift = document.querySelector('.intro')?.getAnimations()[0]
  const wait = lift ? Number(lift.effect!.getTiming().delay) + 250 - Number(lift.currentTime) : 0
  if (wait > 0) await new Promise(resolve => setTimeout(resolve, wait))
  if (signal.aborted) return

  // Вход: предметы падают сверху
  if (!calm) {
    for (const toy of toys) {
      toy.pos.y = halfH + toy.radius * 2.5
      toy.spin.set(2, 3, 1)
    }
  }
  hush = setTimeout(() => say('Привет, потрогай меня'), 1500)

  const ray = new Raycaster()
  const pointer = new Vector2()
  const target = new Vector3(0, 99, 0)
  const grab = new Vector3()
  let held: Body | null = null
  let pressed = { x: 0, y: 0, at: 0 }

  function track(e: { clientX: number, clientY: number }) {
    const box = el.getBoundingClientRect()
    pointer.set(((e.clientX - box.left) / box.width) * 2 - 1, 1 - ((e.clientY - box.top) / box.height) * 2)
    target.set(pointer.x * stage.halfW, pointer.y * halfH, 0)
  }
  function hit(): Body | null {
    ray.setFromCamera(pointer, camera)
    let node: Object3D | null = ray.intersectObjects(toys.map(b => b.group), true)[0]?.object ?? null
    while (node) {
      const body = toys.find(b => b.group === node)
      if (body) return body
      node = node.parent
    }
    return null
  }

  let visible = false
  window.addEventListener('pointermove', (e) => {
    if (!visible) return
    track(e)
    if (e.pointerType === 'mouse') host.style.cursor = held ? 'grabbing' : hit() ? 'grab' : ''
  }, { signal, passive: true })

  host.addEventListener('pointerdown', (e) => {
    if (e.button !== 0) return
    track(e)
    held = hit()
    if (!held) return
    if (held === computer && furious) return flee()
    grab.copy(held.pos).sub(target)
    pressed = { x: e.clientX, y: e.clientY, at: e.timeStamp }
    if (e.pointerType === 'mouse') {
      host.style.cursor = 'grabbing'
      e.preventDefault()
    }
  }, { signal })
  host.addEventListener('touchstart', (e) => {
    track(e.touches[0]!)
    if (hit()) e.preventDefault()
  }, { signal, passive: false })

  window.addEventListener('pointerup', (e) => {
    const click = Math.hypot(e.clientX - pressed.x, e.clientY - pressed.y) < 6 && e.timeStamp - pressed.at < 400
    if (held && click) {
      if (!calm) {
        held.vel.y += 5
        held.spin.y += 10
      }
      ACTIONS[held.toy]()
    }
    held = null
    host.style.cursor = ''
  }, { signal })
  window.addEventListener('pointercancel', () => held = null, { signal })

  // Скролл тянет предметы вниз, пружина возвращает их на место
  let scrolled = scrollY
  window.addEventListener('scroll', () => {
    const pull = Math.min(Math.max((scrollY - scrolled) * 0.02, -1.5), 1.5)
    scrolled = scrollY
    if (calm) return
    toys.forEach((toy, i) => {
      if (toy !== held) toy.vel.y -= pull * (1 + i * 0.35)
    })
  }, { signal, passive: true })

  const step = new Vector3()
  /** Пары, которые уже касаются: стучат только в момент встречи */
  const near = new Set<number>()
  function simulate(dt: number) {
    for (const body of toys) {
      if (body === held) {
        body.vel.copy(target).add(grab).sub(body.pos).multiplyScalar(14)
      } else {
        step.copy(body.home).sub(body.pos)
        body.vel.addScaledVector(step, 16 * dt).multiplyScalar(Math.exp(-2.6 * dt))
      }
      body.pos.addScaledVector(body.vel, dt)
      if (body !== held) {
        for (const [axis, half] of [['x', stage.halfW], ['y', halfH]] as const) {
          const limit = Math.max(half - body.radius * 0.8, 0)
          if (Math.abs(body.pos[axis]) > limit && body.pos[axis] * body.vel[axis] > 0) {
            if (Math.abs(body.vel[axis]) > 2) knock(Math.abs(body.vel[axis]) / 14, body.pos.x / stage.halfW)
            body.vel[axis] *= -0.6
          }
        }
      }
      body.spin.x += (-body.vel.y * 1.2 - body.turn.x * 18) * dt
      body.spin.y += (body.vel.x * 1.2 - body.turn.y * 18) * dt
      body.spin.z += (-body.vel.x * 0.6 - body.turn.z * 18) * dt
      body.spin.multiplyScalar(Math.exp(-2.4 * dt))
      body.turn.addScaledVector(body.spin, dt)
    }
    // Предметы толкают друг друга
    for (let i = 0; i < toys.length; i++) {
      const a = toys[i]!
      for (let j = i + 1; j < toys.length; j++) {
        const b = toys[j]!
        step.copy(b.pos).sub(a.pos)
        const gap = a.radius + b.radius - step.length()
        if (gap <= 0) {
          near.delete(i * 3 + j)
          continue
        }
        step.normalize()
        const hit = a.vel.dot(step) - b.vel.dot(step)
        if (hit > 1.5 && !near.has(i * 3 + j)) knock(hit / 14, a.pos.x / stage.halfW)
        near.add(i * 3 + j)
        step.multiplyScalar(gap * 60 * dt)
        if (a !== held) a.vel.sub(step)
        if (b !== held) b.vel.add(step)
      }
    }
  }

  let last = 0
  let time = 0
  let blinkAt = 2.5
  function loop(now: number) {
    frame = requestAnimationFrame(loop)
    const dt = Math.min((now - (last || now)) / 1000, 1 / 30)
    last = now
    time += dt
    simulate(dt)

    if (held === computer) anger += dt * (0.1 + computer.vel.length() * 0.012)
    else anger -= dt * 0.16
    anger = Math.min(Math.max(anger, 0), 1.3)
    if (!furious && anger >= 1) {
      furious = true
      anger = 1.3
      flee()
    } else if (furious && anger < 0.4) {
      furious = false
      say('Ладно, я не в обиде')
    }
    const heat = furious ? 1 : Math.max(anger - 0.4, 0)
    for (const b of blush) b.material.color.lerp(b.hot.clone().lerp(b.cold, 1 - heat), Math.min(dt * 6, 1))

    toys.forEach((body, i) => {
      const bob = calm ? 0 : Math.sin(time * 1.1 + i * 2) * 0.06
      const shake = furious && !calm && body === computer ? Math.sin(time * 70) * 0.05 : 0
      body.group.position.set(body.pos.x + shake, body.pos.y + bob, 0)
      body.group.scale.setScalar(body.radius / 1.12)
      body.group.rotation.set(
        body.rest.x + body.turn.x - pointer.y * 0.18,
        body.rest.y + body.turn.y + pointer.x * 0.22,
        body.rest.z + body.turn.z,
      )
    })

    // Лицо следит за указателем, моргает и пугается
    face.position.x += (pointer.x * 0.12 - face.position.x) * 0.12
    face.position.y += (pointer.y * 0.07 - face.position.y) * 0.12
    const cross = furious || anger > 0.5
    const scared = !cross && (held === computer || computer.vel.length() > 5)
    if (time > blinkAt + 0.13) blinkAt = time + 2 + Math.random() * 3
    const open = !calm && time > blinkAt ? 0.12 : scared ? 1.25 : cross ? 0.65 : 1
    for (const eye of eyes) eye.scale.y += (open - eye.scale.y) * 0.5
    brows.forEach((brow, i) => {
      brow.visible = cross
      const slope = (i ? 1 : -1) * (furious ? 0.5 : 0.22)
      brow.rotation.z += (slope - brow.rotation.z) * 0.2
    })
    part('smile').visible = !scared && !cross
    part('frown').visible = cross
    part('wow').visible = scared

    if (bubble.value) {
      const x = (computer.pos.x / stage.halfW + 1) * 0.5 * host.clientWidth
      const y = (1 - (computer.pos.y + computer.radius) / halfH) * 0.5 * host.clientHeight
      // На широком экране реплика растёт вправо от компьютера, на телефоне влево
      const w = bubble.value.offsetWidth + 12
      const left = camera.aspect < 0.9 ? Math.max(x, w) : Math.min(x, host.clientWidth - w)
      bubble.value.style.translate = `${left}px ${Math.max(y, 124)}px`
    }
    renderer.render(scene, camera)
  }

  const size = new ResizeObserver(resize)
  size.observe(host)
  const seen = new IntersectionObserver(([entry]) => {
    cancelAnimationFrame(frame)
    last = 0
    visible = entry!.isIntersecting
    if (visible) frame = requestAnimationFrame(loop)
  })
  seen.observe(host)
  signal.addEventListener('abort', () => {
    size.disconnect()
    seen.disconnect()
    scene.traverse(o => (o as Mesh).geometry?.dispose())
  })
}
</script>

<template>
  <div class="layer" aria-hidden="true">
    <img v-if="failed" class="still" src="/img/trio.webp" alt="">
  </div>
  <canvas ref="canvas" class="layer" aria-hidden="true" />
  <div ref="bubble" class="bubble" aria-hidden="true">
    <p :class="{ on: talking }">{{ phrase }}</p>
  </div>
</template>

<style scoped>
.layer { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.still { width: 100%; height: 100%; object-fit: contain; object-position: 50% 20%; padding: 10%; }
.bubble { position: absolute; top: 0; left: 0; width: max-content; max-width: 260px; pointer-events: none; }
.bubble p { translate: -100% -100%; padding: 12px 18px; border-radius: 20px 20px 4px; background: var(--ink); color: #fff; font-size: 17px; font-weight: 500; line-height: 1.3; transform-origin: 100% 100%; scale: 0; transition: scale .3s var(--ease); }
.bubble p.on { scale: 1; }
@media (min-aspect-ratio: 9/10) { .bubble p { translate: 0 -100%; border-radius: 20px 20px 20px 4px; transform-origin: 0 100%; } }
</style>
