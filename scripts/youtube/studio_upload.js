// YouTube Studio のアップロード画面の中で動画・サムネ・タイトル・説明を入れる（2026-12-13）。
// 使い方（Studio のページで）: eval(await (await fetch(この raw URL)).text()); await __prep(base, file, title, desc)
// base: 動画（<file>_bgm.mp4 か <file>.mp4）とサムネ（<file>_cover.jpg）がある raw.githubusercontent の場所
window.__prep = async (base, file, title, desc, video, thumb) => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  for (let i = 0; i < 20 && !document.querySelector('input[type=file]'); i++) await sleep(500);
  const inp = document.querySelector('input[type=file]');
  if (!inp) return 'no input';
  const b = await (await fetch(base + (video || file + '_bgm.mp4'))).blob();
  const dt = new DataTransfer(); dt.items.add(new File([b], file + '.mp4', { type: 'video/mp4' }));
  inp.files = dt.files; inp.dispatchEvent(new Event('change', { bubbles: true }));
  for (let i = 0; i < 30 && !document.querySelector('#title-textarea #textbox'); i++) await sleep(500);
  await sleep(1500);
  const setTB = (sel, text) => { const el = document.querySelector(sel); el.focus(); document.execCommand('selectAll', false, null); document.execCommand('insertText', false, text); el.dispatchEvent(new Event('input', { bubbles: true })); return el.innerText.length; };
  const r1 = setTB('#title-textarea #textbox', title), r2 = setTB('#description-textarea #textbox', desc);
  document.activeElement.blur();
  const tb = await (await fetch(base + (thumb || file + '_cover.jpg'))).blob();
  const dt2 = new DataTransfer(); dt2.items.add(new File([tb], 'thumb.jpg', { type: 'image/jpeg' }));
  const ti = document.querySelector('input#file-loader[accept*=image]'); ti.files = dt2.files; ti.dispatchEvent(new Event('change', { bubbles: true }));
  await sleep(1500);
  document.querySelector('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]')?.click();
  await sleep(500);
  for (let i = 0; i < 3; i++) { document.querySelector('#next-button')?.click(); await sleep(1500); }
  return [b.size, r1, r2, tb.size];
};
'loaded';
