// cards.mjs <film>: renders <film>/cards.json into transparent PNGs (cards/cardN.png, 1000 px wide, auto-shrunk to fit
// above the Topic band) and cards/band.png (1080x1920). Card text keeps the posts' ORIGINAL spelling from threads.com;
// the voice reads the corrected story.txt. Adapted from threads-laychong/cards.mjs (owner-approved look, 2026-11-18).
import { createRequire } from "node:module";
import { mkdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
const require = createRequire("/Users/naniiluja/Developer/projects/flow-ex/be/package.json");
const { chromium } = require("playwright");

const FILM = resolve(process.argv[2]);
const cfg = JSON.parse(readFileSync(`${FILM}/cards.json`, "utf8"));
const OUT = `${FILM}/cards/`;
mkdirSync(OUT, { recursive: true });
const MAX_H = 940; // card top at y=320 (owner 2026-11-25: lower, not at the very top edge); band text starts ~1330

const ICONS = [
  '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
  '<path d="M20 12a8 8 0 1 1-3.3-6.5L20 4l-.6 4A8 8 0 0 1 20 12z"/>',
  '<path d="M7 7h11l-3-3M17 17H6l3 3"/>',
  '<path d="M21 3L10 14M21 3l-7 18-4-7-7-4z"/>',
];
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/\n/g, "<br>");
const hue = (s) => [...s].reduce((a, c) => a + c.charCodeAt(0), 0) % 360;
const row = (c = []) =>
  `<div class="act">${ICONS.map((d, i) => `<span><svg viewBox="0 0 24 24">${d}</svg>${c[i] ?? ""}</span>`).join("")}</div>`;
const chat = (lines) => `<div class="chat">${lines.map((l) =>
  `<div class="b ${l.me ? "me" : "you"}">${esc(l.t)}</div>`).join("")}</div>`;
const item = (p) => `
  <div class="item">
    <div class="av" style="background:hsl(${hue(p.user)},45%,62%)">${p.user.replace(/^[._]+/, "")[0].toUpperCase()}</div>
    <div class="body">
      <div class="head"><b>${p.user}</b>${p.author ? '<span class="tag">Tác giả</span>' : ""}<span class="t">${p.date}</span></div>
      <div class="txt">${esc(p.text)}</div>
      ${p.img ? `<img class="pi" src="data:image/png;base64,${readFileSync(`${FILM}/${p.img}`).toString("base64")}">` : ""}
      ${p.chat ? chat(p.chat) : ""}
      ${row(p.counts)}
    </div>
  </div>`;

const CSS = (fs) => `
  @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;800&family=Dancing+Script:wght@700&display=swap');
  *{box-sizing:border-box;margin:0} body{background:transparent;font-family:'Be Vietnam Pro',sans-serif}
  .card{width:1000px;background:#fff;border-radius:22px;padding:34px 36px 26px;box-shadow:0 8px 30px rgba(0,0,0,.25)}
  .item{display:flex;gap:22px;position:relative} .item+.item{margin-top:26px}
  .av{flex:0 0 68px;height:68px;border-radius:50%;color:#fff;font:800 32px/68px 'Be Vietnam Pro';text-align:center}
  .body{flex:1;min-width:0}
  .head{font-size:29px;color:#000;display:flex;gap:14px;align-items:baseline} .tag{color:#888;font-size:24px} .t{color:#999;font-size:26px}
  .txt{font-size:${fs}px;line-height:1.42;color:#111;margin-top:6px;overflow-wrap:anywhere}
  .act{display:flex;gap:44px;margin-top:18px;color:#444;font-size:25px}
  .act span{display:flex;align-items:center;gap:9px}
  .act svg{width:30px;height:30px;fill:none;stroke:#444;stroke-width:1.9;stroke-linejoin:round;stroke-linecap:round}
  .thread .item:first-child::after{content:"";position:absolute;left:33px;top:80px;bottom:-16px;width:3px;background:#ddd}
  .pi{display:block;max-width:100%;max-height:${Math.round(fs*20)}px;border-radius:14px;margin-top:14px;border:1px solid #e5e5e5}
  .chat{background:#000;border-radius:18px;padding:22px;margin-top:14px;display:flex;flex-direction:column;gap:10px}
  .b{max-width:80%;padding:10px 18px;border-radius:22px;font-size:${fs - 3}px;line-height:1.3}
  .me{align-self:flex-end;background:#3a6df0;color:#fff} .you{align-self:flex-start;background:#3a3a3c;color:#fff}
`;

// Band v2 (owner 2026-11-23: blue band + green text hurt the eyes; add the channel name "Phường Sợi Chỉ").
// A warm dark fade (no hard-edged plate), a terracotta stitched thread with a needle, channel name in script,
// topic in cream. Colours stay warm/neutral so they sit with any of the five background themes.
const BAND = `
  <div style="position:absolute;left:0;top:1080px;width:1080px;height:840px;
    background:linear-gradient(180deg,rgba(30,22,18,0) 0,rgba(30,22,18,.62) 170px,rgba(30,22,18,.82) 100%)">
    <svg width="1080" height="160" style="position:absolute;top:160px;left:0">
      <path d="M60 62 C 150 30, 250 92, 335 50" stroke="#e8836b" stroke-width="5" fill="none" stroke-dasharray="16 11" stroke-linecap="round"/>
      <path d="M745 50 C 830 92, 930 30, 1010 56" stroke="#e8836b" stroke-width="5" fill="none" stroke-dasharray="16 11" stroke-linecap="round"/>
      <g transform="translate(1008 56) rotate(-20)"><path d="M0 -4 L58 0 L0 4 Z" fill="#f4e6d4"/><ellipse cx="9" cy="0" rx="5" ry="1.6" fill="#2a1f1a"/></g>
    </svg>
    <div style="position:absolute;top:178px;left:0;right:0;text-align:center;font:700 60px/1 'Dancing Script',cursive;
      color:#f4c9a8;text-shadow:0 2px 6px rgba(0,0,0,.45)">Phường Sợi Chỉ</div>
    <div style="position:absolute;top:300px;left:70px;right:70px;text-align:center;font:800 58px/1.3 'Be Vietnam Pro',sans-serif;
      color:#fbf3e8;text-shadow:0 3px 10px rgba(0,0,0,.55);letter-spacing:-.5px;text-wrap:balance">${esc(cfg.topic.replace(/^Topic:\s*/, ""))}</div>
    <div style="position:absolute;top:268px;left:0;right:0;text-align:center;font:600 26px/1 'Be Vietnam Pro',sans-serif;
      color:#e8836b;letter-spacing:6px">TOPIC</div>
  </div>`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 2400 } });
for (const [i, c] of cfg.cards.entries()) {
  const inner = c.posts.length > 1 ? `<div class="thread">${c.posts.map(item).join("")}</div>` : item(c.posts[0]);
  let fs = 31, h = 0;
  for (; fs >= 22; fs--) {
    await page.setContent(`<style>${CSS(fs)}</style><div class="card" id="c">${inner}</div>`, { waitUntil: "networkidle" });
    h = await page.locator("#c").evaluate((e) => e.offsetHeight);
    if (h <= MAX_H) break;
  }
  await page.locator("#c").screenshot({ path: `${OUT}card${i}.png`, omitBackground: true });
  console.log(`card${i} font ${fs} height ${h}${h > MAX_H ? " TOO TALL" : ""}`);
}
await page.setViewportSize({ width: 1080, height: 1920 });
await page.setContent(`<style>${CSS(31)}</style>${BAND}`, { waitUntil: "networkidle" });
await page.screenshot({ path: `${OUT}band.png`, omitBackground: true });
await browser.close();
