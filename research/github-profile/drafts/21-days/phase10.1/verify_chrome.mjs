// Verify all 9 acts in real headless Chrome (light/dark, desktop/mobile),
// capture full-page GitHub profile previews, 9-act contact frames, hero shells,
// and exact 30 fps canvas frames for Acts 1-3 so full 39.9s hero previews can be rendered.
import { spawn } from 'node:child_process';
import { mkdtemp, writeFile, rm, mkdir } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const phaseDir = path.dirname(fileURLToPath(import.meta.url));
const root = path.dirname(phaseDir);
const outFrames = path.join(phaseDir, 'tmp-chrome');
await mkdir(outFrames, { recursive: true });

const profile = await mkdtemp(path.join(tmpdir(), 'profile-21-days-p10-'));
const browser = spawn(process.env.PROFILE_CHROME || '/opt/google/chrome/chrome', [
  '--headless', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
  '--allow-file-access-from-files',
  '--disable-background-networking', '--disable-component-update', '--disable-sync',
  '--disable-extensions', '--metrics-recording-only', '--disable-crash-reporter',
  '--host-resolver-rules=MAP * ~NOTFOUND', '--remote-debugging-pipe',
  `--user-data-dir=${profile}`, 'about:blank',
], { stdio: ['ignore', 'ignore', 'pipe', 'pipe', 'pipe'] });

let stderr = '', buffer = '', sequence = 0;
browser.stderr.on('data', chunk => { stderr = (stderr + chunk).slice(-6000); });
const pending = new Map();
const consoleErrors = [];

for (const pipe of [browser.stdio[3], browser.stdio[4]]) pipe.on('error', () => {});
browser.stdio[4].on('data', chunk => {
  buffer += chunk.toString();
  let index;
  while ((index = buffer.indexOf('\0')) >= 0) {
    const part = buffer.slice(0, index);
    buffer = buffer.slice(index + 1);
    if (!part) continue;
    const message = JSON.parse(part);
    if (message.method === 'Runtime.exceptionThrown') {
      consoleErrors.push(JSON.stringify(message.params));
    } else if (message.method === 'Console.messageAdded' && message.params?.message?.level === 'error') {
      consoleErrors.push(message.params.message.text);
    }
    const request = pending.get(message.id);
    if (request) {
      clearTimeout(request.timer);
      pending.delete(message.id);
      if (message.error) request.reject(new Error(JSON.stringify(message.error)));
      else request.resolve(message.result);
    }
  }
});
browser.on('exit', code => {
  for (const { reject, timer } of pending.values()) {
    clearTimeout(timer);
    reject(new Error(`Browser exited ${code}: ${stderr}`));
  }
  pending.clear();
});

function send(method, params = {}, sessionId) {
  return new Promise((resolve, reject) => {
    const id = ++sequence;
    const timer = setTimeout(() => {
      pending.delete(id);
      reject(new Error(`CDP timeout: ${method}; ${stderr}`));
    }, 30000);
    pending.set(id, { resolve, reject, timer });
    browser.stdio[3].write(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }) + '\0');
  });
}

let session;
async function evaluate(expression) {
  const result = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true }, session);
  if (result.exceptionDetails) throw new Error(JSON.stringify(result.exceptionDetails));
  return result.result.value;
}

async function navigate(file, width, theme, height = 1400) {
  await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: false }, session);
  await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: theme }] }, session);
  const response = await send('Page.navigate', { url: pathToFileURL(file).href }, session);
  if (response.errorText) throw new Error(response.errorText);
  for (let i = 0; i < 80; i++) {
    if (await evaluate(`document.readyState === 'complete' && Boolean(window.__storyPlayer)`)) break;
    await new Promise(resolve => setTimeout(resolve, 50));
  }
  await evaluate(`(async()=>{
    await document.fonts.ready;
    await window.__storyPlayer.allReady;
    await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));
    return true;
  })()`);
}

async function screenshot(file, clip) {
  const params = { format: 'png', captureBeyondViewport: true };
  if (clip) params.clip = { ...clip, scale: 1 };
  const result = await send('Page.captureScreenshot', params, session);
  await writeFile(file, Buffer.from(result.data, 'base64'));
}

async function dumpCanvas(file) {
  const dataUrl = await evaluate(`document.getElementById('reading-stage').toDataURL('image/png')`);
  const base64 = dataUrl.slice(dataUrl.indexOf(',') + 1);
  await writeFile(file, Buffer.from(base64, 'base64'));
}

try {
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
  ({ sessionId: session } = await send('Target.attachToTarget', { targetId, flatten: true }));
  await send('Page.enable', {}, session);
  await send('Runtime.enable', {}, session);
  await send('Console.enable', {}, session);
  await send('Network.enable', {}, session);
  await send('Network.setBlockedURLs', { urls: ['http://*', 'https://*'] }, session);

  const meta = { shells: {}, verifiedActs: [] };

  // 1. Capture full-page screenshots AND clean hero shells (light/dark x desktop/mobile).
  for (const theme of ['light', 'dark']) {
    for (const mobile of [false, true]) {
      const label = `${mobile ? 'mobile' : 'desktop'}-${theme}`;
      const width = mobile ? 520 : 1440;
      await navigate(path.join(root, `preview-${theme}.html`), width, theme, 1600);
      const state = await evaluate(`({
        duration: window.__storyPlayer.duration,
        starts: window.__storyPlayer.starts,
        ready: window.__storyPlayer.readyState,
        failed: window.__storyPlayer.failedState,
      })`);
      if (!state.ready.every(Boolean) || state.failed.some(Boolean)) {
        throw new Error(`Not all 9 acts ready on ${label}: ${JSON.stringify(state)}`);
      }
      // Show Act 9 happy finale on the full-page profile screenshot (or Act 1 on light/Act 8 on dark? Keep Act 1 t=0 for clean comparison!)
      await evaluate(`window.__storyPlayer.seekTo(0); true;`);
      const fullH = await evaluate(`Math.ceil(document.documentElement.scrollHeight)`);
      await screenshot(path.join(phaseDir, `profile-${label}.png`), { x: 0, y: 0, width, height: fullH });

      // Hide controls & credit to capture clean GitHub-README-style hero shell + exact canvas rect.
      await evaluate(`(()=>{
        const style = document.createElement('style');
        style.textContent = '.story-controls,.story-status,.story-credit{display:none!important}.story-hero{border:0!important;margin:0!important;padding-bottom:0!important}';
        document.head.append(style);
        return true;
      })()`);
      const layout = await evaluate(`(()=>{
        const hero = document.querySelector('.story-hero').getBoundingClientRect();
        const stage = document.querySelector('.story-picture').getBoundingClientRect();
        return {
          hero: { x: hero.x, y: hero.y, width: hero.width, height: hero.height },
          stage: { x: stage.x - hero.x, y: stage.y - hero.y, width: stage.width, height: stage.height },
        };
      })()`);
      await screenshot(path.join(outFrames, `shell-${label}.png`), layout.hero);
      meta.shells[label] = layout;
    }
  }

  // 2. On desktop-light, verify all 9 acts live in DOM at their signature peak moments
  //    AND dump exact 30fps canvas frames for Acts 1-3 (0.00-10.30s = 309 frames).
  await navigate(path.join(root, 'preview-light.html'), 1440, 'light', 1400);
  const peakTimes = [
    [1, 1.50], [2, 4.70], [3, 8.20], [4, 12.40], [5, 17.50],
    [6, 21.80], [7, 25.60], [8, 30.70], [9, 38.00],
  ];
  for (const [act, t] of peakTimes) {
    await evaluate(`window.__storyPlayer.seekTo(${t}); true;`);
    const info = await evaluate(`({
      pos: document.getElementById('story-position').textContent,
      title: document.getElementById('story-title').textContent,
      status: document.getElementById('story-status').textContent,
      canvasHidden: document.getElementById('reading-stage').hidden,
      svgHidden: document.getElementById('story-art').hidden,
    })`);
    if (info.canvasHidden || !info.svgHidden || info.pos !== `${act} / 9`) {
      throw new Error(`Act ${act} DOM check failed: ${JSON.stringify(info)}`);
    }
    meta.verifiedActs.push({ act, t, ...info });
    await dumpCanvas(path.join(outFrames, `peak-act${act}.png`));
  }

  // Also dump exact 30fps frames for Acts 1-3 (frames 0..308 = 0.000..10.267s)
  const act1to3Dir = path.join(outFrames, 'acts1to3');
  await mkdir(act1to3Dir, { recursive: true });
  const fps = 30;
  const total1to3 = Math.round(10.3 * fps); // 309 frames
  for (let f = 0; f < total1to3; f++) {
    const t = f / fps;
    await evaluate(`window.__storyPlayer.seekTo(${t}); true;`);
    await dumpCanvas(path.join(act1to3Dir, `${String(f).padStart(4, '0')}.png`));
  }

  if (consoleErrors.length) {
    throw new Error(`Console errors detected:\n${consoleErrors.join('\n')}`);
  }
  await writeFile(path.join(outFrames, 'meta.json'), JSON.stringify(meta, null, 2));
  console.log(`Chrome verified all 9 acts cleanly (0 console errors), dumped ${total1to3} frames for Acts 1-3 and 4 profile screenshots.`);
} finally {
  const closed = browser.exitCode === null && browser.signalCode === null
    ? new Promise(resolve => browser.once('exit', resolve))
    : Promise.resolve();
  if (browser.exitCode === null && browser.signalCode === null) {
    try { await send('Browser.close'); } catch { browser.kill(); }
  }
  await closed;
  await rm(profile, { recursive: true, force: true, maxRetries: 3, retryDelay: 100 });
}
