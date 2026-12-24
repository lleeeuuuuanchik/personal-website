import {
  DirectionalLight, HemisphereLight, MeshStandardMaterial, PerspectiveCamera, Scene, WebGLRenderer,
  type Mesh,
} from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'

const DISTANCE = 20
const FOV = 28

/** Даёт браузеру отрисовать кадр и обработать касания между тяжёлыми шагами */
export const breathe = () => new Promise(resolve => setTimeout(resolve, 16))

/** Сцена, камера и свет, общие для первого экрана и футера. Плоскость z = 0 совпадает с экраном. */
export function createStage(canvas: HTMLCanvasElement, maxRatio: number) {
  const renderer = new WebGLRenderer({ canvas, alpha: true, antialias: true })
  const scene = new Scene()
  // Свет без карты окружения: её подготовка на телефоне занимает больше секунды
  const key = new DirectionalLight(0xffffff, 2.4)
  key.position.set(-4, 6, 8)
  const rim = new DirectionalLight(0xffffff, 0.9)
  rim.position.set(7, 3, 2)
  scene.add(key, rim, new HemisphereLight(0xffffff, 0xb9b4c8, 1.7))

  const camera = new PerspectiveCamera(FOV, 1, 0.1, 100)
  camera.position.z = DISTANCE
  const stage = {
    renderer,
    scene,
    camera,
    /** Половина видимой высоты и ширины в единицах сцены */
    halfH: Math.tan((FOV * Math.PI) / 360) * DISTANCE,
    halfW: 1,
    resize(width: number, height: number) {
      renderer.setPixelRatio(Math.min(devicePixelRatio, maxRatio))
      renderer.setSize(width, height, false)
      camera.aspect = width / height
      camera.updateProjectionMatrix()
      stage.halfW = stage.halfH * camera.aspect
    },
  }
  return stage
}

export async function loadModels(url: string) {
  const { scene } = await new GLTFLoader().loadAsync(url)
  // Один вид материала на всё: видеокарта собирает один шейдер вместо нескольких
  const plain = new Map<unknown, MeshStandardMaterial>()
  scene.traverse((node) => {
    const mesh = node as Mesh
    if (!mesh.isMesh) return
    const source = mesh.material as MeshStandardMaterial
    if (!plain.has(source)) {
      plain.set(source, new MeshStandardMaterial({ color: source.color, roughness: source.roughness }))
    }
    mesh.material = plain.get(source)!
  })
  return scene
}
