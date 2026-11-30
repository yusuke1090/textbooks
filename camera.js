// 📷 カメラ: PC のカメラの映像を出して、「撮る」で ~/ダウンロード に camera-日時.jpg を保存する。
// 撮った写真を Claude（Claude Code）に見てもらうためのもの。写真がとどかないスマホではボタンを出さない。
// 映像を押すとそこを大きくして、ピントが合っているかを確かめられる（もう一度押すと戻る）。
(() => {
  "use strict";
  const md = navigator.mediaDevices;
  if (!md || !md.getUserMedia || !matchMedia("(pointer: fine)").matches) return;
  const KEY = "textbooks-cam";   // 選んだカメラ（この PC だけ。同期しない）

  const css = document.createElement("style");
  css.textContent = `
.cam [hidden] { display: none !important; }
.cam { position: fixed; inset: 0; z-index: 34; display: flex; flex-direction: column; background: #000; color: #eee; outline: none; }
.cam-view { position: relative; flex: 1; min-height: 0; overflow: hidden; cursor: zoom-in; }
.cam-view.z { cursor: zoom-out; }
.cam-view video { width: 100%; height: 100%; object-fit: contain; transition: transform .15s; }
.cam-flash { position: absolute; inset: 0; background: #fff; opacity: 0; pointer-events: none; transition: opacity .35s; }
.cam-flash.on { opacity: .8; transition: none; }
.cam-msg { position: absolute; left: 50%; top: 14px; transform: translateX(-50%); max-width: calc(100% - 32px); padding: 7px 16px; border-radius: 10px; background: rgba(0,0,0,.7); font-size: 14px; }
.cam-msg:empty { display: none; }
.cam-bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 10px; padding: 12px 16px; background: #111; }
.cam-bar button, .cam-bar select { font: inherit; font-size: 14px; padding: 8px 16px; color: #111; background: #fff; border: 0; border-radius: 999px; cursor: pointer; }
.cam-bar button[aria-pressed="true"] { background: #a5d6a7; }
.cam-bar .cam-shot { padding: 10px 28px; font-size: 16px; font-weight: 700; color: #fff; background: var(--accent, #2e7d32); }
.cam-bar .cam-shot:disabled { opacity: .4; cursor: default; }
.cam-focus { display: flex; align-items: center; gap: 6px; font-size: 13px; }
.cam-focus input { width: 160px; }
.cam-res { font-size: 12px; color: #999; }
`;
  document.head.appendChild(css);

  let el = null, stream = null, zoomed = false;
  const q = (s) => el.querySelector(s);
  const pad = (n) => String(n).padStart(2, "0");
  const stamp = (d = new Date()) => `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}`;
  let msgTimer = 0;
  function say(t, ms = 0) {
    q(".cam-msg").textContent = t;
    clearTimeout(msgTimer);
    if (ms) msgTimer = setTimeout(() => el && (q(".cam-msg").textContent = ""), ms);
  }

  function stop() { if (stream) stream.getTracks().forEach((t) => t.stop()); stream = null; }
  async function start(id) {
    stop();
    q(".cam-shot").disabled = true;
    const v = { width: { ideal: 1920 }, height: { ideal: 1080 } };
    if (id) v.deviceId = { exact: id };
    try {
      stream = await md.getUserMedia({ video: v, audio: false });
    } catch (e) {
      if (id) { localStorage.removeItem(KEY); return start(""); }   // 前に選んだカメラがないときは、ふつうのカメラで
      say({ NotAllowedError: "カメラが許可されていません（アドレスバーの左のアイコンから許可してください）",
            NotFoundError: "カメラが見つかりません",
            NotReadableError: "カメラをほかのアプリが使っています" }[e.name] || `カメラを開けませんでした（${e.name}）`);
      return;
    }
    if (!el) return stop();   // 開くあいだに閉じた
    const video = q("video");
    video.srcObject = stream;
    await video.play().catch(() => {});
    q(".cam-shot").disabled = false;
    const track = stream.getVideoTracks()[0], s = track.getSettings();
    q(".cam-res").textContent = s.width ? `${s.width}×${s.height}` : "";
    // カメラを2つ以上つないでいれば、選べるようにする
    const cams = (await md.enumerateDevices()).filter((d) => d.kind === "videoinput");
    const sel = q(".cam-dev");
    sel.hidden = cams.length < 2;
    sel.innerHTML = cams.map((d, i) => `<option value="${d.deviceId}">${(d.label || `カメラ ${i + 1}`).replace(/[<&]/g, "")}</option>`).join("");
    sel.value = s.deviceId || "";
    focusUi(track);
  }
  // ピントの調整（カメラが手動のピントに対応しているときだけ出す）
  function focusUi(track) {
    const box = q(".cam-focus"), cap = (track.getCapabilities && track.getCapabilities()) || {};
    box.hidden = !cap.focusDistance;
    if (box.hidden) return;
    const r = q(".cam-focus input"), auto = q(".cam-af"), fd = cap.focusDistance;
    Object.assign(r, { min: fd.min, max: fd.max, step: fd.step || (fd.max - fd.min) / 100 });
    r.value = track.getSettings().focusDistance ?? fd.min;
    const hasAuto = (cap.focusMode || []).includes("continuous");
    auto.hidden = !hasAuto;
    const set = (a) => track.applyConstraints({ advanced: [a] }).catch(() => {});
    r.oninput = () => { auto.setAttribute("aria-pressed", "false"); set({ focusMode: "manual", focusDistance: +r.value }); };
    auto.onclick = () => { auto.setAttribute("aria-pressed", "true"); set({ focusMode: "continuous" }); };
    auto.setAttribute("aria-pressed", String(hasAuto && track.getSettings().focusMode === "continuous"));
  }

  // 映像を押したところを大きくする（動かすと拡大する場所も動く）
  function zoomAt(e) {
    const view = q(".cam-view"), video = q("video"), r = view.getBoundingClientRect();
    if (!e) { video.style.transformOrigin = "50% 50%"; }
    else video.style.transformOrigin = `${((e.clientX - r.left) / r.width * 100).toFixed(1)}% ${((e.clientY - r.top) / r.height * 100).toFixed(1)}%`;
    // 画面の1点 = カメラの1画素 くらいまで（少なくとも2倍）
    const k = Math.max(2, video.videoWidth ? Math.min(video.videoWidth / r.width, video.videoHeight / r.height) * 1.5 : 2);
    video.style.transform = zoomed ? `scale(${k.toFixed(2)})` : "";
    view.classList.toggle("z", zoomed);
    q(".cam-zoom").setAttribute("aria-pressed", String(zoomed));
  }

  function shot() {
    const video = q("video");
    if (!stream || !video.videoWidth) return;
    const c = document.createElement("canvas");
    c.width = video.videoWidth; c.height = video.videoHeight;
    c.getContext("2d").drawImage(video, 0, 0);
    const f = q(".cam-flash");
    f.classList.add("on"); requestAnimationFrame(() => requestAnimationFrame(() => f.classList.remove("on")));
    c.toBlob((b) => {
      const name = `camera-${stamp()}.jpg`, a = document.createElement("a");
      a.href = URL.createObjectURL(b); a.download = name;
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 10000);
      say(`保存しました: ダウンロード/${name}`, 5000);
    }, "image/jpeg", 0.92);
  }

  function close() {
    stop();
    removeEventListener("keydown", onKey, true);
    if (el) el.remove();
    el = null;
    document.body.style.overflow = "";
  }
  function onKey(e) {
    if (e.key === "Escape") { e.stopPropagation(); return close(); }
    if (e.target.closest && e.target.closest("button, select, input")) return;   // ボタンの上の Space・Enter はボタンにまかせる
    if (e.key === " " || e.key === "Enter") { e.preventDefault(); e.stopPropagation(); shot(); }
  }
  function open() {
    if (el) return;
    zoomed = false;
    el = document.createElement("div");
    el.className = "cam"; el.tabIndex = -1;
    el.setAttribute("role", "dialog"); el.setAttribute("aria-label", "カメラ");
    el.innerHTML = `<div class="cam-view" title="押すと拡大（ピントの確認）"><video playsinline muted></video><div class="cam-flash"></div><p class="cam-msg">カメラを開いています…</p></div>`
      + `<div class="cam-bar"><select class="cam-dev" hidden aria-label="カメラを選ぶ"></select>`
      + `<label class="cam-focus" hidden>ピント <input type="range"><button type="button" class="cam-af" hidden aria-pressed="false">自動</button></label>`
      + `<button type="button" class="cam-zoom" aria-pressed="false">🔍 拡大</button>`
      + `<button type="button" class="cam-shot" disabled>📸 撮る</button>`
      + `<button type="button" class="cam-x">✕ 閉じる</button><span class="cam-res"></span></div>`;
    document.body.appendChild(el);
    document.body.style.overflow = "hidden";
    el.focus();
    addEventListener("keydown", onKey, true);
    q(".cam-x").onclick = close;
    q(".cam-shot").onclick = shot;
    q(".cam-zoom").onclick = () => { zoomed = !zoomed; zoomAt(null); };
    q(".cam-view").onclick = (e) => { zoomed = !zoomed; zoomAt(e); };
    q(".cam-view").onpointermove = (e) => { if (zoomed) zoomAt(e); };
    q(".cam-dev").onchange = (e) => { localStorage.setItem(KEY, e.target.value); start(e.target.value); };
    q("video").onloadedmetadata = () => say("");
    start(localStorage.getItem(KEY) || "");
  }

  function init() {
    document.querySelectorAll(".cam-open").forEach((b) => { b.hidden = false; b.addEventListener("click", open); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
