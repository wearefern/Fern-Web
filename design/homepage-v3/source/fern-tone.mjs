// Recolours the insight pictures into Fern greens. Greys, whites and blacks stay; every coloured
// pixel moves into the fern-green range, keeping its lightness, so the picture still reads the same.
// Run with the browser-automation runner:  node <browser.mjs> about:blank --script source/fern-tone.mjs
// Reads from public/content, writes to source/assets/fern-tone/content (pages.py lays these over the originals).
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const REPO = path.resolve(HERE, '../../..')
const FILES = [
  'content/articles/optimizing-react-app-for-inp/thumbnail.webp',
  'content/articles/optimizing-react-app-for-inp/web-vitals-addon-hud-overlay.webp',
  'content/articles/optimizing-react-app-for-inp/react-developer-tools-highlight-updates.webp',
  'content/talks/sfi-2024/thumbnail.webp',
  'content/talks/devjs-2023/thumbnail.webp',
  'content/talks/sfi-2023/thumbnail.webp',
]

export default async function run(page) {
  const done = []
  for (const f of FILES) {
    const src = 'data:image/webp;base64,' + fs.readFileSync(path.join(REPO, 'public', f)).toString('base64')
    const out = await page.evaluate(async (src) => {
      const img = new Image(); img.src = src; await img.decode()
      const c = document.createElement('canvas'); c.width = img.naturalWidth; c.height = img.naturalHeight
      const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(img, 0, 0)
      const d = x.getImageData(0, 0, c.width, c.height), p = d.data
      for (let i = 0; i < p.length; i += 4) {
        const r = p[i] / 255, g = p[i + 1] / 255, b = p[i + 2] / 255
        const mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, dd = mx - mn
        if (dd < .06) continue // greys, white, black: untouched
        const s = dd / (1 - Math.abs(2 * l - 1))
        let h = mx === r ? ((g - b) / dd) % 6 : mx === g ? (b - r) / dd + 2 : (r - g) / dd + 4
        h = (h * 60 + 360) % 360
        // every hue folds into 84°..106° (sage to deep fern), order kept; colour softened and deepened
        // so it sits with the site's #30560c / #a8cc86 rather than reading as neon
        const H = 84 + (h / 360) * 22, S = Math.min(.5, s * .5), L = Math.min(.9, .08 + l * .78)
        const C = (1 - Math.abs(2 * L - 1)) * S, X = C * (1 - Math.abs((H / 60) % 2 - 1)), m = L - C / 2
        let rr, gg, bb
        if (H < 120) { rr = X; gg = C; bb = 0 } else { rr = 0; gg = C; bb = X }
        p[i] = (rr + m) * 255; p[i + 1] = (gg + m) * 255; p[i + 2] = (bb + m) * 255
      }
      x.putImageData(d, 0, 0)
      return c.toDataURL('image/webp', .9)
    }, src)
    const dest = path.join(HERE, 'assets', 'fern-tone', f)
    fs.mkdirSync(path.dirname(dest), { recursive: true })
    fs.writeFileSync(dest, Buffer.from(out.split(',')[1], 'base64'))
    done.push(f + ' ' + Math.round(fs.statSync(dest).size / 1024) + ' KB')
  }
  return done
}
