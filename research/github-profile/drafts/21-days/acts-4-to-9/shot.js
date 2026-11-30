'use strict';

window.createAtlasActShot = function (canvas, assetBase, actNumber) {
  const registry = window.ACTS_4_TO_9_ATLASES || {};
  const meta = registry[String(actNumber)];
  if (!meta) {
    return {
      draw() {},
      ready: Promise.reject(new Error('Missing atlas metadata for act ' + actNumber)),
      frameIndex() { return 0; },
      duration: 0,
      get loaded() { return false; },
    };
  }

  const {width, height, columns, fps, frames, duration, frameTiles, file} = meta;
  const ctx = canvas.getContext('2d');
  const atlas = new Image();
  let loaded = false;

  const ready = new Promise((resolve, reject) => {
    atlas.onload = () => {
      if (atlas.decode) {
        atlas.decode().then(() => { loaded = true; resolve(); }).catch(() => { loaded = true; resolve(); });
      } else {
        loaded = true;
        resolve();
      }
    };
    atlas.onerror = () => reject(new Error('Act ' + actNumber + ' atlas failed to load: ' + file));
    atlas.src = assetBase + file;
  });

  function frameIndex(localTime) {
    const t = Math.max(0, Math.min(duration, Number.isFinite(localTime) ? localTime : 0));
    return Math.min(frames - 1, Math.floor(t * fps + 1e-8));
  }

  function draw(localTime) {
    if (!loaded) return;
    const tile = frameTiles[frameIndex(localTime)];
    const sx = (tile % columns) * width;
    const sy = Math.floor(tile / columns) * height;
    ctx.drawImage(atlas, sx, sy, width, height, 0, 0, canvas.width, canvas.height);
  }

  return {
    draw,
    ready,
    frameIndex,
    duration,
    get loaded() { return loaded; },
  };
};
