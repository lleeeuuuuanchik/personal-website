/** Звуки собираются на лету через Web Audio, файлов нет. Молчат, пока их не включат кнопкой в шапке */
let ctx: AudioContext | undefined
let noise: AudioBuffer | undefined
let enabled = false
let lastKnock = 0

export function setSound(on: boolean) {
  enabled = on
  if (!on) return
  // Браузер разрешает звук только после действия человека, поэтому контекст создаётся здесь
  ctx ??= new AudioContext()
  void ctx.resume()
}

function burst(at: number, length: number, volume: number, frequency: number, out: AudioNode) {
  if (!noise) {
    noise = ctx!.createBuffer(1, ctx!.sampleRate * 0.1, ctx!.sampleRate)
    const data = noise.getChannelData(0)
    for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1
  }
  const source = new AudioBufferSourceNode(ctx!, { buffer: noise })
  const filter = new BiquadFilterNode(ctx!, { type: 'bandpass', frequency, Q: 1.2 })
  const gain = new GainNode(ctx!, { gain: volume })
  gain.gain.exponentialRampToValueAtTime(0.0001, at + length)
  source.connect(filter).connect(gain).connect(out)
  source.start(at, 0, length)
}

function tone(at: number, length: number, volume: number, from: number, to: number, out: AudioNode) {
  const osc = new OscillatorNode(ctx!, { type: 'triangle', frequency: from })
  osc.frequency.exponentialRampToValueAtTime(to, at + length)
  const gain = new GainNode(ctx!, { gain: volume })
  gain.gain.exponentialRampToValueAtTime(0.0001, at + length)
  osc.connect(gain).connect(out)
  osc.start(at)
  osc.stop(at + length)
}

/** Клавиша: щелчок вниз и потише обратно */
export function clack() {
  if (!enabled || !ctx) return
  const now = ctx.currentTime
  burst(now, 0.03, 0.5, 2600, ctx.destination)
  tone(now, 0.07, 0.3, 210, 90, ctx.destination)
  burst(now + 0.09, 0.02, 0.22, 3600, ctx.destination)
}

/** Удар игрушки: force от 0 до 1, side от -1 (слева) до 1 (справа) */
export function knock(force: number, side: number) {
  if (!enabled || !ctx || ctx.currentTime - lastKnock < 0.035) return
  const now = lastKnock = ctx.currentTime
  const volume = 0.05 + 0.25 * Math.min(force, 1)
  const pan = new StereoPannerNode(ctx, { pan: Math.min(Math.max(side, -1), 1) * 0.7 })
  pan.connect(ctx.destination)
  const pitch = 170 + Math.random() * 260
  tone(now, 0.09, volume, pitch * 1.5, pitch, pan)
  burst(now, 0.02, volume * 0.6, 1500 + pitch * 2, pan)
}
