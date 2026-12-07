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
      padding: 20px 14px;
    }
    .app {
      width: 100%;
      max-width: 820px;
      background: rgba(13, 21, 38, 0.95);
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
      margin-bottom: 14px;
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
      gap: 8px;
      flex-wrap: wrap;
      align-items: center;
    }
    .badge {
      background: #080e1a;
      border: 1px solid rgba(148, 163, 184, 0.25);
      border-radius: 999px;
      padding: 6px 12px;
      font-size: 0.84rem;
      font-weight: 700;
    }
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

    /* Lobby */
    .lobby-box {
      background: rgba(8, 14, 26, 0.88);
      border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 18px;
      padding: 26px 22px;
      text-align: center;
    }
    .lobby-box h1 {
      font-size: 1.75rem;
      margin-bottom: 8px;
    }
    .lobby-sub {
      color: #cbd5e1;
      font-size: 0.94rem;
      max-width: 620px;
      margin: 0 auto 20px;
      line-height: 1.5;
    }
    .lobby-rules {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
      margin-bottom: 20px;
      text-align: left;
    }
    @media (max-width: 640px) {
      .lobby-rules { grid-template-columns: 1fr; }
    }
    .rule-card {
      background: #050912;
      border: 1px solid rgba(148, 163, 184, 0.18);
      border-radius: 14px;
      padding: 12px 14px;
      font-size: 0.84rem;
      color: #cbd5e1;
      line-height: 1.4;
    }
    .rule-card strong {
      display: block;
      color: #facc15;
      margin-bottom: 4px;
      font-size: 0.9rem;
    }

    .timer-bar-wrap {
      width: 100%;
      height: 8px;
      background: #080e1a;
      border-radius: 999px;
      overflow: hidden;
      margin-bottom: 14px;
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
      margin-bottom: 14px;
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
      transition: transform 0.15s ease, border-color 0.15s ease;
    }
    .tier-chip strong {
      display: block;
      font-size: 0.88rem;
      color: #f8fafc;
    }
    .tier-chip.active {
      border-color: #facc15;
      background: rgba(250, 204, 21, 0.15);
      color: #fef08a;
      transform: translateY(-2px);
    }
    .tier-chip.oaa.active {
      border-color: #e879f9;
      background: rgba(232, 121, 249, 0.22);
      color: #fae8ff;
      box-shadow: 0 0 18px rgba(232, 121, 249, 0.35);
    }

    .flight-stage {
      background: #050912;
      border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 16px;
      padding: 8px;
      margin-bottom: 14px;
    }
    #ironCanvas {
      width: 100%;
      height: 150px;
      display: block;
      border-radius: 10px;
    }

    .q-card {
      background: rgba(8, 14, 26, 0.9);
      border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 18px;
      padding: 20px;
      margin-bottom: 14px;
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
      font-size: 1.2rem;
      font-weight: 800;
      line-height: 1.35;
      margin-bottom: 14px;
    }
    .input-group {
      display: flex;
      gap: 10px;
    }
    @media (max-width: 560px) {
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
      border: none;
      border-radius: 12px;
      padding: 12px 18px;
      font-weight: 800;
      font-size: 0.92rem;
      cursor: pointer;
    }
    .btn.gold {
      background: #eab308;
      color: #090d16;
    }
    .btn.gold:hover { background: #ca8a04; }
    .btn.ghost {
      background: #1e293b;
      color: #e2e8f0;
      border: 1px solid rgba(148, 163, 184, 0.3);
    }
    .btn.ghost:hover { background: #334155; }

    .feedback {
      min-height: 50px;
      background: rgba(8, 14, 26, 0.75);
      border: 1px solid rgba(148, 163, 184, 0.16);
      border-radius: 14px;
      padding: 12px 14px;
      font-size: 0.92rem;
      line-height: 1.45;
      margin-bottom: 10px;
    }
    .used-bar {
      font-size: 0.8rem;
      color: #94a3b8;
      padding: 0 4px;
    }
    .used-bar strong { color: #e2e8f0; }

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
      padding: 8px 4px;
    }
    .summary-head {
      text-align: center;
      margin-bottom: 16px;
    }
    .summary-head h2 { font-size: 1.6rem; margin-bottom: 6px; }
    .summary-head p { color: #cbd5e1; margin-bottom: 14px; }
    .history-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
      max-height: 300px;
      overflow-y: auto;
      margin-bottom: 18px;
      padding-right: 4px;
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
      font-size: 0.86rem;
    }
    .hist-q { color: #94a3b8; font-size: 0.78rem; }
    .hidden { display: none !important; }
  </style>
</head>
<body>
  <div class="app">
    <div class="top">
      <div class="brand">MARV<span>ELLION</span></div>
      <div class="hud">
        <div class="badge" id="hudDaily">Daily Set: ---</div>
        <div class="badge" id="hudQ">Question: 0 / 10</div>
        <div class="badge" id="hudTime">Time: 20.0s</div>
        <div class="badge" id="hudScore">Points: 0</div>
        <button id="btnLobby" class="icon-btn" type="button">Lobby</button>
        <button id="btnSound" class="icon-btn" type="button">SFX: ON</button>
      </div>
    </div>

    <!-- LOBBY VIEW -->
    <div id="lobbyView" class="lobby-box">
      <h1>Welcome to MAVELLION</h1>
      <p class="lobby-sub">
        MCU, Sonyverse, Fox X-Men, comics, cosmic entities, weapons, realms, and more.
        Every day brings a fresh 10-question lineup — rarer answers send Iron Man higher.
      </p>

      <div class="lobby-rules">
        <div class="rule-card">
          <strong>Daily Rotation • 10 Qs</strong>
          A fresh set of 10 Marvel questions rotates every day across movies, TV, and comics.
        </div>
        <div class="rule-card">
          <strong>6 Rarity Tiers</strong>
          10 • 15 • 30 • 60 • 85 • <strong>100 pts ONE ABOVE ALL</strong>. No repeats per round.
        </div>
        <div class="rule-card">
          <strong>20s Timer + Iron Man</strong>
          20 seconds per question with typo &amp; alias matching. Higher tiers boost Iron Man's flight.
        </div>
      </div>

      <button id="btnStartRound" class="btn gold" type="button" style="padding:14px 28px;font-size:1rem;">
        Start Today's Round
      </button>
    </div>

    <!-- GAME VIEW -->
    <div id="gameView" class="hidden">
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

      <div class="flight-stage">
        <canvas id="ironCanvas" width="760" height="150"></canvas>
      </div>

      <div class="q-card">
        <div class="q-meta" id="qCategory">Marvel • Question 1 / 10</div>
        <div class="q-text" id="qPrompt">Loading question...</div>
        <div class="input-group">
          <input id="ansInput" type="text" placeholder="Type a Marvel answer..." autocomplete="off" />
          <button id="btnSubmit" class="btn gold" type="button">Submit</button>
          <button id="btnSkip" class="btn ghost" type="button">Skip</button>
        </div>
      </div>

      <div class="feedback" id="feedbackBox">Ready. Type your answer and press Enter.</div>
      <div class="used-bar" id="usedAnswersBar">Used this round: <strong>none yet</strong></div>
    </div>

    <!-- END SUMMARY VIEW -->
    <div id="endView" class="summary-box hidden">
      <div class="summary-head">
        <h2>MAVELLION Round Complete (10 / 10)</h2>
        <p id="endStats"></p>
        <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;">
          <button id="btnRestart" class="btn gold" type="button">Play Again</button>
          <button id="btnEndLobby" class="btn ghost" type="button">Back to Lobby</button>
        </div>
      </div>
      <div id="historyList" class="history-list"></div>
    </div>
  </div>

  <script>
    const MARVEL_QUESTIONS = [
      {
        cat: "MCU Movies & Series",
        q: "Name a character or hero featured in the MCU:",
        pool: [
          { name: "Iron Man", aliases: ["tony stark"], pts: 10, label: "Civilian" },
          { name: "Captain America", aliases: ["steve rogers"], pts: 10, label: "Civilian" },
          { name: "Doctor Strange", aliases: ["stephen strange"], pts: 15, label: "Street Hero" },
          { name: "Scarlet Witch", aliases: ["wanda maximoff", "wanda"], pts: 15, label: "Street Hero" },
          { name: "Shang-Chi", aliases: ["shang chi"], pts: 30, label: "Avenger" },
          { name: "Kate Bishop", aliases: [], pts: 30, label: "Avenger" },
          { name: "Agatha Harkness", aliases: ["agatha"], pts: 60, label: "Cosmic" },
          { name: "He Who Remains", aliases: [], pts: 85, label: "Omega" },
          { name: "Arishem", aliases: ["arishem the judge"], pts: 85, label: "Omega" },
          { name: "Madisynn", aliases: [], pts: 100, label: "ONE ABOVE ALL" },
          { name: "Wongers", aliases: [], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Sony Spider-Man Universe",
        q: "Name a character or symbiote from Sony's Spider-Man / Venom universe:",
        pool: [
          { name: "Venom", aliases: ["eddie brock"], pts: 10, label: "Civilian" },
          { name: "Carnage", aliases: ["cletus kasady"], pts: 15, label: "Street Hero" },
          { name: "Morbius", aliases: ["michael morbius"], pts: 30, label: "Avenger" },
          { name: "Riot", aliases: [], pts: 30, label: "Avenger" },
          { name: "Toxin", aliases: ["patrick mulligan"], pts: 60, label: "Cosmic" },
          { name: "Shriek", aliases: ["frances barrison"], pts: 60, label: "Cosmic" },
          { name: "Madame Web", aliases: ["cassandra webb"], pts: 85, label: "Omega" },
          { name: "Kraven", aliases: ["kraven the hunter", "sergei kravinov"], pts: 85, label: "Omega" },
          { name: "Mrs. Chen", aliases: ["mrs chen"], pts: 100, label: "ONE ABOVE ALL" },
          { name: "Vermin", aliases: ["edward whelan"], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Fox X-Men Universe",
        q: "Name a character from the Fox X-Men films:",
        pool: [
          { name: "Wolverine", aliases: ["logan"], pts: 10, label: "Civilian" },
          { name: "Deadpool", aliases: ["wade wilson"], pts: 10, label: "Civilian" },
          { name: "Magneto", aliases: ["erik lehnsherr"], pts: 15, label: "Street Hero" },
          { name: "Mystique", aliases: ["raven darkholme"], pts: 15, label: "Street Hero" },
          { name: "Quicksilver", aliases: ["peter maximoff"], pts: 30, label: "Avenger" },
          { name: "Cable", aliases: ["nathan summers"], pts: 30, label: "Avenger" },
          { name: "X-23", aliases: ["laura kinney", "laura"], pts: 60, label: "Cosmic" },
          { name: "Caliban", aliases: [], pts: 85, label: "Omega" },
          { name: "Blink", aliases: ["clarice ferguson"], pts: 85, label: "Omega" },
          { name: "Beak", aliases: ["barnell bohusk"], pts: 100, label: "ONE ABOVE ALL" },
          { name: "Darwin", aliases: ["armando munoz"], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Marvel Comics Deep Cuts",
        q: "Name a Marvel character known especially from the comics:",
        pool: [
          { name: "Spider-Man", aliases: ["peter parker"], pts: 10, label: "Civilian" },
          { name: "Daredevil", aliases: ["matt murdock"], pts: 15, label: "Street Hero" },
          { name: "Nova", aliases: ["richard rider", "sam alexander"], pts: 30, label: "Avenger" },
          { name: "Sentry", aliases: ["robert reynolds"], pts: 60, label: "Cosmic" },
          { name: "Beta Ray Bill", aliases: [], pts: 60, label: "Cosmic" },
          { name: "Molecule Man", aliases: ["owen reece"], pts: 85, label: "Omega" },
          { name: "Blue Marvel", aliases: ["adam brashear"], pts: 85, label: "Omega" },
          { name: "ForgetMeNot", aliases: ["forget me not"], pts: 100, label: "ONE ABOVE ALL" },
          { name: "Doop", aliases: [], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Avengers & Teams",
        q: "Name a member or character tied to the Avengers:",
        pool: [
          { name: "Hulk", aliases: ["bruce banner"], pts: 10, label: "Civilian" },
          { name: "Black Widow", aliases: ["natasha romanoff"], pts: 10, label: "Civilian" },
          { name: "Hawkeye", aliases: ["clint barton"], pts: 15, label: "Street Hero" },
          { name: "Vision", aliases: [], pts: 15, label: "Street Hero" },
          { name: "Wasp", aliases: ["janet van dyne", "nadia van dyne"], pts: 30, label: "Avenger" },
          { name: "Wonder Man", aliases: ["simon williams"], pts: 60, label: "Cosmic" },
          { name: "Tigra", aliases: ["greer nelson"], pts: 85, label: "Omega" },
          { name: "Sersi", aliases: [], pts: 85, label: "Omega" },
          { name: "Deathcry", aliases: [], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Mutants & Krakoa",
        q: "Name a mutant from the X-Men / mutant lore:",
        pool: [
          { name: "Storm", aliases: ["ororo munroe"], pts: 15, label: "Street Hero" },
          { name: "Nightcrawler", aliases: ["kurt wagner"], pts: 15, label: "Street Hero" },
          { name: "Gambit", aliases: ["remy lebeau"], pts: 30, label: "Avenger" },
          { name: "Magik", aliases: ["illyana rasputin"], pts: 30, label: "Avenger" },
          { name: "Legion", aliases: ["david haller"], pts: 60, label: "Cosmic" },
          { name: "Fantomex", aliases: [], pts: 85, label: "Omega" },
          { name: "Glob Herman", aliases: ["robert herman"], pts: 100, label: "ONE ABOVE ALL" },
          { name: "Cipher", aliases: ["alisa tager"], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Cosmic Marvel",
        q: "Name a cosmic being, entity, or powerhouse in Marvel:",
        pool: [
          { name: "Thanos", aliases: [], pts: 10, label: "Civilian" },
          { name: "Groot", aliases: [], pts: 10, label: "Civilian" },
          { name: "Galactus", aliases: ["galan"], pts: 15, label: "Street Hero" },
          { name: "Silver Surfer", aliases: ["norrin radd"], pts: 15, label: "Street Hero" },
          { name: "Ego", aliases: ["ego the living planet"], pts: 30, label: "Avenger" },
          { name: "Knull", aliases: [], pts: 60, label: "Cosmic" },
          { name: "Living Tribunal", aliases: ["the living tribunal"], pts: 85, label: "Omega" },
          { name: "Eternity", aliases: [], pts: 85, label: "Omega" },
          { name: "The One Above All", aliases: ["one above all", "toaa"], pts: 100, label: "ONE ABOVE ALL" },
          { name: "The One Below All", aliases: ["one below all", "toba"], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Villains & Anti-Heroes",
        q: "Name a villain or anti-hero from Marvel:",
        pool: [
          { name: "Loki", aliases: ["loki laufeyson"], pts: 10, label: "Civilian" },
          { name: "Doctor Doom", aliases: ["victor von doom", "dr doom"], pts: 15, label: "Street Hero" },
          { name: "Green Goblin", aliases: ["norman osborn"], pts: 15, label: "Street Hero" },
          { name: "Kang", aliases: ["kang the conqueror"], pts: 30, label: "Avenger" },
          { name: "Annihilus", aliases: [], pts: 60, label: "Cosmic" },
          { name: "Mephisto", aliases: [], pts: 60, label: "Cosmic" },
          { name: "Klaw", aliases: ["ulysses klaue"], pts: 85, label: "Omega" },
          { name: "Gorr", aliases: ["gorr the god butcher"], pts: 85, label: "Omega" },
          { name: "Mad Jim Jaspers", aliases: ["jim jaspers"], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Artifacts & Weapons",
        q: "Name a weapon, relic, or artifact from Marvel:",
        pool: [
          { name: "Mjolnir", aliases: ["thors hammer"], pts: 10, label: "Civilian" },
          { name: "Infinity Gauntlet", aliases: [], pts: 10, label: "Civilian" },
          { name: "Shield", aliases: ["captain americas shield", "vibranium shield"], pts: 15, label: "Street Hero" },
          { name: "Stormbreaker", aliases: [], pts: 15, label: "Street Hero" },
          { name: "Darkhold", aliases: [], pts: 30, label: "Avenger" },
          { name: "Ten Rings", aliases: ["the ten rings"], pts: 30, label: "Avenger" },
          { name: "Cosmic Cube", aliases: ["tesseract"], pts: 60, label: "Cosmic" },
          { name: "All-Black", aliases: ["all black", "all-black the necrosword"], pts: 85, label: "Omega" },
          { name: "Ebony Blade", aliases: [], pts: 85, label: "Omega" },
          { name: "Wand of Watoomb", aliases: [], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Locations & Realms",
        q: "Name a location, planet, or realm from Marvel:",
        pool: [
          { name: "Wakanda", aliases: [], pts: 10, label: "Civilian" },
          { name: "Asgard", aliases: [], pts: 10, label: "Civilian" },
          { name: "Sokovia", aliases: [], pts: 15, label: "Street Hero" },
          { name: "Knowhere", aliases: [], pts: 15, label: "Street Hero" },
          { name: "Krakoa", aliases: [], pts: 30, label: "Avenger" },
          { name: "Latveria", aliases: [], pts: 30, label: "Avenger" },
          { name: "Sakaar", aliases: [], pts: 60, label: "Cosmic" },
          { name: "Negative Zone", aliases: [], pts: 85, label: "Omega" },
          { name: "Weirdworld", aliases: [], pts: 100, label: "ONE ABOVE ALL" },
          { name: "Mojoverse", aliases: [], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Teams & Organizations",
        q: "Name a team, group, or organization in Marvel:",
        pool: [
          { name: "Avengers", aliases: ["the avengers"], pts: 10, label: "Civilian" },
          { name: "X-Men", aliases: ["xmen"], pts: 10, label: "Civilian" },
          { name: "Guardians of the Galaxy", aliases: ["guardians"], pts: 15, label: "Street Hero" },
          { name: "Fantastic Four", aliases: ["ff", "f4"], pts: 15, label: "Street Hero" },
          { name: "S.H.I.E.L.D.", aliases: ["shield"], pts: 30, label: "Avenger" },
          { name: "Hydra", aliases: [], pts: 30, label: "Avenger" },
          { name: "Illuminati", aliases: [], pts: 60, label: "Cosmic" },
          { name: "Alpha Flight", aliases: [], pts: 85, label: "Omega" },
          { name: "Excalibur", aliases: [], pts: 85, label: "Omega" },
          { name: "Nextwave", aliases: ["next wave"], pts: 100, label: "ONE ABOVE ALL" }
        ]
      },
      {
        cat: "Comic Events & Eras",
        q: "Name a major Marvel comic storyline, event, or run:",
        pool: [
          { name: "Civil War", aliases: [], pts: 10, label: "Civilian" },
          { name: "Infinity Gauntlet", aliases: [], pts: 15, label: "Street Hero" },
          { name: "Secret Wars", aliases: [], pts: 15, label: "Street Hero" },
          { name: "House of M", aliases: [], pts: 30, label: "Avenger" },
          { name: "Days of Future Past", aliases: [], pts: 30, label: "Avenger" },
          { name: "Annihilation", aliases: [], pts: 60, label: "Cosmic" },
          { name: "Planet Hulk", aliases: [], pts: 60, label: "Cosmic" },
          { name: "King in Black", aliases: [], pts: 85, label: "Omega" },
          { name: "War of Kings", aliases: [], pts: 85, label: "Omega" },
          { name: "Empyre", aliases: [], pts: 100, label: "ONE ABOVE ALL" },
          { name: "Axiom", aliases: ["ax judgment day", "judgment day"], pts: 100, label: "ONE ABOVE ALL" }
        ]
      }
    ];

    const TOTAL_QUESTIONS = 10;
    const SECONDS_PER_Q = 20.0;

    function getTodayInfo() {
      const now = new Date();
      const y = now.getFullYear();
      const m = String(now.getMonth() + 1).padStart(2, "0");
      const d = String(now.getDate()).padStart(2, "0");
      const dateStr = `${y}-${m}-${d}`;
      const dayNumber = Math.floor(Date.UTC(y, now.getMonth(), now.getDate()) / 86400000);
      return { dateStr, dayNumber };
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

    // Pixelated Iron Man sprite (11 cols x 14 rows)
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
    const PALETTE = {
      R: "#dc2626",
      Y: "#facc15",
      C: "#38bdf8",
      F: "#fb923c"
    };

    const ironCanvas = document.getElementById("ironCanvas");
    const ironCtx = ironCanvas.getContext("2d");

    let altitude = 0.08;
    let altVel = 0;
    let flameBoost = 0.25;
    let lastFlightLabel = "STANDBY";

    function triggerIronFlight(pts, isMiss) {
      if (isMiss) {
        altVel = -0.55;
        flameBoost = 0.05;
        lastFlightLabel = "DROP";
        return;
      }
      const ratio = pts / 100;
      altVel = 0.45 + ratio * 1.65;
      flameBoost = 0.55 + ratio * 1.1;
      lastFlightLabel = pts === 100 ? "ONE ABOVE ALL BOOST!" : `+${pts} PTS FLIGHT`;
    }

    function updateAndDrawIronMan(dt, now) {
      const cruiseAlt = 0.14;
      altVel += (cruiseAlt - altitude) * 2.2 * dt;
      altVel *= Math.pow(0.18, dt);
      altitude = Math.max(0.0, Math.min(0.95, altitude + altVel * dt));
      flameBoost = Math.max(0.2, flameBoost - dt * 0.9);

      const w = ironCanvas.width;
      const h = ironCanvas.height;
      ironCtx.clearRect(0, 0, w, h);

      ironCtx.fillStyle = "rgba(148, 163, 184, 0.18)";
      for (let i = 0; i < 16; i++) {
        const sx = ((i * 97 + now * 0.04) % (w - 20)) + 10;
        const sy = 14 + ((i * 31) % (h - 28));
        ironCtx.fillRect(sx, sy, 2, 2);
      }

      ironCtx.fillStyle = "#1e293b";
      ironCtx.fillRect(0, h - 14, w, 14);

      const px = 4;
      const spriteH = 14 * px;
      const baseX = Math.round(w * 0.22);
      const minY = h - 14 - spriteH;
      const maxY = 10;
      const drawY = Math.round(minY - altitude * (minY - maxY));

      const flameLen = Math.round((2 + flameBoost * 5 + Math.sin(now * 0.03) * 1.5) * px);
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

      const altPct = Math.round((altitude / 0.95) * 100);
      ironCtx.fillStyle = "#94a3b8";
      ironCtx.font = "bold 12px Inter, sans-serif";
      ironCtx.fillText(`IRON MAN ALTITUDE: ${altPct}%`, w - 210, 28);
      ironCtx.fillStyle = altPct >= 75 ? "#e879f9" : "#facc15";
      ironCtx.fillText(`THRUST: ${lastFlightLabel}`, w - 210, 48);
    }

    // SFX
    let sfxEnabled = true;
    let audioCtx = null;

    function playTone(freq, dur, type = "sine", vol = 0.07, endFreq = null) {
      if (!sfxEnabled) return;
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      if (!audioCtx) audioCtx = new AC();
      if (audioCtx.state === "suspended") audioCtx.resume();

      const now = audioCtx.currentTime;
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = type;
      osc.frequency.setValueAtTime(freq, now);
      if (endFreq) osc.frequency.exponentialRampToValueAtTime(Math.max(30, endFreq), now + dur);
      gain.gain.setValueAtTime(vol, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + dur);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(now);
      osc.stop(now + dur);
    }

    function playHitSfx(pts) {
      if (pts === 100) {
        playTone(587.33, 0.14, "triangle", 0.09, 880);
        setTimeout(() => playTone(880, 0.22, "sine", 0.09, 1174.66), 110);
      } else {
        playTone(440 + pts * 2, 0.12, "triangle", 0.06, 660 + pts * 2);
      }
    }

    function playMissSfx() {
      playTone(190, 0.2, "sawtooth", 0.06, 95);
    }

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

      const candidates = [];
      for (const entry of pool) {
        candidates.push({ entry, term: entry.name, isAlias: false });
        for (const al of (entry.aliases || [])) {
          candidates.push({ entry, term: al, isAlias: true });
        }
      }

      for (const c of candidates) {
        const cNorm = normalizeText(c.term);
        if (uNorm === cNorm) {
          const wasTypo = c.isAlias || (userRaw.trim().toLowerCase() !== c.term.toLowerCase());
          return { matched: c.entry, wasTypo };
        }
      }

      let best = null;
      let bestDist = Infinity;
      for (const c of candidates) {
        const cNorm = normalizeText(c.term);
        const dist = levenshtein(uNorm, cNorm);
        const maxTol = cNorm.length >= 7 ? 2 : (cNorm.length >= 4 ? 1 : 0);
        if (dist <= maxTol && dist < bestDist) {
          bestDist = dist;
          best = c.entry;
        }
      }

      if (best) {
        return { matched: best, wasTypo: true };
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
    let usedSet = new Set();
    let history = [];
    let timeLeft = SECONDS_PER_Q;
    let locked = true;
    let lastTick = performance.now();

    function showView(name) {
      document.getElementById("lobbyView").classList.toggle("hidden", name !== "lobby");
      document.getElementById("gameView").classList.toggle("hidden", name !== "game");
      document.getElementById("endView").classList.toggle("hidden", name !== "end");
    }

    function openLobby() {
      const { dateStr } = getTodayInfo();
      document.getElementById("hudDaily").textContent = `Daily: ${dateStr}`;
      locked = true;
      altitude = 0.08;
      altVel = 0;
      lastFlightLabel = "STANDBY";
      document.getElementById("hudQ").textContent = "Question: 0 / 10";
      document.getElementById("hudTime").textContent = "Time: 20.0s";
      document.getElementById("hudScore").textContent = "Points: 0";
      showView("lobby");
    }

    // Builds a fresh 10-question deck unique to today's date
    function buildDailyDeck() {
      const { dayNumber } = getTodayInfo();
      const rng = seededRandom(dayNumber * 2654435761);
      const poolCopy = [...MARVEL_QUESTIONS];
      for (let i = poolCopy.length - 1; i > 0; i--) {
        const j = Math.floor(rng() * (i + 1));
        [poolCopy[i], poolCopy[j]] = [poolCopy[j], poolCopy[i]];
      }
      const out = [];
      for (let i = 0; i < TOTAL_QUESTIONS; i++) {
        out.push(poolCopy[i % poolCopy.length]);
      }
      return out;
    }

    function updateUsedBar() {
      const el = document.getElementById("usedAnswersBar");
      if (usedSet.size === 0) {
        el.innerHTML = "Used this round: <strong>none yet</strong>";
      } else {
        el.innerHTML = `Used this round: <strong>${Array.from(usedSet).join(", ")}</strong>`;
      }
    }

    function startRound() {
      const { dateStr } = getTodayInfo();
      document.getElementById("hudDaily").textContent = `Daily: ${dateStr}`;
      deck = buildDailyDeck();
      qIndex = 0;
      score = 0;
      hits = 0;
      oaaHits = 0;
      usedSet = new Set();
      history = [];
      altitude = 0.08;
      altVel = 0;
      lastFlightLabel = "READY";
      updateUsedBar();
      highlightTier(-1);
      document.getElementById("feedbackBox").textContent = `Daily set (${dateStr}) loaded. Type your answer and press Enter.`;
      showView("game");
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

    function advanceQuestion(record) {
      history.push(record);
      locked = true;
      qIndex++;
      setTimeout(loadQuestion, 1250);
    }

    function submitAnswer(isTimeout = false, isSkip = false) {
      if (locked || qIndex >= TOTAL_QUESTIONS) return;

      const item = deck[qIndex];
      const raw = document.getElementById("ansInput").value;
      const fb = document.getElementById("feedbackBox");

      if (isTimeout || isSkip) {
        playMissSfx();
        triggerIronFlight(0, true);
        const reason = isTimeout ? "Time's up (20s)." : "Skipped question.";
        fb.innerHTML = `<span class="bad">${reason}</span> +0 pts.`;
        advanceQuestion({
          qNum: qIndex + 1,
          cat: item.cat,
          label: isTimeout ? "Timed Out" : "Skipped",
          answer: "—",
          pts: 0
        });
        return;
      }

      const res = evaluateMarvelAnswer(raw, item.pool);
      if (res) {
        const canonicalKey = normalizeText(res.matched.name);
        if (usedSet.has(canonicalKey)) {
          playMissSfx();
          fb.innerHTML = `<span class="warn">"${res.matched.name}" was already used this round.</span> Pick a different answer.`;
          document.getElementById("ansInput").value = "";
          document.getElementById("ansInput").focus();
          return;
        }

        usedSet.add(canonicalKey);
        updateUsedBar();

        const pts = res.matched.pts;
        score += pts;
        hits++;
        if (pts === 100) oaaHits++;
        highlightTier(pts);
        playHitSfx(pts);
        triggerIronFlight(pts, false);
        document.getElementById("hudScore").textContent = `Points: ${score}`;

        const badgeClass = pts === 100 ? "oaa-txt" : "ok";
        const fixHtml = res.wasTypo
          ? `<span class="fix-tag">Matched as: ${res.matched.name}</span>`
          : "";

        fb.innerHTML = `<span class="${badgeClass}">+${pts} pts (${res.matched.label})</span> — <strong>${res.matched.name}</strong> ${fixHtml}`;
        advanceQuestion({
          qNum: qIndex + 1,
          cat: item.cat,
          label: res.matched.label,
          answer: res.matched.name,
          pts
        });
      } else {
        playMissSfx();
        triggerIronFlight(0, true);
        fb.innerHTML = `<span class="warn">No valid match in pool.</span> +0 pts.`;
        advanceQuestion({
          qNum: qIndex + 1,
          cat: item.cat,
          label: "No Match",
          answer: raw.trim() || "—",
          pts: 0
        });
      }
    }

    function finishRound() {
      locked = true;
      showView("end");
      document.getElementById("endStats").textContent =
        `Valid Answers: ${hits} / ${TOTAL_QUESTIONS} • ONE ABOVE ALL (100 pts): ${oaaHits}× • Total Score: ${score} pts.`;

      const list = document.getElementById("historyList");
      list.innerHTML = "";
      for (const h of history) {
        const row = document.createElement("div");
        row.className = "hist-item";
        const ptsClass = h.pts === 100 ? "oaa-txt" : (h.pts > 0 ? "ok" : "bad");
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
    document.getElementById("btnRestart").addEventListener("click", startRound);
    document.getElementById("btnSubmit").addEventListener("click", () => submitAnswer(false, false));
    document.getElementById("btnSkip").addEventListener("click", () => submitAnswer(false, true));
    document.getElementById("ansInput").addEventListener("keydown", (e) => {
      if (e.key === "Enter") submitAnswer(false, false);
    });
    document.getElementById("btnSound").addEventListener("click", () => {
      sfxEnabled = !sfxEnabled;
      document.getElementById("btnSound").textContent = sfxEnabled ? "SFX: ON" : "SFX: OFF";
    });

    function loop(now) {
      requestAnimationFrame(loop);
      const dt = Math.min(0.1, (now - lastTick) / 1000);
      lastTick = now;

      const inGame = !document.getElementById("gameView").classList.contains("hidden");
      if (inGame) {
        updateAndDrawIronMan(dt, now);
        if (!locked && qIndex < TOTAL_QUESTIONS) {
          timeLeft = Math.max(0, timeLeft - dt);
          document.getElementById("hudTime").textContent = `Time: ${timeLeft.toFixed(1)}s`;
          document.getElementById("timerBar").style.width = `${(timeLeft / SECONDS_PER_Q) * 100}%`;
          if (timeLeft <= 0) {
            submitAnswer(true, false);
          }
        }
      }
    }

    openLobby();
    requestAnimationFrame(loop);
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
