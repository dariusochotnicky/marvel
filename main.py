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
    .locked-note {
      color: #fbbf24;
      font-weight: 700;
      margin-top: 12px;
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
      height: 185px;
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
    .btn.gold:disabled {
      opacity: 0.45;
      cursor: not-allowed;
    }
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
        <div class="badge" id="hudDaily">Daily: ---</div>
        <div class="badge" id="hudQ">Question: 0 / 10</div>
        <div class="badge" id="hudTime">Time: 20.0s</div>
        <div class="badge" id="hudScore">Points: 0</div>
        <button id="btnLobby" class="icon-btn" type="button">Lobby</button>
        <button id="btnSound" class="icon-btn" type="button">SFX: ON</button>
      </div>
    </div>

    <div id="lobbyView" class="lobby-box">
      <h1>Welcome to MAVELLION</h1>
      <p class="lobby-sub">
        Massive Marvel character roster across MCU, Sonyverse, Fox X-Men, and comics.
        Rarer answers launch Iron Man higher with a big camera zoom-in.
      </p>

      <div class="lobby-rules">
        <div class="rule-card">
          <strong>Once Per Day • 10 Qs</strong>
          Each daily lineup can only be played once. Come back tomorrow for a fresh set.
        </div>
        <div class="rule-card">
          <strong>6 Rarity Tiers</strong>
          10 • 15 • 30 • 60 • 85 • <strong>100 pts ONE ABOVE ALL</strong>. No repeats per round.
        </div>
        <div class="rule-card">
          <strong>Retry on Wrong Answer</strong>
          Wrong entries don't waste the question — you get "Wrong answer, try again!" while time runs.
        </div>
      </div>

      <button id="btnStartRound" class="btn gold" type="button" style="padding:14px 28px;font-size:1rem;">
        Start Today's Round
      </button>
      <div id="lobbyLockedMsg" class="locked-note hidden"></div>
    </div>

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
        <canvas id="ironCanvas" width="760" height="185"></canvas>
      </div>

      <div class="q-card">
        <div class="q-meta" id="qCategory">Marvel Characters • Question 1 / 10</div>
        <div class="q-text" id="qPrompt">Loading question...</div>
        <div class="input-group">
          <input id="ansInput" type="text" placeholder="Type a Marvel character..." autocomplete="off" />
          <button id="btnSubmit" class="btn gold" type="button">Submit</button>
          <button id="btnSkip" class="btn ghost" type="button">Skip</button>
        </div>
      </div>

      <div class="feedback" id="feedbackBox">Ready. Type a Marvel character and press Enter.</div>
      <div class="used-bar" id="usedAnswersBar">Used this round: <strong>none yet</strong></div>
    </div>

    <div id="endView" class="summary-box hidden">
      <div class="summary-head">
        <h2>MAVELLION Daily Run Complete (10 / 10)</h2>
        <p id="endStats"></p>
        <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;">
          <button id="btnEndLobby" class="btn gold" type="button">Back to Lobby</button>
        </div>
      </div>
      <div id="historyList" class="history-list"></div>
    </div>
  </div>

  <script>
    const TIER_META = {
      10: "Civilian",
      15: "Street Hero",
      30: "Avenger",
      60: "Cosmic",
      85: "Omega",
      100: "ONE ABOVE ALL"
    };

    // Dedicated Marvel Characters database (can be moved to its own GitHub repo and fetched via URL if desired)
    const MARVEL_CHARACTERS_DB = [
      // 10 pts - Civilian / Mainstream icons
      { name: "Iron Man", aliases: ["tony stark", "ironman"], pts: 10 },
      { name: "Spider-Man", aliases: ["spiderman", "peter parker", "miles morales"], pts: 10 },
      { name: "Captain America", aliases: ["steve rogers", "cap", "sam wilson"], pts: 10 },
      { name: "Thor", aliases: ["thor odinson"], pts: 10 },
      { name: "Hulk", aliases: ["bruce banner", "the hulk"], pts: 10 },
      { name: "Black Widow", aliases: ["natasha romanoff"], pts: 10 },
      { name: "Wolverine", aliases: ["logan", "james howlett"], pts: 10 },
      { name: "Deadpool", aliases: ["wade wilson"], pts: 10 },
      { name: "Magneto", aliases: ["erik lehnsherr", "max eisenhardt"], pts: 10 },
      { name: "Loki", aliases: ["loki laufeyson"], pts: 10 },
      { name: "Thanos", aliases: [], pts: 10 },
      { name: "Groot", aliases: ["baby groot", "teen groot"], pts: 10 },
      { name: "Venom", aliases: ["eddie brock"], pts: 10 },

      // 15 pts - Street Hero / Widely known
      { name: "Daredevil", aliases: ["matt murdock"], pts: 15 },
      { name: "Moon Knight", aliases: ["marc spector", "steven grant", "jake lockley"], pts: 15 },
      { name: "Doctor Strange", aliases: ["stephen strange", "dr strange"], pts: 15 },
      { name: "Scarlet Witch", aliases: ["wanda maximoff", "wanda"], pts: 15 },
      { name: "Hawkeye", aliases: ["clint barton"], pts: 15 },
      { name: "Vision", aliases: ["the vision"], pts: 15 },
      { name: "Storm", aliases: ["ororo munroe"], pts: 15 },
      { name: "Nightcrawler", aliases: ["kurt wagner"], pts: 15 },
      { name: "Mystique", aliases: ["raven darkholme"], pts: 15 },
      { name: "Professor X", aliases: ["charles xavier", "professor xavier"], pts: 15 },
      { name: "Cyclops", aliases: ["scott summers"], pts: 15 },
      { name: "Jean Grey", aliases: ["phoenix", "dark phoenix"], pts: 15 },
      { name: "Beast", aliases: ["hank mccoy"], pts: 15 },
      { name: "Colossus", aliases: ["piotr rasputin", "peter rasputin"], pts: 15 },
      { name: "Rogue", aliases: ["anna marie"], pts: 15 },
      { name: "Gambit", aliases: ["remy lebeau"], pts: 15 },
      { name: "Ant-Man", aliases: ["ant man", "scott lang", "hank pym"], pts: 15 },
      { name: "Black Panther", aliases: ["t'challa", "tchalla", "shuri"], pts: 15 },
      { name: "Star-Lord", aliases: ["star lord", "peter quill"], pts: 15 },
      { name: "Gamora", aliases: [], pts: 15 },
      { name: "Nebula", aliases: [], pts: 15 },
      { name: "Drax", aliases: ["drax the destroyer"], pts: 15 },
      { name: "Rocket Raccoon", aliases: ["rocket"], pts: 15 },
      { name: "Nick Fury", aliases: ["fury"], pts: 15 },
      { name: "Winter Soldier", aliases: ["bucky barnes", "bucky"], pts: 15 },
      { name: "Falcon", aliases: ["sam wilson"], pts: 15 },
      { name: "War Machine", aliases: ["rhodey", "james rhodes"], pts: 15 },
      { name: "Doctor Doom", aliases: ["victor von doom", "dr doom", "doom"], pts: 15 },
      { name: "Green Goblin", aliases: ["norman osborn"], pts: 15 },
      { name: "Doctor Octopus", aliases: ["doc ock", "otto octavius"], pts: 15 },
      { name: "Kingpin", aliases: ["wilson fisk"], pts: 15 },
      { name: "Punisher", aliases: ["frank castle"], pts: 15 },
      { name: "Galactus", aliases: ["galan"], pts: 15 },
      { name: "Silver Surfer", aliases: ["norrin radd", "shalla-bal"], pts: 15 },

      // 30 pts - Avenger / Strong supporting & franchise characters
      { name: "Ironheart", aliases: ["iron heart", "riri williams"], pts: 30 },
      { name: "Maria Hill", aliases: [], pts: 30 },
      { name: "William Stryker", aliases: ["stryker", "colonel stryker"], pts: 30 },
      { name: "Scream", aliases: ["donna diego", "patricia robertson", "andi benton"], pts: 30 },
      { name: "Shang-Chi", aliases: ["shang chi", "shaun"], pts: 30 },
      { name: "Kate Bishop", aliases: [], pts: 30 },
      { name: "Wasp", aliases: ["janet van dyne", "nadia van dyne", "hope van dyne"], pts: 30 },
      { name: "Magik", aliases: ["illyana rasputin", "magik darkchylde"], pts: 30 },
      { name: "Quicksilver", aliases: ["pietro maximoff", "peter maximoff"], pts: 30 },
      { name: "Cable", aliases: ["nathan summers"], pts: 30 },
      { name: "Nova", aliases: ["richard rider", "sam alexander"], pts: 30 },
      { name: "Ego", aliases: ["ego the living planet"], pts: 30 },
      { name: "Kang", aliases: ["kang the conqueror", "nathaniel richards"], pts: 30 },
      { name: "Carnage", aliases: ["cletus kasady"], pts: 30 },
      { name: "Morbius", aliases: ["michael morbius"], pts: 30 },
      { name: "Riot", aliases: ["drake"], pts: 30 },
      { name: "Mantis", aliases: [], pts: 30 },
      { name: "Yondu", aliases: ["yondu udonta"], pts: 30 },
      { name: "Odin", aliases: ["odin borson"], pts: 30 },
      { name: "Hela", aliases: ["hela odinsdottir"], pts: 30 },
      { name: "Valkyrie", aliases: ["brunnhilde"], pts: 30 },
      { name: "Heimdall", aliases: [], pts: 30 },
      { name: "Wong", aliases: [], pts: 30 },
      { name: "America Chavez", aliases: ["miss america"], pts: 30 },
      { name: "Ms. Marvel", aliases: ["ms marvel", "kamala khan"], pts: 30 },
      { name: "Captain Marvel", aliases: ["carol danvers"], pts: 30 },
      { name: "She-Hulk", aliases: ["she hulk", "jennifer walters"], pts: 30 },
      { name: "Abomination", aliases: ["emil blonsky"], pts: 30 },
      { name: "Ultron", aliases: [], pts: 30 },
      { name: "Electro", aliases: ["max dillon"], pts: 30 },
      { name: "Sandman", aliases: ["flint marko", "william baker"], pts: 30 },
      { name: "Lizard", aliases: ["curt connors", "the lizard"], pts: 30 },
      { name: "Rhino", aliases: ["aleksei sytsevich"], pts: 30 },
      { name: "Mysterio", aliases: ["quentin beck"], pts: 30 },
      { name: "Vulture", aliases: ["adrian toomes"], pts: 30 },
      { name: "Jessica Jones", aliases: [], pts: 30 },
      { name: "Luke Cage", aliases: ["power man"], pts: 30 },
      { name: "Iron Fist", aliases: ["danny rand"], pts: 30 },
      { name: "Ghost Rider", aliases: ["johnny blaze", "robbie reyes", "danny ketch"], pts: 30 },
      { name: "Blade", aliases: ["eric brooks"], pts: 30 },
      { name: "Iceman", aliases: ["bobby drake"], pts: 30 },
      { name: "Angel", aliases: ["archangel", "warren worthington"], pts: 30 },
      { name: "Kitty Pryde", aliases: ["shadowcat", "kate pryde"], pts: 30 },
      { name: "Jubilee", aliases: ["jubilation lee"], pts: 30 },
      { name: "Emma Frost", aliases: ["white queen"], pts: 30 },
      { name: "Sabretooth", aliases: ["victor creed"], pts: 30 },
      { name: "Apocalypse", aliases: ["en sabah nur"], pts: 30 },
      { name: "Zemo", aliases: ["helmut zemo", "baron zemo"], pts: 30 },
      { name: "Yelena Belova", aliases: ["yelena"], pts: 30 },
      { name: "Red Guardian", aliases: ["alexei shostakov"], pts: 30 },
      { name: "Taskmaster", aliases: ["antonia dreykov"], pts: 30 },
      { name: "Okoye", aliases: [], pts: 30 },
      { name: "Killmonger", aliases: ["erik killmonger", "n'jadaka"], pts: 30 },
      { name: "M'Baku", aliases: ["mbaku"], pts: 30 },

      // 60 pts - Cosmic / Niche characters
      { name: "Sentry", aliases: ["robert reynolds", "bob reynolds", "the void"], pts: 60 },
      { name: "Beta Ray Bill", aliases: ["bill"], pts: 60 },
      { name: "Agatha Harkness", aliases: ["agatha"], pts: 60 },
      { name: "Legion", aliases: ["david haller"], pts: 60 },
      { name: "X-23", aliases: ["laura kinney", "laura"], pts: 60 },
      { name: "Wonder Man", aliases: ["simon williams"], pts: 60 },
      { name: "Knull", aliases: [], pts: 60 },
      { name: "Annihilus", aliases: [], pts: 60 },
      { name: "Mephisto", aliases: [], pts: 60 },
      { name: "Toxin", aliases: ["patrick mulligan"], pts: 60 },
      { name: "Shriek", aliases: ["frances barrison"], pts: 60 },
      { name: "Adam Warlock", aliases: ["warlock"], pts: 60 },
      { name: "High Evolutionary", aliases: ["herbert wyndham"], pts: 60 },
      { name: "The Collector", aliases: ["collector", "taneleer tivan"], pts: 60 },
      { name: "The Grandmaster", aliases: ["grandmaster", "en dwihi gast"], pts: 60 },
      { name: "Dormammu", aliases: [], pts: 60 },
      { name: "Sylvie", aliases: [], pts: 60 },
      { name: "Mobius", aliases: ["mobius m. mobius", "mobius m mobius"], pts: 60 },
      { name: "Namor", aliases: ["namor mckenzie", "sub-mariner"], pts: 60 },
      { name: "Bishop", aliases: ["lucas bishop"], pts: 60 },
      { name: "Forge", aliases: [], pts: 60 },
      { name: "Havok", aliases: ["alex summers"], pts: 60 },
      { name: "Polaris", aliases: ["lorna dane"], pts: 60 },
      { name: "Mister Sinister", aliases: ["sinister", "nathaniel essex"], pts: 60 },
      { name: "Nimrod", aliases: [], pts: 60 },
      { name: "Anti-Venom", aliases: ["flash thompson", "agent venom"], pts: 60 },
      { name: "Spider-Gwen", aliases: ["ghost-spider", "gwen stacy"], pts: 60 },
      { name: "Spider-Man 2099", aliases: ["miguel o'hara", "miguel ohara"], pts: 60 },
      { name: "Spider-Ham", aliases: ["peter porker"], pts: 60 },
      { name: "Peni Parker", aliases: ["sp//dr"], pts: 60 },
      { name: "Spider-Punk", aliases: ["hobart brown", "hobie brown"], pts: 60 },
      { name: "Korg", aliases: [], pts: 60 },
      { name: "Miek", aliases: [], pts: 60 },
      { name: "Surtur", aliases: [], pts: 60 },
      { name: "Ronan", aliases: ["ronan the accuser"], pts: 60 },
      { name: "Monica Rambeau", aliases: ["photon", "spectrum"], pts: 60 },
      { name: "MODOK", aliases: ["m.o.d.o.k.", "darren cross"], pts: 60 },
      { name: "Wiccan", aliases: ["billy kaplan"], pts: 60 },
      { name: "Speed", aliases: ["tommy shepherd"], pts: 60 },
      { name: "Hulkling", aliases: ["teddy altman"], pts: 60 },

      // 85 pts - Omega / Ultra Niche characters
      { name: "Molecule Man", aliases: ["owen reece"], pts: 85 },
      { name: "Blue Marvel", aliases: ["adam brashear"], pts: 85 },
      { name: "The Living Tribunal", aliases: ["living tribunal"], pts: 85 },
      { name: "Eternity", aliases: [], pts: 85 },
      { name: "He Who Remains", aliases: [], pts: 85 },
      { name: "Arishem", aliases: ["arishem the judge"], pts: 85 },
      { name: "Tigra", aliases: ["greer nelson"], pts: 85 },
      { name: "Sersi", aliases: [], pts: 85 },
      { name: "Fantomex", aliases: [], pts: 85 },
      { name: "Caliban", aliases: [], pts: 85 },
      { name: "Blink", aliases: ["clarice ferguson"], pts: 85 },
      { name: "Madame Web", aliases: ["cassandra webb"], pts: 85 },
      { name: "Kraven", aliases: ["kraven the hunter", "sergei kravinov"], pts: 85 },
      { name: "Klaw", aliases: ["ulysses klaue"], pts: 85 },
      { name: "Gorr", aliases: ["gorr the god butcher"], pts: 85 },
      { name: "Ikaris", aliases: [], pts: 85 },
      { name: "Thena", aliases: [], pts: 85 },
      { name: "Gilgamesh", aliases: [], pts: 85 },
      { name: "Kingo", aliases: [], pts: 85 },
      { name: "Druig", aliases: [], pts: 85 },
      { name: "Makkari", aliases: [], pts: 85 },
      { name: "Clea", aliases: ["clea strange"], pts: 85 },
      { name: "Hercules", aliases: [], pts: 85 },
      { name: "Ares", aliases: [], pts: 85 },
      { name: "Zeus", aliases: [], pts: 85 },
      { name: "Kid Omega", aliases: ["quentin quire"], pts: 85 },
      { name: "Mirage", aliases: ["dani moonstar", "danielle moonstar"], pts: 85 },
      { name: "Sunspot", aliases: ["roberto da costa"], pts: 85 },
      { name: "Cannonball", aliases: ["sam guthrie"], pts: 85 },
      { name: "Wolfsbane", aliases: ["rahne sinclair"], pts: 85 },
      { name: "Warlock", aliases: ["doug ramsey", "cypher"], pts: 85 },
      { name: "Nico Minoru", aliases: ["sister grimm"], pts: 85 },
      { name: "Elektra", aliases: ["elektra nachios"], pts: 85 },
      { name: "Bullseye", aliases: ["benjamin poindexter"], pts: 85 },
      { name: "U.S. Agent", aliases: ["us agent", "john walker"], pts: 85 },
      { name: "The Leader", aliases: ["leader", "samuel sterns"], pts: 85 },
      { name: "Red Hulk", aliases: ["thunderbolt ross", "ross"], pts: 85 },
      { name: "Sleeper", aliases: [], pts: 85 },
      { name: "Hybrid", aliases: [], pts: 85 },
      { name: "Hobgoblin", aliases: ["roderick kingsley"], pts: 85 },
      { name: "Prowler", aliases: ["aaron davis", "hobart brown"], pts: 85 },

      // 100 pts - ONE ABOVE ALL (deepest / rarest picks)
      { name: "ForgetMeNot", aliases: ["forget me not", "xabi"], pts: 100 },
      { name: "Doop", aliases: [], pts: 100 },
      { name: "The One Above All", aliases: ["one above all", "toaa"], pts: 100 },
      { name: "The One Below All", aliases: ["one below all", "toba"], pts: 100 },
      { name: "Mad Jim Jaspers", aliases: ["jim jaspers"], pts: 100 },
      { name: "Deathcry", aliases: [], pts: 100 },
      { name: "Glob Herman", aliases: ["robert herman"], pts: 100 },
      { name: "Cipher", aliases: ["alisa tager"], pts: 100 },
      { name: "Madisynn", aliases: [], pts: 100 },
      { name: "Wongers", aliases: [], pts: 100 },
      { name: "Mrs. Chen", aliases: ["mrs chen"], pts: 100 },
      { name: "Vermin", aliases: ["edward whelan"], pts: 100 },
      { name: "Beak", aliases: ["barnell bohusk"], pts: 100 },
      { name: "Darwin", aliases: ["armando munoz"], pts: 100 },
      { name: "Armor", aliases: ["hisako ichiki"], pts: 100 },
      { name: "Boom-Boom", aliases: ["boom boom", "tabitha smith"], pts: 100 },
      { name: "Stature", aliases: ["cassie lang"], pts: 100 },
      { name: "Patriot", aliases: ["eli bradley"], pts: 100 },
      { name: "Karolina Dean", aliases: [], pts: 100 },
      { name: "The Hood", aliases: ["hood", "parker robbins"], pts: 100 },
      { name: "Klyntar", aliases: [], pts: 100 }
    ];

    const QUESTION_PROMPTS = [
      { cat: "Marvel Characters", q: "Name a Marvel character (rarer = higher tier & bigger Iron Man boost):" },
      { cat: "MCU & Film Characters", q: "Name a character from MCU movies or series:" },
      { cat: "Comics & Deep Cuts", q: "Name a character from Marvel comics:" },
      { cat: "Mutants & X-Universe", q: "Name a mutant or character from the X-Men universe:" },
      { cat: "Sonyverse & Symbiotes", q: "Name a Spider-Man, Venom, or symbiote character:" },
      { cat: "Cosmic & Mythic", q: "Name a cosmic being, god, or mythic character in Marvel:" },
      { cat: "Villains & Anti-Heroes", q: "Name a Marvel villain or anti-hero:" },
      { cat: "Heroes & Allies", q: "Name a Marvel hero or ally:" },
      { cat: "Multiverse & Variants", q: "Name a character or variant across the Marvel multiverse:" },
      { cat: "Street & Team Roster", q: "Name any character tied to Marvel teams or street-level lore:" }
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

    function getDailyStorageKey(dateStr) {
      return `mavellion_played_${dateStr}`;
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

    // Strong zoom & altitude response per answer
    let altitude = 0.08;
    let altVel = 0;
    let flameBoost = 0.25;
    let cameraZoom = 1.0;
    let targetZoom = 1.0;
    let lastFlightLabel = "STANDBY";

    function triggerIronFlight(pts, isMiss) {
      if (isMiss) {
        altVel = -0.55;
        flameBoost = 0.06;
        targetZoom = 1.0;
        lastFlightLabel = "RETRY / DROP";
        return;
      }
      const ratio = pts / 100;
      altVel = 0.75 + ratio * 2.15;
      flameBoost = 0.8 + ratio * 1.4;
      // Big zoom-in directly on Iron Man: ~1.65x for low tier up to ~2.65x for ONE ABOVE ALL
      targetZoom = 1.65 + ratio * 1.0;
      lastFlightLabel = pts === 100 ? "ONE ABOVE ALL MAX ZOOM!" : `+${pts} PTS ZOOM FLIGHT`;
    }

    function updateAndDrawIronMan(dt, now) {
      const cruiseAlt = 0.14;
      altVel += (cruiseAlt - altitude) * 2.0 * dt;
      altVel *= Math.pow(0.2, dt);
      altitude = Math.max(0.0, Math.min(0.95, altitude + altVel * dt));
      flameBoost = Math.max(0.2, flameBoost - dt * 0.75);

      // Hold the big zoom briefly and smoothly ease back out
      targetZoom += (1.0 - targetZoom) * 0.85 * dt;
      cameraZoom += (targetZoom - cameraZoom) * 8.5 * dt;

      const w = ironCanvas.width;
      const h = ironCanvas.height;
      ironCtx.clearRect(0, 0, w, h);

      const px = 5;
      const spriteW = 11 * px;
      const spriteH = 14 * px;
      const baseX = Math.round(w * 0.25);
      const minY = h - 16 - spriteH;
      const maxY = 12;
      const drawY = Math.round(minY - altitude * (minY - maxY));

      const focusX = baseX + spriteW * 0.5;
      const focusY = drawY + spriteH * 0.5;

      ironCtx.save();
      ironCtx.translate(focusX, focusY);
      ironCtx.scale(cameraZoom, cameraZoom);
      ironCtx.translate(-focusX, -focusY);

      ironCtx.fillStyle = "rgba(148, 163, 184, 0.2)";
      for (let i = 0; i < 20; i++) {
        const sx = ((i * 97 + now * 0.04) % (w - 20)) + 10;
        const sy = 14 + ((i * 31) % (h - 28));
        ironCtx.fillRect(sx, sy, 2, 2);
      }

      ironCtx.fillStyle = "#1e293b";
      ironCtx.fillRect(-200, h - 16, w + 400, 40);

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

      const altPct = Math.round((altitude / 0.95) * 100);
      ironCtx.fillStyle = "#94a3b8";
      ironCtx.font = "bold 12px Inter, sans-serif";
      ironCtx.fillText(`IRON MAN ALTITUDE: ${altPct}%  |  ZOOM: ${cameraZoom.toFixed(2)}x`, w - 275, 28);
      ironCtx.fillStyle = altPct >= 75 ? "#e879f9" : "#facc15";
      ironCtx.fillText(`THRUST: ${lastFlightLabel}`, w - 275, 48);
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

    const CHARACTER_CANDIDATES = [];
    for (const entry of MARVEL_CHARACTERS_DB) {
      CHARACTER_CANDIDATES.push({ name: entry.name, pts: entry.pts, term: entry.name, isAlias: false });
      for (const al of (entry.aliases || [])) {
        CHARACTER_CANDIDATES.push({ name: entry.name, pts: entry.pts, term: al, isAlias: true });
      }
    }

    function evaluateCharacterAnswer(userRaw) {
      const uNorm = normalizeText(userRaw);
      if (!uNorm) return null;

      for (const c of CHARACTER_CANDIDATES) {
        if (uNorm === normalizeText(c.term)) {
          return {
            name: c.name,
            pts: c.pts,
            label: TIER_META[c.pts],
            wasTypo: c.isAlias || (userRaw.trim().toLowerCase() !== c.term.toLowerCase())
          };
        }
      }

      let best = null;
      let bestDist = Infinity;
      for (const c of CHARACTER_CANDIDATES) {
        const cNorm = normalizeText(c.term);
        const dist = levenshtein(uNorm, cNorm);
        const maxTol = cNorm.length >= 7 ? 2 : (cNorm.length >= 4 ? 1 : 0);
        if (dist > 0 && dist <= maxTol && dist < bestDist) {
          bestDist = dist;
          best = c;
        }
      }

      if (best) {
        return {
          name: best.name,
          pts: best.pts,
          label: TIER_META[best.pts],
          wasTypo: true
        };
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

    function refreshLobbyDailyState() {
      const { dateStr } = getTodayInfo();
      document.getElementById("hudDaily").textContent = `Daily: ${dateStr}`;
      const startBtn = document.getElementById("btnStartRound");
      const msgEl = document.getElementById("lobbyLockedMsg");

      if (hasPlayedToday(dateStr)) {
        startBtn.disabled = true;
        startBtn.textContent = "Already Played Today";
        msgEl.classList.remove("hidden");
        msgEl.textContent = `You have already completed today's (${dateStr}) MAVELLION run. Replay is locked until tomorrow.`;
      } else {
        startBtn.disabled = false;
        startBtn.textContent = "Start Today's Round";
        msgEl.classList.add("hidden");
        msgEl.textContent = "";
      }
    }

    function openLobby() {
      locked = true;
      altitude = 0.08;
      altVel = 0;
      cameraZoom = 1.0;
      targetZoom = 1.0;
      lastFlightLabel = "STANDBY";
      document.getElementById("hudQ").textContent = "Question: 0 / 10";
      document.getElementById("hudTime").textContent = "Time: 20.0s";
      document.getElementById("hudScore").textContent = "Points: 0";
      refreshLobbyDailyState();
      showView("lobby");
    }

    function buildDailyDeck() {
      const { dayNumber } = getTodayInfo();
      const rng = seededRandom(dayNumber * 2654435761);
      const poolCopy = [...QUESTION_PROMPTS];
      for (let i = poolCopy.length - 1; i > 0; i--) {
        const j = Math.floor(rng() * (i + 1));
        [poolCopy[i], poolCopy[j]] = [poolCopy[j], poolCopy[i]];
      }
      return poolCopy.slice(0, TOTAL_QUESTIONS);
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
      if (hasPlayedToday(dateStr)) {
        openLobby();
        return;
      }
      deck = buildDailyDeck();
      qIndex = 0;
      score = 0;
      hits = 0;
      oaaHits = 0;
      usedSet = new Set();
      history = [];
      altitude = 0.08;
      altVel = 0;
      cameraZoom = 1.0;
      targetZoom = 1.0;
      lastFlightLabel = "READY";
      updateUsedBar();
      highlightTier(-1);
      document.getElementById("feedbackBox").textContent = `Daily set (${dateStr}) loaded. Type a Marvel character and press Enter.`;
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

      const res = evaluateCharacterAnswer(raw);
      if (res) {
        const canonicalKey = normalizeText(res.name);
        if (usedSet.has(canonicalKey)) {
          playMissSfx();
          triggerIronFlight(0, true);
          fb.innerHTML = `<span class="warn">"${res.name}" was already used this round.</span> Try another character.`;
          document.getElementById("ansInput").value = "";
          document.getElementById("ansInput").focus();
          return;
        }

        usedSet.add(canonicalKey);
        updateUsedBar();

        const pts = res.pts;
        score += pts;
        hits++;
        if (pts === 100) oaaHits++;
        highlightTier(pts);
        playHitSfx(pts);
        triggerIronFlight(pts, false);
        document.getElementById("hudScore").textContent = `Points: ${score}`;

        const badgeClass = pts === 100 ? "oaa-txt" : "ok";
        const fixHtml = res.wasTypo
          ? `<span class="fix-tag">Matched as: ${res.name}</span>`
          : "";

        fb.innerHTML = `<span class="${badgeClass}">+${pts} pts (${res.label})</span> — <strong>${res.name}</strong> ${fixHtml}`;
        advanceQuestion({
          qNum: qIndex + 1,
          cat: item.cat,
          label: res.label,
          answer: res.name,
          pts
        });
      } else {
        playMissSfx();
        triggerIronFlight(0, true);
        fb.innerHTML = `<span class="bad">Wrong answer, try again!</span>`;
        const inp = document.getElementById("ansInput");
        inp.select();
        inp.focus();
      }
    }

    function finishRound() {
      locked = true;
      const { dateStr } = getTodayInfo();
      const summaryText = `Valid Answers: ${hits} / ${TOTAL_QUESTIONS} • ONE ABOVE ALL (100 pts): ${oaaHits}× • Total Score: ${score} pts.`;
      savePlayedToday(dateStr, { hits, oaaHits, score, history });

      showView("end");
      document.getElementById("endStats").textContent = summaryText;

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
