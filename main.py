from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import os

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def index():
    return HTMLResponse(content=GAME_HTML)


GAME_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MARVELE</title>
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
      padding: 20px 14px;
    }
    .app {
      width: 100%;
      max-width: 760px;
      background: rgba(13, 21, 38, 0.94);
      border: 1px solid rgba(248, 113, 113, 0.25);
      border-radius: 22px;
      padding: 24px;
      box-shadow: 0 25px 65px rgba(0, 0, 0, 0.65);
    }
    .top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 16px;
      padding-bottom: 14px;
      border-bottom: 1px solid rgba(148, 163, 184, 0.16);
    }
    .brand {
      font-size: 1.75rem;
      font-weight: 900;
      letter-spacing: 0.14em;
      color: #ef4444;
    }
    .brand span { color: #facc15; }
    .hud {
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
    }
    .badge {
      background: #080e1a;
      border: 1px solid rgba(148, 163, 184, 0.25);
      border-radius: 999px;
      padding: 7px 13px;
      font-size: 0.85rem;
      font-weight: 700;
    }
    .timer-bar-wrap {
      width: 100%;
      height: 8px;
      background: #080e1a;
      border-radius: 999px;
      overflow: hidden;
      margin-bottom: 18px;
    }
    .timer-bar {
      height: 100%;
      width: 100%;
      background: linear-gradient(90deg, #ef4444, #f59e0b, #facc15);
      transition: width 0.12s linear;
    }
    .tiers-strip {
      display: grid;
      grid-template-columns: repeat(6, 1fr);
      gap: 6px;
      margin-bottom: 16px;
    }
    @media (max-width: 620px) {
      .tiers-strip { grid-template-columns: repeat(3, 1fr); }
    }
    .tier-chip {
      background: #080e1a;
      border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 10px;
      padding: 7px 6px;
      text-align: center;
      font-size: 0.72rem;
      line-height: 1.25;
      color: #94a3b8;
    }
    .tier-chip strong {
      display: block;
      font-size: 0.88rem;
      color: #f8fafc;
    }
    .tier-chip.active {
      border-color: #facc15;
      background: rgba(250, 204, 21, 0.14);
      color: #fef08a;
      transform: translateY(-1px);
    }
    .tier-chip.oaa.active {
      border-color: #c084fc;
      background: rgba(192, 132, 252, 0.2);
      color: #f3e8ff;
    }

    .q-card {
      background: rgba(8, 14, 26, 0.88);
      border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 18px;
      padding: 22px;
      margin-bottom: 16px;
    }
    .q-meta {
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: #f87171;
      font-weight: 800;
      margin-bottom: 8px;
    }
    .q-text {
      font-size: 1.26rem;
      font-weight: 800;
      line-height: 1.35;
      margin-bottom: 14px;
    }
    .input-group {
      display: flex;
      gap: 10px;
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
      padding: 12px 14px;
      font-size: 1rem;
      outline: none;
    }
    input:focus {
      border-color: #facc15;
      box-shadow: 0 0 0 3px rgba(250, 204, 21, 0.2);
    }
    .btn {
      background: #dc2626;
      color: #fff;
      border: none;
      border-radius: 12px;
      padding: 12px 18px;
      font-weight: 800;
      font-size: 0.92rem;
      cursor: pointer;
    }
    .btn:hover { background: #b91c1c; }
    .btn.gold {
      background: #eab308;
      color: #090d16;
    }
    .btn.gold:hover { background: #ca8a04; }

    .feedback {
      min-height: 54px;
      background: rgba(8, 14, 26, 0.72);
      border: 1px solid rgba(148, 163, 184, 0.16);
      border-radius: 14px;
      padding: 12px 14px;
      font-size: 0.92rem;
      line-height: 1.45;
    }
    .ok { color: #4ade80; font-weight: 800; }
    .oaa-txt { color: #e879f9; font-weight: 900; }
    .warn { color: #fbbf24; font-weight: 700; }
    .bad { color: #f87171; font-weight: 700; }
    .fix-tag {
      display: inline-block;
      margin-left: 6px;
      padding: 2px 8px;
      border-radius: 8px;
      background: rgba(250, 204, 21, 0.16);
      color: #fde047;
      font-size: 0.82rem;
      font-weight: 700;
    }

    .summary-box {
      text-align: center;
      padding: 14px 6px;
    }
    .summary-box h2 { font-size: 1.6rem; margin-bottom: 8px; }
    .summary-box p { color: #cbd5e1; margin-bottom: 18px; }
    .hidden { display: none !important; }
  </style>
</head>
<body>
  <div class="app">
    <div class="top">
      <div class="brand">MARV<span>ELE</span></div>
      <div class="hud">
        <div class="badge" id="hudQ">Question: 1 / 10</div>
        <div class="badge" id="hudTime">Time: 20.0s</div>
        <div class="badge" id="hudScore">Points: 0</div>
      </div>
    </div>

    <div class="timer-bar-wrap">
      <div id="timerBar" class="timer-bar"></div>
    </div>

    <div class="tiers-strip" id="tiersStrip">
      <div class="tier-chip" data-pts="10"><strong>10 pts</strong>Civilian</div>
      <div class="tier-chip" data-pts="15"><strong>15 pts</strong>Street Hero</div>
      <div class="tier-chip" data-pts="30"><strong>30 pts</strong>Avenger</div>
      <div class="tier-chip" data-pts="60"><strong>60 pts</strong>Cosmic</div>
      <div class="tier-chip" data-pts="85"><strong>85 pts</strong>Omega</div>
      <div class="tier-chip oaa" data-pts="100"><strong>100 pts</strong>ONE ABOVE ALL</div>
    </div>

    <div id="gameView">
      <div class="q-card">
        <div class="q-meta" id="qCategory">Marvel • 10 / 15 / 30 / 60 / 85 / 100 (One Above All)</div>
        <div class="q-text" id="qPrompt">Loading Marvel question...</div>
        <div class="input-group">
          <input id="ansInput" type="text" placeholder="Type a Marvel answer (rarer/more niche = more points)..." autocomplete="off" />
          <button id="btnSubmit" class="btn gold" type="button">Submit</button>
        </div>
      </div>
      <div class="feedback" id="feedbackBox">You have 20s per question. Minor typos are auto-corrected — aim for the rarest valid answer!</div>
    </div>

    <div id="endView" class="summary-box hidden">
      <h2>MARVELE Round Complete (10 / 10)</h2>
      <p id="endStats"></p>
      <button id="btnRestart" class="btn gold" type="button">Play Again (10 Questions)</button>
    </div>
  </div>

  <script>
    const MARVEL_QUESTIONS = [
      {
        cat: "Marvel Characters",
        q: "Name a character from the Marvel universe (the more niche/obscure, the more points):",
        pool: [
          { name: "Iron Man", pts: 10, label: "Civilian" },
          { name: "Spider-Man", pts: 10, label: "Civilian" },
          { name: "Thor", pts: 10, label: "Civilian" },
          { name: "Moon Knight", pts: 15, label: "Street Hero" },
          { name: "Daredevil", pts: 15, label: "Street Hero" },
          { name: "Nova", pts: 30, label: "Avenger" },
          { name: "Beta Ray Bill", pts: 60, label: "Cosmic" },
          { name: "Sentry", pts: 60, label: "Cosmic" },
          { name: "Molecule Man", pts: 85, label: "Omega" },
          { name: "ForgetMeNot", pts: 100, label: "ONE ABOVE ALL" },
          { name: "Doop", pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Avengers & Teams",
        q: "Name a member or character tied to the Avengers:",
        pool: [
          { name: "Captain America", pts: 10, label: "Civilian" },
          { name: "Hulk", pts: 10, label: "Civilian" },
          { name: "Black Widow", pts: 10, label: "Civilian" },
          { name: "Hawkeye", pts: 15, label: "Street Hero" },
          { name: "Vision", pts: 15, label: "Street Hero" },
          { name: "Wasp", pts: 30, label: "Avenger" },
          { name: "Wonder Man", pts: 60, label: "Cosmic" },
          { name: "Tigra", pts: 85, label: "Omega" },
          { name: "Sersi", pts: 85, label: "Omega" },
          { name: "Deathcry", pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "X-Men & Mutants",
        q: "Name a mutant from the X-Men universe:",
        pool: [
          { name: "Wolverine", pts: 10, label: "Civilian" },
          { name: "Magneto", pts: 10, label: "Civilian" },
          { name: "Storm", pts: 15, label: "Street Hero" },
          { name: "Nightcrawler", pts: 15, label: "Street Hero" },
          { name: "Gambit", pts: 30, label: "Avenger" },
          { name: "Magik", pts: 30, label: "Avenger" },
          { name: "Legion", pts: 60, label: "Cosmic" },
          { name: "Fantomex", pts: 85, label: "Omega" },
          { name: "Glob Herman", pts: 100, label: "ONE ABOVE ALL" },
          { name: "Cipher", pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Cosmic Marvel",
        q: "Name a cosmic being, entity, or powerhouse in Marvel:",
        pool: [
          { name: "Thanos", pts: 10, label: "Civilian" },
          { name: "Groot", pts: 10, label: "Civilian" },
          { name: "Galactus", pts: 15, label: "Street Hero" },
          { name: "Silver Surfer", pts: 15, label: "Street Hero" },
          { name: "Ego", pts: 30, label: "Avenger" },
          { name: "Knull", pts: 60, label: "Cosmic" },
          { name: "Living Tribunal", pts: 85, label: "Omega" },
          { name: "Eternity", pts: 85, label: "Omega" },
          { name: "The One Above All", pts: 100, label: "ONE ABOVE ALL" },
          { name: "One Above All", pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Villains & Anti-Heroes",
        q: "Name a villain or anti-hero from Marvel:",
        pool: [
          { name: "Loki", pts: 10, label: "Civilian" },
          { name: "Venom", pts: 10, label: "Civilian" },
          { name: "Doctor Doom", pts: 15, label: "Street Hero" },
          { name: "Green Goblin", pts: 15, label: "Street Hero" },
          { name: "Kang", pts: 30, label: "Avenger" },
          { name: "Carnage", pts: 30, label: "Avenger" },
          { name: "Annihilus", pts: 60, label: "Cosmic" },
          { name: "Mephisto", pts: 60, label: "Cosmic" },
          { name: "Klaw", pts: 85, label: "Omega" },
          { name: "Gorr", pts: 85, label: "Omega" },
          { name: "Mad Jim Jaspers", pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Artifacts & Weapons",
        q: "Name a weapon, relic, or artifact from Marvel:",
        pool: [
          { name: "Mjolnir", pts: 10, label: "Civilian" },
          { name: "Infinity Gauntlet", pts: 10, label: "Civilian" },
          { name: "Shield", pts: 15, label: "Street Hero" },
          { name: "Stormbreaker", pts: 15, label: "Street Hero" },
          { name: "Darkhold", pts: 30, label: "Avenger" },
          { name: "Ten Rings", pts: 30, label: "Avenger" },
          { name: "Cosmic Cube", pts: 60, label: "Cosmic" },
          { name: "All-Black", pts: 85, label: "Omega" },
          { name: "Ebony Blade", pts: 85, label: "Omega" },
          { name: "Wand of Watoomb", pts: 100, label: "ONE ABOVE ALL" }
        ]
      }
    ];

    const TOTAL_QUESTIONS = 10;
    const SECONDS_PER_Q = 20.0;

    function normalizeText(str) {
      return str.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9\s-]/g, "").trim();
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

    function evaluateMarvelAnswer(userRaw, pool) {
      const uNorm = normalizeText(userRaw);
      if (!uNorm) return null;

      for (const entry of pool) {
        const eNorm = normalizeText(entry.name);
        if (uNorm === eNorm) {
          return {
            matched: entry,
            wasTypo: userRaw.trim().toLowerCase() !== entry.name.toLowerCase()
          };
        }
      }

      let bestEntry = null;
      let bestDist = Infinity;
      for (const entry of pool) {
        const eNorm = normalizeText(entry.name);
        const dist = levenshtein(uNorm, eNorm);
        const maxTol = eNorm.length >= 7 ? 2 : (eNorm.length >= 4 ? 1 : 0);
        if (dist <= maxTol && dist < bestDist) {
          bestDist = dist;
          bestEntry = entry;
        }
      }

      if (bestEntry) {
        return { matched: bestEntry, wasTypo: true };
      }
      return null;
    }

    function highlightTier(pts) {
      document.querySelectorAll(".tier-chip").forEach((chip) => {
        chip.classList.toggle("active", Number(chip.dataset.pts) === pts);
      });
    }

    let deck = [];
    let qIndex = 0;
    let score = 0;
    let hits = 0;
    let oaaHits = 0;
    let timeLeft = SECONDS_PER_Q;
    let locked = false;
    let lastTick = performance.now();

    function buildDeck() {
      const out = [];
      for (let i = 0; i < TOTAL_QUESTIONS; i++) {
        out.push(MARVEL_QUESTIONS[i % MARVEL_QUESTIONS.length]);
      }
      for (let i = out.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [out[i], out[j]] = [out[j], out[i]];
      }
      return out;
    }

    function startRound() {
      deck = buildDeck();
      qIndex = 0;
      score = 0;
      hits = 0;
      oaaHits = 0;
      locked = false;
      highlightTier(-1);
      document.getElementById("endView").classList.add("hidden");
      document.getElementById("gameView").classList.remove("hidden");
      loadQuestion();
    }

    function loadQuestion() {
      if (qIndex >= TOTAL_QUESTIONS) {
        finishRound();
        return;
      }
      const item = deck[qIndex];
      timeLeft = SECONDS_PER_Q;
      locked = false;
      highlightTier(-1);
      document.getElementById("hudQ").textContent = `Question: ${qIndex + 1} / ${TOTAL_QUESTIONS}`;
      document.getElementById("hudScore").textContent = `Points: ${score}`;
      document.getElementById("qCategory").textContent = `${item.cat} • Question ${qIndex + 1} / ${TOTAL_QUESTIONS}`;
      document.getElementById("qPrompt").textContent = item.q;
      const inp = document.getElementById("ansInput");
      inp.value = "";
      inp.focus();
      document.getElementById("timerBar").style.width = "100%";
    }

    function submitAnswer(isTimeout = false) {
      if (locked || qIndex >= TOTAL_QUESTIONS) return;
      locked = true;

      const item = deck[qIndex];
      const raw = document.getElementById("ansInput").value;
      const fb = document.getElementById("feedbackBox");
      const rarestExample = item.pool[item.pool.length - 1];

      if (isTimeout) {
        fb.innerHTML = `<span class="bad">Time's up (20s)!</span> Example high-tier answer: <strong>${rarestExample.name}</strong> (${rarestExample.pts} pts).`;
      } else {
        const res = evaluateMarvelAnswer(raw, item.pool);
        if (res) {
          const pts = res.matched.pts;
          score += pts;
          hits++;
          if (pts === 100) oaaHits++;
          highlightTier(pts);
          document.getElementById("hudScore").textContent = `Points: ${score}`;

          const badgeClass = pts === 100 ? "oaa-txt" : "ok";
          const fixHtml = res.wasTypo
            ? `<span class="fix-tag">Corrected to: ${res.matched.name}</span>`
            : "";

          fb.innerHTML = `<span class="${badgeClass}">+${pts} pts (${res.matched.label})</span> — <strong>${res.matched.name}</strong> ${fixHtml}`;
        } else {
          fb.innerHTML = `<span class="warn">No valid Marvel match found.</span> Try something like <strong>${rarestExample.name}</strong> (${rarestExample.pts} pts).`;
        }
      }

      qIndex++;
      setTimeout(loadQuestion, 1350);
    }

    function finishRound() {
      document.getElementById("gameView").classList.add("hidden");
      document.getElementById("endView").classList.remove("hidden");
      document.getElementById("endStats").textContent =
        `Valid Answers: ${hits} / ${TOTAL_QUESTIONS} • ONE ABOVE ALL (100 pts): ${oaaHits}× • Total Score: ${score} pts.`;
    }

    document.getElementById("btnSubmit").addEventListener("click", () => submitAnswer(false));
    document.getElementById("ansInput").addEventListener("keydown", (e) => {
      if (e.key === "Enter") submitAnswer(false);
    });
    document.getElementById("btnRestart").addEventListener("click", startRound);

    function loop(now) {
      requestAnimationFrame(loop);
      const dt = Math.min(0.1, (now - lastTick) / 1000);
      lastTick = now;

      if (!locked && qIndex < TOTAL_QUESTIONS && !document.getElementById("gameView").classList.contains("hidden")) {
        timeLeft = Math.max(0, timeLeft - dt);
        document.getElementById("hudTime").textContent = `Time: ${timeLeft.toFixed(1)}s`;
        document.getElementById("timerBar").style.width = `${(timeLeft / SECONDS_PER_Q) * 100}%`;
        if (timeLeft <= 0) {
          submitAnswer(true);
        }
      }
    }

    startRound();
    requestAnimationFrame(loop);
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
