#!/usr/bin/env node
// Generates Google Flow still images (Nano Banana, 0 credit) with uploaded reference images, in the dedicated
// automation Chrome that `be/` drives, and downloads every image of each batch. Reuses be/'s verified Flow
// automation (attachUploadedReferenceImages, typeIntoPromptBox) instead of retyping selectors.
//
//   node --experimental-strip-types flow-stills.mjs --jobs jobs.json --out-dir flow/out [--batch 4] [--aspect 16:9|9:16|1:1]
//                                  [--model "Nano Banana Pro"] [--quality low|medium|high]
//
// jobs.json: [{ "name": "hook_d4c", "refs": ["/abs/panel.png", "/abs/jotaro.png"], "prompt": "..." }, ...]
// refs attach in order, so the prompt can say "image 1", "image 2"... A job whose <name>_0.* already exists is
// skipped, so a failed run can be started again. Output: <out-dir>/<name>_<k>.<ext>, k = 0..batch-1.
// Needs the dedicated Chrome on CHROME_CDP_PORT with a Flow project tab open (https://flow.google.com/project/<uuid>).

import { existsSync, mkdirSync, readdirSync, writeFileSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const REPO = fileURLToPath(new URL("../../../../", import.meta.url));
const { chromium } = await import(pathToFileURL(join(REPO, "be/node_modules/playwright/index.mjs")).href);
const auto = await import(pathToFileURL(join(REPO, "be/src/providers/flow/flow-automation.ts")).href);

const ASPECT_ICON = { "16:9": "crop_16_9", "9:16": "crop_9_16", "1:1": "crop_square" };
// Flow follows the account language, so the quality toggle is matched in both (Thấp/Trung bình/Cao = Low/Medium/High).
const QUALITY_LABEL = { low: /^(Low|Thấp)$/, medium: /^(Medium|Trung bình)$/, high: /^(High|Cao)$/ };
const EXT = { "image/jpeg": "jpg", "image/png": "png", "image/webp": "webp" };

function arg(name, fallback) {
  const i = process.argv.indexOf(`--${name}`);
  return i > 0 ? process.argv[i + 1] : fallback;
}
function fail(message) {
  console.error(`flow-stills: ${message}`);
  process.exit(1);
}

const jobsPath = arg("jobs") ?? fail("--jobs is required");
const outDir = resolve(arg("out-dir") ?? fail("--out-dir is required"));
const batch = Number(arg("batch", "4"));
const aspect = arg("aspect", "16:9");
if (!ASPECT_ICON[aspect]) fail(`--aspect must be 16:9, 9:16 or 1:1, got ${aspect}`);
const modelName = arg("model"); // e.g. "Nano Banana Pro"; omitted = keep the model Flow already has selected
const quality = arg("quality"); // low | medium | high; omitted = keep the current one
if (quality && !QUALITY_LABEL[quality]) fail(`--quality must be low, medium or high, got ${quality}`);
const jobs = JSON.parse(await readFile(jobsPath, "utf8"));
mkdirSync(outDir, { recursive: true });

const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.CHROME_CDP_PORT ?? "9222"}`);
const context = browser.contexts()[0];
const page = context?.pages().find((p) => /flow\.google\.com\/project\//.test(p.url()));
if (!page) fail("no tab is open on a Flow project (https://flow.google.com/project/<uuid>) in the dedicated Chrome");

async function configure() {   // aspect + batch size, toggled on the settings trigger like be/'s configureAspectRatioAndBatch
  const trigger = page.locator("button.settings-trigger-button").first();
  await trigger.click();
  await page.waitForTimeout(800);
  // The first click after a fresh CDP connection often does not open the panel (see flow-video.mjs).
  if ((await page.locator(".cdk-overlay-container .mat-button-toggle-button").count()) === 0) {
    await trigger.click();
    await page.waitForTimeout(900);
  }
  if (modelName) {
    const modelTrigger = page.locator(".cdk-overlay-container button.mat-mdc-menu-trigger").first();
    if (!(await modelTrigger.innerText()).includes(modelName)) {
      await modelTrigger.click();
      await page.locator(".mat-mdc-menu-panel [role=menuitem]", { hasText: modelName }).first().click();
      await page.waitForTimeout(700);
    }
  }
  await page.locator("mat-button-toggle", { hasText: ASPECT_ICON[aspect] }).first().click();
  if (quality) {
    const toggle = page.locator("mat-button-toggle", { hasText: QUALITY_LABEL[quality] }).first();
    // Nano Banana Pro has no quality toggle (verified live 2026-12-02); only 2.1 and 2 Lite do.
    if ((await toggle.count()) > 0) await toggle.click();
    else console.log(`flow.stills.quality.skipped ${quality}: this model has no quality toggle`);
  }
  await page.locator("mat-button-toggle", { hasText: new RegExp(`^x${String(batch)}$`) }).first().click();
  await trigger.click();
}

await auto.ensureAgentModeOff(page);
await auto.closeReferencePickerIfOpen(page);
await configure();

for (const job of jobs) {
  if (readdirSync(outDir).some((f) => f.startsWith(`${job.name}_0.`))) {
    console.log(`skip ${job.name} (already downloaded)`);
    continue;
  }
  for (const ref of job.refs) if (!existsSync(ref)) fail(`${job.name}: missing ref ${ref}`);
  const t0 = Date.now();
  console.log(`flow.stills.job.start ${job.name} refs=${String(job.refs.length)}`);
  await auto.attachUploadedReferenceImages(page, job.refs);
  await auto.typeIntoPromptBox(page, job.prompt);
  // The project grid's tile element differs between layouts (a `flow-image-tile` count timed out live on
  // 2026-11-17 in the masonry grid), so new images are found by src: every decoded image whose src was not on the
  // page before the click is ours. The grid is virtualised, so scroll to the top first (new images land there).
  await page.evaluate(() => document.querySelectorAll("*").forEach((el) => { if (el.scrollTop > 0) el.scrollTop = 0; }));
  const seen = new Set(await page.$$eval("img", (imgs) => imgs.map((i) => i.src)));
  await page.locator("button.generate-icon-button").click();
  const deadline = Date.now() + 240_000;
  let fresh = [];
  while (fresh.length < batch && Date.now() < deadline) {
    await page.waitForTimeout(2000);
    const imgs = await page.$$eval("img", (all) => all.filter((i) => i.complete && i.naturalWidth > 250)
      .map((i) => ({ src: i.src, width: i.naturalWidth, height: i.naturalHeight })));
    fresh = imgs.filter((i) => !seen.has(i.src)).filter((i, n, a) => a.findIndex((j) => j.src === i.src) === n);
  }
  if (fresh.length < batch) console.error(`flow.stills.job.short ${job.name}: ${String(fresh.length)}/${String(batch)} images`);
  for (let k = 0; k < fresh.length; k += 1) {
    try {
      const ref = fresh[k];
      // 9:16 grid thumbnails are served as `=s512-rw` (286x512); `=s0` returns the full 768x1376 PNG (verified live 2026-11-28).
      const res = await context.request.get(ref.src.replace(/=s\d+-rw$/, "=s0"));
      if (!res.ok()) throw new Error(`HTTP ${String(res.status())}`);
      const ext = EXT[res.headers()["content-type"]?.split(";")[0]?.trim()] ?? "jpg";
      writeFileSync(join(outDir, `${job.name}_${String(k)}.${ext}`), await res.body());
      console.log(`flow.stills.image.saved ${job.name}_${String(k)}.${ext}`);
    } catch (error) {
      console.error(`flow.stills.image.error ${job.name}_${String(k)}: ${error instanceof Error ? error.message : String(error)}`);
    }
  }
  console.log(`flow.stills.job.done ${job.name} ${String(Math.round((Date.now() - t0) / 1000))}s`);
}
console.log("flow.stills.done");
process.exit(0);
