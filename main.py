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

    /* Lobby */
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

    /* Clean Half-Screen Game Layout */
    .game-arena {
      display: flex;
      flex-direction: column;
      gap: 14px;
      min-height: 76vh;
    }
    .flight-half {
      flex: 1;
      min-height: 36vh;
      background: #050912;
      border: 1px solid rgba(148, 163, 184, 0.22);
      border-radius: 18px;
      overflow: hidden;
      position: relative;
    }
    #ironCanvas {
      width: 100%;
      height: 100%;
      min-height: 240px;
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
      font-size: 0.85rem;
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
      font-size: 0.9rem;
      font-weight: 700;
    }
    .ok { color: #4ade80; }
    .oaa-txt { color: #e879f9; font-weight: 900; }
    .bad { color: #f87171; }
    .warn { color: #fbbf24; }

    /* End Summary */
    .summary-box {
      padding: 10px 4px;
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

    <!-- LOBBY -->
    <div id="lobbyView" class="lobby-box">
      <h1>MAVELLION</h1>
      <p class="lobby-sub">
        10 questions, 20 seconds each. Rarer Marvel answers blast Iron Man higher with a big zoom-in.
      </p>
      <button id="btnStartRound" class="btn gold" type="button">Start Round</button>
      <div id="lobbyLockedMsg" class="locked-note hidden"></div>
    </div>

    <!-- GAME: HALF IRON MAN, HALF QUESTION & INPUT -->
    <div id="gameView" class="game-arena hidden">
      <div class="flight-half">
        <canvas id="ironCanvas" width="780" height="320"></canvas>
      </div>

      <div class="question-half">
        <div class="q-counter" id="qCounter">Question 1 / 10 • 20.0s</div>
        <div class="q-text" id="qPrompt">Loading question...</div>
        <div class="input-group">
          <input id="ansInput" type="text" placeholder="Type your answer..." autocomplete="off" />
          <button id="btnSubmit" class="btn gold" type="button">Submit</button>
        </div>
        <div class="status-line" id="statusLine"></div>
      </div>
    </div>

    <!-- END SUMMARY -->
    <div id="endView" class="summary-box hidden">
      <div class="summary-head">
        <h2>Round Complete (10 / 10)</h2>
        <p id="endStats"></p>
        <button id="btnEndLobby" class="btn gold" type="button">Lobby</button>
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

    const MARVEL_CHARACTERS_DB = [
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
      { cat: "Marvel Characters", q: "Name a Marvel character:" },
      { cat: "MCU & Film", q: "Name a character from Marvel movies or series:" },
      { cat: "Comics", q: "Name a character from Marvel comics:" },
      { cat: "X-Men & Mutants", q: "Name a mutant or character from the X-Men universe:" },
      { cat: "Sonyverse & Symbiotes", q: "Name a Spider-Man, Venom, or symbiote character:" },
      { cat: "Cosmic & Mythic", q: "Name a cosmic being, god, or mythic Marvel character:" },
      { cat: "Villains & Anti-Heroes", q: "Name a Marvel villain or anti-hero:" },
      { cat: "Heroes & Allies", q: "Name a Marvel hero or ally:" },
      { cat: "Multiverse", q: "Name a character or variant across the Marvel multiverse:" },
      { cat: "Street & Teams", q: "Name a character tied to Marvel teams or street-level lore:" }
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

    let altitude = 0.08;
    let altVel = 0;
    let flameBoost = 0.25;
    let cameraZoom = 1.0;
    let targetZoom = 1.0;

    function triggerIronFlight(pts, isMiss) {
      if (isMiss) {
        altVel = -0.55;
        flameBoost = 0.06;
        targetZoom = 1.0;
        return;
      }
      const ratio = pts / 100;
      altVel = 0.8 + ratio * 2.2;
      flameBoost = 0.85 + ratio * 1.45;
      targetZoom = 1.7 + ratio * 1.1;
    }

    function updateAndDrawIronMan(dt, now) {
      const cruiseAlt = 0.14;
      altVel += (cruiseAlt - altitude) * 2.0 * dt;
      altVel *= Math.pow(0.2, dt);
      altitude = Math.max(0.0, Math.min(0.95, altitude + altVel * dt));
      flameBoost = Math.max(0.2, flameBoost - dt * 0.75);

      targetZoom += (1.0 - targetZoom) * 0.8 * dt;
      cameraZoom += (targetZoom - cameraZoom) * 8.5 * dt;

      const w = ironCanvas.width;
      const h = ironCanvas.height;
      ironCtx.clearRect(0, 0, w, h);

      const px = 7;
      const spriteW = 11 * px;
      const spriteH = 14 * px;
      const baseX = Math.round(w * 0.44);
      const minY = h - 22 - spriteH;
      const maxY = 18;
      const drawY = Math.round(minY - altitude * (minY - maxY));

      const focusX = baseX + spriteW * 0.5;
      const focusY = drawY + spriteH * 0.5;

      ironCtx.save();
      ironCtx.translate(focusX, focusY);
      ironCtx.scale(cameraZoom, cameraZoom);
      ironCtx.translate(-focusX, -focusY);

      ironCtx.fillStyle = "rgba(148, 163, 184, 0.2)";
      for (let i = 0; i < 24; i++) {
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
          return { name: c.name, pts: c.pts, label: TIER_META[c.pts] };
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
        return { name: best.name, pts: best.pts, label: TIER_META[best.pts] };
      }
      return null;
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
      const startBtn = document.getElementById("btnStartRound");
      const msgEl = document.getElementById("lobbyLockedMsg");

      if (hasPlayedToday(dateStr)) {
        startBtn.disabled = true;
        startBtn.textContent = "Already Played Today";
        msgEl.classList.remove("hidden");
        msgEl.textContent = `You have already completed today's (${dateStr}) MAVELLION run.`;
      } else {
        startBtn.disabled = false;
        startBtn.textContent = "Start Round";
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
      document.getElementById("statusLine").textContent = "";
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
      document.getElementById("qCounter").textContent = `Question ${qIndex + 1} / ${TOTAL_QUESTIONS} • ${timeLeft.toFixed(1)}s`;
      document.getElementById("qPrompt").textContent = item.q;
      const inp = document.getElementById("ansInput");
      inp.value = "";
      inp.focus();
    }

    function advanceQuestion(record) {
      history.push(record);
      locked = true;
      qIndex++;
      setTimeout(loadQuestion, 1100);
    }

    function submitAnswer(isTimeout = false) {
      if (locked || qIndex >= TOTAL_QUESTIONS) return;

      const item = deck[qIndex];
      const raw = document.getElementById("ansInput").value;
      const statusEl = document.getElementById("statusLine");

      if (isTimeout) {
        playMissSfx();
        triggerIronFlight(0, true);
        statusEl.innerHTML = `<span class="bad">Time's up</span>`;
        advanceQuestion({
          qNum: qIndex + 1,
          cat: item.cat,
          label: "Timed Out",
          answer: "—",
          pts: 0
        });
        return;
      }

      const res = evaluateCharacterAnswer(raw);
      if (res) {
        const key = normalizeText(res.name);
        if (usedSet.has(key)) {
          playMissSfx();
          triggerIronFlight(0, true);
          statusEl.innerHTML = `<span class="warn">Already used this round, try again</span>`;
          const inp = document.getElementById("ansInput");
          inp.select();
          inp.focus();
          return;
        }

        usedSet.add(key);
        const pts = res.pts;
        score += pts;
        hits++;
        if (pts === 100) oaaHits++;
        playHitSfx(pts);
        triggerIronFlight(pts, false);

        const cls = pts === 100 ? "oaa-txt" : "ok";
        statusEl.innerHTML = `<span class="${cls}">+${pts} pts (${res.label}) — ${res.name}</span>`;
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
        statusEl.innerHTML = `<span class="bad">Wrong answer, try again!</span>`;
        const inp = document.getElementById("ansInput");
        inp.select();
        inp.focus();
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
    document.getElementById("btnSubmit").addEventListener("click", () => submitAnswer(false));
    document.getElementById("ansInput").addEventListener("keydown", (e) => {
      if (e.key === "Enter") submitAnswer(false);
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
          document.getElementById("qCounter").textContent =
            `Question ${qIndex + 1} / ${TOTAL_QUESTIONS} • ${timeLeft.toFixed(1)}s`;
          if (timeLeft <= 0) {
            submitAnswer(true);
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
