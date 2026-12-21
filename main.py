from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from pathlib import Path
import json
import os

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "marvel_db.json"


def load_marvel_db() -> dict:
    if DB_PATH.exists():
        return json.loads(DB_PATH.read_text(encoding="utf-8"))
    return {
        "tiers": {
            "10": "Civilian",
            "15": "Street Hero",
            "30": "Avenger",
            "60": "Cosmic",
            "85": "Omega",
            "100": "ONE ABOVE ALL",
        },
        "entries": [],
    }


@app.get("/api/db")
def get_db():
    return JSONResponse(content=load_marvel_db())


@app.get("/", response_class=HTMLResponse)
def index():
    return HTMLResponse(content=GAME_HTML)


GAME_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MAVELLION</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background: radial-gradient(circle at top, #28121c 0%, #090d16 62%);
      color: #f8fafc;
      min-height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 16px 12px;
    }
    .app {
      width: 100%;
      max-width: 820px;
      background: rgba(13, 21, 38, 0.95);
      border: 1px solid rgba(248, 113, 113, 0.25);
      border-radius: 22px;
      padding: 20px;
      box-shadow: 0 25px 65px rgba(0, 0, 0, 0.65);
    }
    .top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 14px;
      padding-bottom: 12px;
      border-bottom: 1px solid rgba(148, 163, 184, 0.16);
    }
    .brand {
      font-size: 1.65rem;
      font-weight: 900;
      letter-spacing: 0.14em;
      color: #ef4444;
    }
    .brand span { color: #facc15; }
    .icon-btn {
      background: #080e1a;
      color: #e2e8f0;
      border: 1px solid rgba(148, 163, 184, 0.3);
      border-radius: 999px;
      padding: 6px 12px;
      font-size: 0.8rem;
      font-weight: 700;
      cursor: pointer;
    }
    .icon-btn:hover { border-color: #facc15; }

    .lobby-box {
      background: rgba(8, 14, 26, 0.88);
      border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 18px;
      padding: 28px 22px;
      text-align: center;
    }
    .lobby-box h1 { font-size: 1.75rem; margin-bottom: 8px; }
    .lobby-sub {
      color: #cbd5e1;
      font-size: 0.94rem;
      max-width: 560px;
      margin: 0 auto 20px;
      line-height: 1.5;
    }
    .locked-note {
      color: #fbbf24;
      font-weight: 700;
      margin-top: 12px;
      font-size: 0.9rem;
    }

    .game-arena {
      display: flex;
      flex-direction: column;
      gap: 14px;
      min-height: 76vh;
    }
    .flight-half {
      flex: 1;
      min-height: 38vh;
      background: #050912;
      border: 1px solid rgba(148, 163, 184, 0.22);
      border-radius: 18px;
      overflow: hidden;
      position: relative;
    }
    #ironCanvas {
      width: 100%;
      height: 100%;
      min-height: 260px;
      display: block;
    }
    .question-half {
      background: rgba(8, 14, 26, 0.92);
      border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 18px;
      padding: 22px;
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 12px;
    }
    .q-counter {
      font-size: 0.86rem;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: #facc15;
      font-weight: 800;
    }
    .q-text {
      font-size: 1.25rem;
      font-weight: 800;
      line-height: 1.35;
    }
    .input-group {
      display: flex;
      gap: 10px;
      margin-top: 4px;
    }
    @media (max-width: 540px) {
      .input-group { flex-direction: column; }
    }
    input {
      flex: 1;
      background: #050912;
      color: #f8fafc;
      border: 1px solid rgba(148, 163, 184, 0.35);
      border-radius: 12px;
      padding: 13px 15px;
      font-size: 1rem;
      outline: none;
    }
    input:focus {
      border-color: #facc15;
      box-shadow: 0 0 0 3px rgba(250, 204, 21, 0.2);
    }
    .btn {
      border: none;
      border-radius: 12px;
      padding: 13px 20px;
      font-weight: 800;
      font-size: 0.95rem;
      cursor: pointer;
    }
    .btn.gold {
      background: #eab308;
      color: #090d16;
    }
    .btn.gold:hover { background: #ca8a04; }
    .btn.gold:disabled {
      opacity: 0.45;
      cursor: not-allowed;
    }
    .status-line {
      min-height: 22px;
      font-size: 0.92rem;
      font-weight: 700;
    }
    .ok { color: #4ade80; }
    .omega-txt { color: #38bdf8; font-weight: 900; }
    .oaa-txt { color: #e879f9; font-weight: 900; }
    .bad { color: #f87171; }
    .warn { color: #fbbf24; }

    .summary-box { padding: 10px 4px; }
    .summary-head { text-align: center; margin-bottom: 16px; }
    .summary-head h2 { font-size: 1.6rem; margin-bottom: 6px; }
    .summary-head p { color: #cbd5e1; margin-bottom: 14px; }
    .history-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
      max-height: 320px;
      overflow-y: auto;
    }
    .hist-item {
      background: #080e1a;
      border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 12px;
      padding: 10px 14px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      font-size: 0.88rem;
    }
    .hist-q { color: #94a3b8; font-size: 0.78rem; }
    .hidden { display: none !important; }
  </style>
</head>
<body>
  <div class="app">
    <div class="top">
      <div class="brand">MARV<span>ELLION</span></div>
      <div style="display:flex;gap:8px;align-items:center;">
        <button id="btnLobby" class="icon-btn" type="button">Lobby</button>
        <button id="btnSound" class="icon-btn" type="button">SFX: ON</button>
      </div>
    </div>

    <div id="lobbyView" class="lobby-box">
      <h1>MAVELLION</h1>
      <p class="lobby-sub">
        7 daily Marvel questions, 25 seconds each. Broad pools — rarer answers blast Iron Man higher with big zoom &amp; effects.
      </p>
      <button id="btnStartRound" class="btn gold" type="button">Start Round</button>
      <div id="lobbyLockedMsg" class="locked-note hidden"></div>
    </div>

    <div id="gameView" class="game-arena hidden">
      <div class="flight-half">
        <canvas id="ironCanvas" width="780" height="330"></canvas>
      </div>

      <div class="question-half">
        <div class="q-counter" id="qCounter">Question 1 / 7 • 25.0s</div>
        <div class="q-text" id="qPrompt">Loading question...</div>
        <div class="input-group">
          <input id="ansInput" type="text" placeholder="Type your answer..." autocomplete="off" />
          <button id="btnSubmit" class="btn gold" type="button">Submit</button>
        </div>
        <div class="status-line" id="statusLine"></div>
      </div>
    </div>

    <div id="endView" class="summary-box hidden">
      <div class="summary-head">
        <h2>Round Complete (7 / 7)</h2>
        <p id="endStats"></p>
        <button id="btnEndLobby" class="btn gold" type="button">Lobby</button>
      </div>
      <div id="historyList" class="history-list"></div>
    </div>
  </div>

  <script>
    const TOTAL_QUESTIONS = 7;
    const SECONDS_PER_Q = 25.0;

    // 7 broad Krillion-style questions with huge pools
    const BROAD_QUESTIONS = [
      { cat: "Marvel Characters", filter: "character", q: "Name any Marvel character (hero, villain, anti-hero, or cosmic being):" },
      { cat: "MCU & Live-Action", filter: "mcu", q: "Name anything tied to the MCU (characters, teams, places, artifacts, events):" },
      { cat: "Mutants & X-Lore", filter: "mutant", q: "Name a mutant, X-character, team, or mutant storyline:" },
      { cat: "Villains & Symbiotes", filter: "villain", q: "Name a Marvel villain, symbiote threat, or dark force:" },
      { cat: "Cosmic Marvel", filter: "cosmic", q: "Name a cosmic character, entity, planet, realm, or event:" },
      { cat: "Weapons & Realms", filter: "artifact", q: "Name a Marvel weapon, relic, artifact, or iconic location:" },
      { cat: "Sony & Fox Eras", filter: "sony", q: "Name a character or entity from Sony's Spider-Verse / symbiote lore:" }
    ];

    let DB = {
      tiers: {
        10: "Civilian",
        15: "Street Hero",
        30: "Avenger",
        60: "Cosmic",
        85: "Omega",
        100: "ONE ABOVE ALL"
      },
      entries: []
    };

    async function initDb() {
      try {
        const res = await fetch("/api/db");
        if (res.ok) {
          const data = await res.json();
          if (Array.isArray(data.entries) && data.entries.length) {
            DB = data;
          }
        }
      } catch (e) {}
    }

    function getTodayInfo() {
      const now = new Date();
      const y = now.getFullYear();
      const m = String(now.getMonth() + 1).padStart(2, "0");
      const d = String(now.getDate()).padStart(2, "0");
      const dateStr = `${y}-${m}-${d}`;
      const dayNumber = Math.floor(Date.UTC(y, now.getMonth(), now.getDate()) / 86400000);
      return { dateStr, dayNumber };
    }

    function getDailyStorageKey(dateStr) {
      return `mavellion_7q_played_${dateStr}`;
    }

    function hasPlayedToday(dateStr) {
      try {
        return localStorage.getItem(getDailyStorageKey(dateStr)) !== null;
      } catch (e) {
        return false;
      }
    }

    function savePlayedToday(dateStr, summaryObj) {
      try {
        localStorage.setItem(getDailyStorageKey(dateStr), JSON.stringify(summaryObj));
      } catch (e) {}
    }

    function seededRandom(seed) {
      let t = seed >>> 0;
      return function () {
        t += 0x6D2B79F5;
        let x = Math.imul(t ^ (t >>> 15), 1 | t);
        x ^= x + Math.imul(x ^ (x >>> 7), 61 | x);
        return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
      };
    }

    const IRON_SPRITE = [
      "....RRR....",
      "...RRRRR...",
      "..RRYRYRR..",
      "..RRRRRRR..",
      "...RCCCYR..",
      "...RRRRRR..",
      "..RRRRRRRR.",
      ".RR.RRR.RR.",
      ".RR.RCR.RR.",
      ".YY.RRR.YY.",
      "....RRR....",
      "...RR.RR...",
      "...FF.FF...",
      "....F.F...."
    ];
    const PALETTE = { R: "#dc2626", Y: "#facc15", C: "#38bdf8", F: "#fb923c" };

    const ironCanvas = document.getElementById("ironCanvas");
    const ironCtx = ironCanvas.getContext("2d");

    let altitude = 0.08, altVel = 0, flameBoost = 0.25;
    let cameraZoom = 1.0, targetZoom = 1.0;
    let shakeAmt = 0, flashAlpha = 0, flashColor = "#38bdf8";
    let bannerText = "", bannerAlpha = 0, bannerColor = "#facc15";
    let shockwaves = [], particles = [];

    function spawnBurst(cx, cy, count, colors, speedMin, speedMax) {
      for (let i = 0; i < count; i++) {
        const ang = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.35;
        const spd = speedMin + Math.random() * (speedMax - speedMin);
        particles.push({
          x: cx, y: cy,
          vx: Math.cos(ang) * spd, vy: Math.sin(ang) * spd,
          life: 1.0, decay: 0.9 + Math.random() * 0.9,
          size: 3 + Math.random() * 4,
          color: colors[i % colors.length]
        });
      }
    }

    function triggerIronFlight(pts, isMiss) {
      if (isMiss) {
        altVel = -0.55;
        flameBoost = 0.06;
        targetZoom = 1.0;
        return;
      }
      const w = ironCanvas.width, h = ironCanvas.height;
      const cx = w * 0.5, cy = h * 0.5;
      const ratio = pts / 100;
      altVel = 0.8 + ratio * 2.4;
      flameBoost = 0.85 + ratio * 1.6;
      targetZoom = 1.7 + ratio * 1.2;

      if (pts === 85) {
        shakeAmt = 6; flashAlpha = 0.38; flashColor = "#38bdf8";
        bannerText = "OMEGA LEVEL! +85"; bannerColor = "#38bdf8"; bannerAlpha = 1.0;
        shockwaves.push({ x: cx, y: cy, r: 16, maxR: 290, color: "#38bdf8", width: 5, life: 1.0 });
        spawnBurst(cx, cy, 32, ["#38bdf8", "#facc15", "#e0f2fe"], 120, 340);
      } else if (pts === 100) {
        shakeAmt = 14; flashAlpha = 0.65; flashColor = "#e879f9";
        bannerText = "ONE ABOVE ALL! +100"; bannerColor = "#e879f9"; bannerAlpha = 1.0;
        shockwaves.push({ x: cx, y: cy, r: 12, maxR: 420, color: "#e879f9", width: 8, life: 1.0 });
        shockwaves.push({ x: cx, y: cy, r: 4, maxR: 320, color: "#facc15", width: 5, life: 1.0 });
        shockwaves.push({ x: cx, y: cy, r: 1, maxR: 220, color: "#ffffff", width: 4, life: 1.0 });
        spawnBurst(cx, cy, 70, ["#e879f9", "#facc15", "#ffffff", "#38bdf8", "#c084fc"], 140, 460);
      }
    }

    function updateAndDrawIronMan(dt, now) {
      const cruiseAlt = 0.14;
      altVel += (cruiseAlt - altitude) * 2.0 * dt;
      altVel *= Math.pow(0.2, dt);
      altitude = Math.max(0.0, Math.min(0.95, altitude + altVel * dt));
      flameBoost = Math.max(0.2, flameBoost - dt * 0.75);
      targetZoom += (1.0 - targetZoom) * 0.8 * dt;
      cameraZoom += (targetZoom - cameraZoom) * 8.5 * dt;
      shakeAmt = Math.max(0, shakeAmt - dt * 22);
      flashAlpha = Math.max(0, flashAlpha - dt * 1.4);
      bannerAlpha = Math.max(0, bannerAlpha - dt * 0.85);

      const w = ironCanvas.width, h = ironCanvas.height;
      ironCtx.clearRect(0, 0, w, h);

      const sxOff = (Math.random() - 0.5) * 2 * shakeAmt;
      const syOff = (Math.random() - 0.5) * 2 * shakeAmt;

      const px = 7, spriteW = 11 * px, spriteH = 14 * px;
      const baseX = Math.round(w * 0.44);
      const minY = h - 22 - spriteH, maxY = 18;
      const drawY = Math.round(minY - altitude * (minY - maxY));
      const focusX = baseX + spriteW * 0.5, focusY = drawY + spriteH * 0.5;

      ironCtx.save();
      ironCtx.translate(sxOff, syOff);

      ironCtx.save();
      ironCtx.translate(focusX, focusY);
      ironCtx.scale(cameraZoom, cameraZoom);
      ironCtx.translate(-focusX, -focusY);

      ironCtx.fillStyle = "rgba(148, 163, 184, 0.22)";
      for (let i = 0; i < 26; i++) {
        const sx = ((i * 97 + now * 0.04) % (w - 20)) + 10;
        const sy = 16 + ((i * 37) % (h - 32));
        ironCtx.fillRect(sx, sy, 2, 2);
      }

      ironCtx.fillStyle = "#1e293b";
      ironCtx.fillRect(-300, h - 22, w + 600, 50);

      const flameLen = Math.round((2 + flameBoost * 5.5 + Math.sin(now * 0.035) * 1.5) * px);
      ironCtx.fillStyle = "#f97316";
      ironCtx.fillRect(baseX + 3 * px, drawY + 12 * px, 2 * px, flameLen);
      ironCtx.fillRect(baseX + 6 * px, drawY + 12 * px, 2 * px, flameLen);
      ironCtx.fillStyle = "#fef08a";
      ironCtx.fillRect(baseX + 3 * px + 2, drawY + 12 * px, px, Math.max(px, flameLen - px));
      ironCtx.fillRect(baseX + 6 * px + 2, drawY + 12 * px, px, Math.max(px, flameLen - px));

      for (let r = 0; r < IRON_SPRITE.length; r++) {
        const row = IRON_SPRITE[r];
        for (let c = 0; c < row.length; c++) {
          const ch = row[c];
          if (ch === "." || ch === "F") continue;
          ironCtx.fillStyle = PALETTE[ch] || "#ef4444";
          ironCtx.fillRect(baseX + c * px, drawY + r * px, px, px);
        }
      }
      ironCtx.restore();

      for (let i = shockwaves.length - 1; i >= 0; i--) {
        const sw = shockwaves[i];
        sw.life -= dt * 1.55;
        sw.r += (sw.maxR - sw.r) * dt * 4.5;
        if (sw.life <= 0) { shockwaves.splice(i, 1); continue; }
        ironCtx.save();
        ironCtx.globalAlpha = Math.max(0, sw.life);
        ironCtx.strokeStyle = sw.color;
        ironCtx.lineWidth = sw.width * sw.life;
        ironCtx.beginPath();
        ironCtx.arc(sw.x, sw.y, sw.r, 0, Math.PI * 2);
        ironCtx.stroke();
        ironCtx.restore();
      }

      for (let i = particles.length - 1; i >= 0; i--) {
        const p = particles[i];
        p.life -= dt * p.decay;
        p.x += p.vx * dt; p.y += p.vy * dt; p.vy += 120 * dt;
        if (p.life <= 0) { particles.splice(i, 1); continue; }
        ironCtx.save();
        ironCtx.globalAlpha = Math.max(0, p.life);
        ironCtx.fillStyle = p.color;
        ironCtx.fillRect(p.x - p.size / 2, p.y - p.size / 2, p.size, p.size);
        ironCtx.restore();
      }

      if (flashAlpha > 0) {
        ironCtx.save();
        ironCtx.globalAlpha = flashAlpha;
        ironCtx.fillStyle = flashColor;
        ironCtx.fillRect(0, 0, w, h);
        ironCtx.restore();
      }

      if (bannerAlpha > 0 && bannerText) {
        ironCtx.save();
        ironCtx.globalAlpha = Math.min(1, bannerAlpha * 1.4);
        ironCtx.font = "900 32px Inter, sans-serif";
        ironCtx.textAlign = "center";
        ironCtx.fillStyle = bannerColor;
        ironCtx.shadowColor = bannerColor;
        ironCtx.shadowBlur = 18;
        ironCtx.fillText(bannerText, w / 2, 54);
        ironCtx.restore();
      }

      ironCtx.restore();
    }

    let sfxEnabled = true, audioCtx = null;
    function playTone(freq, dur, type = "sine", vol = 0.07, endFreq = null) {
      if (!sfxEnabled) return;
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      if (!audioCtx) audioCtx = new AC();
      if (audioCtx.state === "suspended") audioCtx.resume();
      const now = audioCtx.currentTime;
      const osc = audioCtx.createOscillator(), gain = audioCtx.createGain();
      osc.type = type; osc.frequency.setValueAtTime(freq, now);
      if (endFreq) osc.frequency.exponentialRampToValueAtTime(Math.max(30, endFreq), now + dur);
      gain.gain.setValueAtTime(vol, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + dur);
      osc.connect(gain); gain.connect(audioCtx.destination);
      osc.start(now); osc.stop(now + dur);
    }

    function playHitSfx(pts) {
      if (pts === 100) {
        playTone(523.25, 0.14, "triangle", 0.1, 783.99);
        setTimeout(() => playTone(783.99, 0.16, "triangle", 0.1, 1046.5), 110);
        setTimeout(() => playTone(1046.5, 0.34, "sine", 0.11, 1567.98), 230);
      } else if (pts === 85) {
        playTone(493.88, 0.14, "triangle", 0.09, 739.99);
        setTimeout(() => playTone(739.99, 0.26, "sine", 0.09, 987.77), 110);
      } else {
        playTone(440 + pts * 2, 0.12, "triangle", 0.06, 660 + pts * 2);
      }
    }

    function playMissSfx() { playTone(190, 0.2, "sawtooth", 0.06, 95); }

    function normalizeText(str) {
      return str.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase().replace(/[^a-z0-9\\s-]/g, "").trim();
    }

    function levenshtein(a, b) {
      const m = a.length, n = b.length;
      const dp = Array.from({ length: m + 1 }, () => Array(n + 1).fill(0));
      for (let i = 0; i <= m; i++) dp[i][0] = i;
      for (let j = 0; j <= n; j++) dp[0][j] = j;
      for (let i = 1; i <= m; i++) {
        for (let j = 1; j <= n; j++) {
          const cost = a[i - 1] === b[j - 1] ? 0 : 1;
          dp[i][j] = Math.min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost);
        }
      }
      return dp[m][n];
    }

    function evaluateBroadAnswer(userRaw, filterTag) {
      const uNorm = normalizeText(userRaw);
      if (!uNorm) return null;

      const entries = DB.entries || [];
      const matchingEntries = entries.filter((e) => !filterTag || (e.categories || []).includes(filterTag));
      const pool = matchingEntries.length ? matchingEntries : entries;

      for (const e of pool) {
        const terms = [e.name, ...(e.aliases || [])];
        if (terms.some((t) => normalizeText(t) === uNorm)) {
          return { name: e.name, pts: e.pts, label: DB.tiers[String(e.pts)] || `${e.pts} pts` };
        }
      }

      let best = null, bestDist = Infinity;
      for (const e of pool) {
        const terms = [e.name, ...(e.aliases || [])];
        for (const t of terms) {
          const tNorm = normalizeText(t);
          const dist = levenshtein(uNorm, tNorm);
          const maxTol = tNorm.length >= 7 ? 2 : (tNorm.length >= 4 ? 1 : 0);
          if (dist > 0 && dist <= maxTol && dist < bestDist) {
            bestDist = dist;
            best = e;
          }
        }
      }
      if (best) {
        return { name: best.name, pts: best.pts, label: DB.tiers[String(best.pts)] || `${best.pts} pts` };
      }
      return null;
    }

    let deck = [], qIndex = 0, score = 0, hits = 0, oaaHits = 0;
    let usedSet = new Set(), history = [];
    let timeLeft = SECONDS_PER_Q, locked = true, lastTick = performance.now();

    function showView(name) {
      document.getElementById("lobbyView").classList.toggle("hidden", name !== "lobby");
      document.getElementById("gameView").classList.toggle("hidden", name !== "game");
      document.getElementById("endView").classList.toggle("hidden", name !== "end");
    }

    function refreshLobbyDailyState() {
      const { dateStr } = getTodayInfo();
      const startBtn = document.getElementById("btnStartRound");
      const msgEl = document.getElementById("lobbyLockedMsg");
      if (hasPlayedToday(dateStr)) {
        startBtn.disabled = true;
        startBtn.textContent = "Already Played Today";
        msgEl.classList.remove("hidden");
        msgEl.textContent = `You have already completed today's (${dateStr}) 7-question run.`;
      } else {
        startBtn.disabled = false;
        startBtn.textContent = "Start Round";
        msgEl.classList.add("hidden");
      }
    }

    function openLobby() {
      locked = true; altitude = 0.08; altVel = 0; cameraZoom = 1.0; targetZoom = 1.0;
      shockwaves = []; particles = []; bannerAlpha = 0;
      refreshLobbyDailyState();
      showView("lobby");
    }

    function buildDailyDeck() {
      const { dayNumber } = getTodayInfo();
      const rng = seededRandom(dayNumber * 2654435761);
      const copy = [...BROAD_QUESTIONS];
      for (let i = copy.length - 1; i > 0; i--) {
        const j = Math.floor(rng() * (i + 1));
        [copy[i], copy[j]] = [copy[j], copy[i]];
      }
      return copy.slice(0, TOTAL_QUESTIONS);
    }

    function startRound() {
      const { dateStr } = getTodayInfo();
      if (hasPlayedToday(dateStr)) { openLobby(); return; }
      deck = buildDailyDeck();
      qIndex = 0; score = 0; hits = 0; oaaHits = 0;
      usedSet = new Set(); history = [];
      altitude = 0.08; altVel = 0; cameraZoom = 1.0; targetZoom = 1.0;
      shockwaves = []; particles = []; bannerAlpha = 0;
      document.getElementById("statusLine").textContent = "";
      showView("game");
      loadQuestion();
    }

    function loadQuestion() {
      if (qIndex >= TOTAL_QUESTIONS) { finishRound(); return; }
      const item = deck[qIndex];
      timeLeft = SECONDS_PER_Q;
      locked = false;
      document.getElementById("qCounter").textContent = `Question ${qIndex + 1} / ${TOTAL_QUESTIONS} • ${timeLeft.toFixed(1)}s`;
      document.getElementById("qPrompt").textContent = item.q;
      const inp = document.getElementById("ansInput");
      inp.value = ""; inp.focus();
    }

    function advanceQuestion(record, delayMs = 1150) {
      history.push(record);
      locked = true;
      qIndex++;
      setTimeout(loadQuestion, delayMs);
    }

    function submitAnswer(isTimeout = false) {
      if (locked || qIndex >= TOTAL_QUESTIONS) return;
      const item = deck[qIndex];
      const raw = document.getElementById("ansInput").value;
      const statusEl = document.getElementById("statusLine");

      if (isTimeout) {
        playMissSfx(); triggerIronFlight(0, true);
        statusEl.innerHTML = `<span class="bad">Time's up</span>`;
        advanceQuestion({ qNum: qIndex + 1, cat: item.cat, label: "Timed Out", answer: "—", pts: 0 }, 1000);
        return;
      }

      const res = evaluateBroadAnswer(raw, item.filter);
      if (res) {
        const key = normalizeText(res.name);
        if (usedSet.has(key)) {
          playMissSfx(); triggerIronFlight(0, true);
          statusEl.innerHTML = `<span class="warn">Already used this round, try again</span>`;
          const inp = document.getElementById("ansInput"); inp.select(); inp.focus();
          return;
        }
        usedSet.add(key);
        const pts = res.pts;
        score += pts; hits++;
        if (pts === 100) oaaHits++;
        playHitSfx(pts); triggerIronFlight(pts, false);

        const cls = pts === 100 ? "oaa-txt" : (pts === 85 ? "omega-txt" : "ok");
        statusEl.innerHTML = `<span class="${cls}">+${pts} pts (${res.label}) — ${res.name}</span>`;
        advanceQuestion(
          { qNum: qIndex + 1, cat: item.cat, label: res.label, answer: res.name, pts },
          pts === 100 ? 1850 : (pts === 85 ? 1450 : 1150)
        );
      } else {
        playMissSfx(); triggerIronFlight(0, true);
        statusEl.innerHTML = `<span class="bad">Wrong answer, try again!</span>`;
        const inp = document.getElementById("ansInput"); inp.select(); inp.focus();
      }
    }

    function finishRound() {
      locked = true;
      const { dateStr } = getTodayInfo();
      savePlayedToday(dateStr, { hits, oaaHits, score, history });
      showView("end");
      document.getElementById("endStats").textContent =
        `Valid: ${hits} / ${TOTAL_QUESTIONS} • ONE ABOVE ALL: ${oaaHits}× • Total: ${score} pts`;
      const list = document.getElementById("historyList");
      list.innerHTML = "";
      for (const h of history) {
        const row = document.createElement("div");
        row.className = "hist-item";
        const ptsClass = h.pts === 100 ? "oaa-txt" : (h.pts === 85 ? "omega-txt" : (h.pts > 0 ? "ok" : "bad"));
        row.innerHTML = `
          <div>
            <div class="hist-q">#${h.qNum} • ${h.cat}</div>
            <strong>${h.answer}</strong> <span style="color:#94a3b8;">(${h.label})</span>
          </div>
          <span class="${ptsClass}">+${h.pts} pts</span>
        `;
        list.appendChild(row);
      }
    }

    document.getElementById("btnStartRound").addEventListener("click", startRound);
    document.getElementById("btnLobby").addEventListener("click", openLobby);
    document.getElementById("btnEndLobby").addEventListener("click", openLobby);
    document.getElementById("btnSubmit").addEventListener("click", () => submitAnswer(false));
    document.getElementById("ansInput").addEventListener("keydown", (e) => { if (e.key === "Enter") submitAnswer(false); });
    document.getElementById("btnSound").addEventListener("click", () => {
      sfxEnabled = !sfxEnabled;
      document.getElementById("btnSound").textContent = sfxEnabled ? "SFX: ON" : "SFX: OFF";
    });

    function loop(now) {
      requestAnimationFrame(loop);
      const dt = Math.min(0.1, (now - lastTick) / 1000);
      lastTick = now;
      if (!document.getElementById("gameView").classList.contains("hidden")) {
        updateAndDrawIronMan(dt, now);
        if (!locked && qIndex < TOTAL_QUESTIONS) {
          timeLeft = Math.max(0, timeLeft - dt);
          document.getElementById("qCounter").textContent =
            `Question ${qIndex + 1} / ${TOTAL_QUESTIONS} • ${timeLeft.toFixed(1)}s`;
          if (timeLeft <= 0) submitAnswer(true);
        }
      }
    }

    initDb().then(() => {
      openLobby();
      requestAnimationFrame(loop);
    });
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
