from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import hmac
import json
import os
import re
import unicodedata

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "marvel_db.json"
RUNS_PATH = BASE_DIR / "data" / "daily_runs.json"
SECRET_KEY = os.environ.get("MAVELLION_SECRET", "mavellion-dev-secret-change-in-prod").encode("utf-8")

BROAD_QUESTIONS = [
    {"id": "q_001", "cat": "Marvel Characters", "filter": "character", "q": "Name any Marvel character (hero, villain, anti-hero, or cosmic being):"},
    {"id": "q_002", "cat": "MCU & Live-Action", "filter": "mcu", "q": "Name anything tied to the MCU (characters, teams, places, artifacts, events):"},
    {"id": "q_003", "cat": "Mutants & X-Lore", "filter": "mutant", "q": "Name a mutant, X-character, team, or mutant storyline:"},
    {"id": "q_004", "cat": "Villains & Symbiotes", "filter": "villain", "q": "Name a Marvel villain, symbiote threat, or dark force:"},
    {"id": "q_005", "cat": "Cosmic Marvel", "filter": "cosmic", "q": "Name a cosmic character, entity, planet, realm, or event:"},
    {"id": "q_006", "cat": "Weapons & Realms", "filter": "artifact", "q": "Name a Marvel weapon, relic, artifact, or iconic location:"},
    {"id": "q_007", "cat": "Sony & Symbiotes", "filter": "sony", "q": "Name a character or entity from Sony's Spider-Verse / symbiote lore:"},
    {"id": "q_008", "cat": "Heroes & Allies", "filter": "hero", "q": "Name a Marvel hero or ally:"},
    {"id": "q_009", "cat": "Teams & Rosters", "filter": "team_member", "q": "Name a character known for joining Marvel teams:"},
    {"id": "q_010", "cat": "Earthbound Lore", "filter": "earth", "q": "Name a character, team, place, or event tied to Earth:"},
    {"id": "q_011", "cat": "Mystic & Magic", "filter": "magic", "q": "Name a sorcerer, relic, realm, or magical Marvel threat:"},
    {"id": "q_012", "cat": "Gods & Myth", "filter": "mythic", "q": "Name a god, mythic entity, weapon, or realm in Marvel:"},
    {"id": "q_013", "cat": "Street-Level", "filter": "street", "q": "Name a street-level hero, vigilante, or villain:"},
    {"id": "q_014", "cat": "Events & Sagas", "filter": "event", "q": "Name a major Marvel storyline, war, or crossover event:"},
    {"id": "q_015", "cat": "Anti-Heroes", "filter": "antihero", "q": "Name a Marvel anti-hero or morally gray character:"},
    {"id": "q_016", "cat": "Teams & Factions", "filter": "team", "q": "Name a Marvel team, organization, or faction:"},
    {"id": "q_017", "cat": "Locations", "filter": "place", "q": "Name a Marvel city, planet, dimension, or base:"},
    {"id": "q_018", "cat": "Fox X-Universe", "filter": "fox", "q": "Name a character, team, or event from Fox's X-Men / FF era:"},
    {"id": "q_019", "cat": "Symbiote Hive", "filter": "symbiote", "q": "Name a symbiote, host, or symbiote-related threat:"},
    {"id": "q_020", "cat": "Avengers Circle", "filter": "team_member", "q": "Name someone who has fought alongside the Avengers or a strike team:"},
    {"id": "q_021", "cat": "Omega Threats", "filter": "villain", "q": "Name a mastermind, warlord, or world-ending Marvel villain:"},
    {"id": "q_022", "cat": "Multiverse & Magic", "filter": "magic", "q": "Name an artifact, spellbook, or mystic being in Marvel:"},
    {"id": "q_023", "cat": "New York Lore", "filter": "street", "q": "Name a character or villain tied to New York streets:"},
    {"id": "q_024", "cat": "Galactic Empires", "filter": "cosmic", "q": "Name a cosmic ruler, herald, or deep-space force:"},
    {"id": "q_025", "cat": "Relics & Armor", "filter": "artifact", "q": "Name an iconic suit, metal, sword, or relic in Marvel:"},
    {"id": "q_026", "cat": "Spider-Verse", "filter": "sony", "q": "Name a Spider-Man ally, variant, or rogue from Spider-lore:"},
    {"id": "q_027", "cat": "Mutant Nation", "filter": "mutant", "q": "Name an X-Man, Brotherhood member, or mutant ally:"},
    {"id": "q_028", "cat": "MCU Phases", "filter": "mcu", "q": "Name a hero, villain, or artifact seen in MCU films/series:"},
    {"id": "q_029", "cat": "Mythic Realms", "filter": "mythic", "q": "Name a pantheon figure or mythic weapon in Marvel:"},
    {"id": "q_030", "cat": "Crossovers", "filter": "event", "q": "Name a Marvel event, crisis, or battle:"},
    {"id": "q_031", "cat": "Earth Defenders", "filter": "hero", "q": "Name a hero who protects Earth from threats:"},
    {"id": "q_032", "cat": "Secret Societies", "filter": "team", "q": "Name a covert agency, syndicate, or council in Marvel:"},
    {"id": "q_033", "cat": "Off-World Bases", "filter": "place", "q": "Name a place outside Earth in Marvel:"},
    {"id": "q_034", "cat": "Dark Arts", "filter": "magic", "q": "Name a demon, dark sorcerer, or cursed item:"},
    {"id": "q_035", "cat": "Lethal Protectors", "filter": "antihero", "q": "Name a vigilante or anti-hero who bends the rules:"},
    {"id": "q_036", "cat": "Clone & Variant Lore", "filter": "sony", "q": "Name a Spider-Verse villain, symbiote, or supporting character:"},
    {"id": "q_037", "cat": "Academy & Youth", "filter": "mutant", "q": "Name a younger mutant or student-era X-character:"},
    {"id": "q_038", "cat": "Infinity & Beyond", "filter": "cosmic", "q": "Name an abstract entity, Celestial, or cosmic threat:"},
    {"id": "q_039", "cat": "Super-Soldiers & Tech", "filter": "mcu", "q": "Name an MCU character or piece of tech:"},
    {"id": "q_040", "cat": "Cursed Gear", "filter": "artifact", "q": "Name a weapon or artifact with a heavy cost:"},
    {"id": "q_041", "cat": "Crime Bosses", "filter": "street", "q": "Name a street-level crime lord, mercenary, or rival:"},
    {"id": "q_042", "cat": "War & Ruin", "filter": "event", "q": "Name a war or cataclysm in Marvel history:"},
    {"id": "q_043", "cat": "Legacy Mantles", "filter": "hero", "q": "Name a hero who carries a legacy name or mantle:"},
    {"id": "q_044", "cat": "Strike Teams", "filter": "team", "q": "Name a squad, league, or team in Marvel:"},
    {"id": "q_045", "cat": "Sanctums & Cities", "filter": "place", "q": "Name a famous location or nation in Marvel:"},
    {"id": "q_046", "cat": "Fox Era Icons", "filter": "fox", "q": "Name a mutant or villain from the Fox movies:"},
    {"id": "q_047", "cat": "Klyntar & Kin", "filter": "symbiote", "q": "Name a symbiote character or god connected to them:"},
    {"id": "q_048", "cat": "Roster Staples", "filter": "team_member", "q": "Name a character who has served on a superhero team:"},
    {"id": "q_049", "cat": "Global Threats", "filter": "earth", "q": "Name a threat or hero centered on Earth:"},
    {"id": "q_050", "cat": "Sorcery Supreme", "filter": "magic", "q": "Name a magic user or mystic artifact:"},
    {"id": "q_051", "cat": "Asgard & Olympus", "filter": "mythic", "q": "Name a god, valkyrie, or mythic realm:"},
    {"id": "q_052", "cat": "Night Patrol", "filter": "street", "q": "Name a hero or anti-hero active at street level:"},
    {"id": "q_053", "cat": "Saga Moments", "filter": "event", "q": "Name an iconic Marvel crossover or arc:"},
    {"id": "q_054", "cat": "Deep Cut Roster", "filter": "character", "q": "Name any obscure or classic Marvel character:"},
    {"id": "q_055", "cat": "MCU Cameos & Cast", "filter": "mcu", "q": "Name a supporting character, villain, or team from the MCU:"},
    {"id": "q_056", "cat": "Krakoa & X-Men", "filter": "mutant", "q": "Name any mutant from X-lore:"},
    {"id": "q_057", "cat": "Masterminds", "filter": "villain", "q": "Name any Marvel antagonist or villain:"},
    {"id": "q_058", "cat": "Astral & Space", "filter": "cosmic", "q": "Name anything cosmic in Marvel:"},
    {"id": "q_059", "cat": "Vault Items", "filter": "artifact", "q": "Name any Marvel artifact, stone, or weapon:"},
    {"id": "q_060", "cat": "Spider-Rogues", "filter": "sony", "q": "Name any character tied to Spider-Man / Sony Marvel:"},
    {"id": "q_061", "cat": "Vanguards", "filter": "hero", "q": "Name any Marvel hero:"},
    {"id": "q_062", "cat": "Alliances", "filter": "team_member", "q": "Name a team-affiliated Marvel character:"},
    {"id": "q_063", "cat": "Terran Lore", "filter": "earth", "q": "Name anything Earth-based in Marvel:"},
    {"id": "q_064", "cat": "Arcane Lore", "filter": "magic", "q": "Name anything magical in Marvel:"},
    {"id": "q_065", "cat": "Legends", "filter": "mythic", "q": "Name a mythic Marvel character or item:"},
    {"id": "q_066", "cat": "Alleyways", "filter": "street", "q": "Name a street-tier Marvel figure:"},
    {"id": "q_067", "cat": "Timelines", "filter": "event", "q": "Name a Marvel event or storyline:"},
    {"id": "q_068", "cat": "Outlaws", "filter": "antihero", "q": "Name a Marvel anti-hero:"},
    {"id": "q_069", "cat": "Syndicates", "filter": "team", "q": "Name a Marvel team or group:"},
    {"id": "q_070", "cat": "Atlas", "filter": "place", "q": "Name a Marvel place or realm:"},
    {"id": "q_071", "cat": "Multiverse Fox", "filter": "fox", "q": "Name a Fox-universe Marvel character or team:"},
    {"id": "q_072", "cat": "Living Abyss", "filter": "symbiote", "q": "Name a symbiote or bonded host:"},
    {"id": "q_073", "cat": "Powerhouses", "filter": "character", "q": "Name a heavy-hitter Marvel character:"},
    {"id": "q_074", "cat": "Phase Check", "filter": "mcu", "q": "Name an MCU character, place, or event:"},
    {"id": "q_075", "cat": "X-Archive", "filter": "mutant", "q": "Name a mutant hero, villain, or team:"},
    {"id": "q_076", "cat": "Rogues Gallery", "filter": "villain", "q": "Name a villain from Marvel comics or film:"},
    {"id": "q_077", "cat": "Star Charts", "filter": "cosmic", "q": "Name a cosmic being, world, or event:"},
    {"id": "q_078", "cat": "Armory", "filter": "artifact", "q": "Name a weapon, armor, or relic from Marvel:"},
    {"id": "q_079", "cat": "Web of Lore", "filter": "sony", "q": "Name a character from Spider-Verse / symbiotes:"},
    {"id": "q_080", "cat": "Champions", "filter": "hero", "q": "Name a hero from the Marvel universe:"},
    {"id": "q_081", "cat": "Assemble", "filter": "team_member", "q": "Name a character known for teamwork in Marvel:"},
    {"id": "q_082", "cat": "Homeworld", "filter": "earth", "q": "Name a character, place, or team on Earth:"},
    {"id": "q_083", "cat": "Sigils", "filter": "magic", "q": "Name a sorcerer, demon, or magic artifact:"},
    {"id": "q_084", "cat": "Pantheon", "filter": "mythic", "q": "Name a god or mythic entity in Marvel:"},
    {"id": "q_085", "cat": "Underworld", "filter": "street", "q": "Name a street-level hero or villain:"},
    {"id": "q_086", "cat": "Chronicles", "filter": "event", "q": "Name a Marvel saga, war, or crossover:"},
    {"id": "q_087", "cat": "Mavericks", "filter": "antihero", "q": "Name an anti-hero in Marvel:"},
    {"id": "q_088", "cat": "Coalitions", "filter": "team", "q": "Name a team or organization in Marvel:"},
    {"id": "q_089", "cat": "Domains", "filter": "place", "q": "Name a realm, planet, or city in Marvel:"},
    {"id": "q_090", "cat": "Cerebro Log", "filter": "fox", "q": "Name a character from X-Men / Fox lore:"},
    {"id": "q_091", "cat": "Codex", "filter": "symbiote", "q": "Name anything symbiote-related in Marvel:"},
    {"id": "q_092", "cat": "Wildcard", "filter": "character", "q": "Name any Marvel character at all:"},
    {"id": "q_093", "cat": "MCU Vault", "filter": "mcu", "q": "Name anything from the MCU:"},
    {"id": "q_094", "cat": "Mutantkind", "filter": "mutant", "q": "Name any mutant in Marvel:"},
    {"id": "q_095", "cat": "Nemesis", "filter": "villain", "q": "Name any Marvel villain:"},
    {"id": "q_096", "cat": "Beyond", "filter": "cosmic", "q": "Name any cosmic Marvel entry:"},
    {"id": "q_097", "cat": "Reliquary", "filter": "artifact", "q": "Name any Marvel weapon or artifact:"},
    {"id": "q_098", "cat": "Symbiote Net", "filter": "sony", "q": "Name any Sony / Spider-Verse Marvel entry:"},
    {"id": "q_099", "cat": "Allies", "filter": "hero", "q": "Name any Marvel hero:"},
    {"id": "q_100", "cat": "Finale", "filter": "character", "q": "Name your favorite Marvel character:"}
]

def normalize_text(s: str) -> str:
    nfkd = unicodedata.normalize("NFD", s)
    no_accents = "".join(ch for ch in nfkd if unicodedata.category(ch) != "Mn")
    cleaned = re.sub(r"[^a-z0-9\s-]", "", no_accents.lower()).strip()
    return re.sub(r"\s+", " ", cleaned)


def levenshtein(a: str, b: str) -> int:
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost)
    return dp[m][n]


def load_marvel_db() -> dict:
    if not DB_PATH.exists():
        return {"tiers": {"10": "Civilian", "15": "Street Hero", "30": "Avenger", "60": "Cosmic", "85": "Omega", "100": "ONE ABOVE ALL"}, "entries": []}
    data = json.loads(DB_PATH.read_text(encoding="utf-8"))
    seen_terms = set()
    cleaned_entries = []
    for entry in data.get("entries", []):
        name = entry["name"]
        norm_name = normalize_text(name)
        aliases = []
        for al in entry.get("aliases", []):
            nal = normalize_text(al)
            if nal and nal != norm_name and nal not in seen_terms:
                seen_terms.add(nal)
                aliases.append(al)
        seen_terms.add(norm_name)
        cleaned_entries.append({
            "name": name,
            "aliases": aliases,
            "categories": entry.get("categories", []),
            "pts": int(entry["pts"]),
        })
    return {"tiers": data.get("tiers", {}), "entries": cleaned_entries}


DB_CACHE = load_marvel_db()
MEMORY_RUNS: dict[str, dict] = {}


def load_persisted_runs() -> dict:
    if RUNS_PATH.exists():
        try:
            return json.loads(RUNS_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_persisted_run(player_id: str, date_str: str, payload: dict) -> None:
    key = f"{date_str}:{player_id}"
    MEMORY_RUNS[key] = payload
    try:
        RUNS_PATH.parent.mkdir(parents=True, exist_ok=True)
        disk = load_persisted_runs()
        disk[key] = payload
        RUNS_PATH.write_text(json.dumps(disk, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass


def get_persisted_run(player_id: str, date_str: str) -> dict | None:
    key = f"{date_str}:{player_id}"
    if key in MEMORY_RUNS:
        return MEMORY_RUNS[key]
    disk = load_persisted_runs()
    return disk.get(key)


def sign_run(player_id: str, date_str: str, score: int, hits: int) -> str:
    msg = f"{player_id}|{date_str}|{score}|{hits}".encode("utf-8")
    return hmac.new(SECRET_KEY, msg, hashlib.sha256).hexdigest()[:24]


def current_utc_date() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


class ValidateRequest(BaseModel):
    answer: str
    filter_tag: str = ""


class FinishRequest(BaseModel):
    player_id: str
    date_str: str | None = None
    hits: int
    oaa_hits: int
    score: int
    history: list[dict]


@app.get("/api/db")
def get_db():
    return JSONResponse(content=DB_CACHE)


@app.get("/api/daily-status")
def daily_status(player_id: str = "anon"):
    date_str = current_utc_date()
    existing = get_persisted_run(player_id, date_str)
    return {"date_str": date_str, "played": existing is not None, "run": existing}


@app.post("/api/validate")
def validate_answer(req: ValidateRequest):
    u_norm = normalize_text(req.answer)
    if not u_norm:
        return {"valid": False}

    entries = DB_CACHE["entries"]
    pool = [e for e in entries if not req.filter_tag or req.filter_tag in e["categories"]] or entries
    tiers = DB_CACHE["tiers"]

    for e in pool:
        terms = [e["name"], *e["aliases"]]
        if any(normalize_text(t) == u_norm for t in terms):
            pts = e["pts"]
            return {"valid": True, "name": e["name"], "pts": pts, "label": tiers.get(str(pts), f"{pts} pts")}

    best = None
    best_dist = 999
    for e in pool:
        for t in [e["name"], *e["aliases"]]:
            t_norm = normalize_text(t)
            dist = levenshtein(u_norm, t_norm)
            max_tol = 2 if len(t_norm) >= 7 else (1 if len(t_norm) >= 4 else 0)
            if 0 < dist <= max_tol and dist < best_dist:
                best_dist = dist
                best = e

    if best:
        pts = best["pts"]
        return {"valid": True, "name": best["name"], "pts": pts, "label": tiers.get(str(pts), f"{pts} pts")}

    return {"valid": False}


@app.post("/api/finish")
def finish_run(req: FinishRequest):
    date_str = req.date_str or current_utc_date()
    existing = get_persisted_run(req.player_id, date_str)
    if existing is not None:
        return JSONResponse(status_code=409, content={"error": "Already completed today", "run": existing})

    sig = sign_run(req.player_id, date_str, req.score, req.hits)
    record = {
        "player_id": req.player_id,
        "date_str": date_str,
        "hits": req.hits,
        "oaa_hits": req.oaa_hits,
        "score": req.score,
        "history": req.history,
        "signature": sig,
    }
    save_persisted_run(req.player_id, date_str, record)
    return record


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
      width: 100%; max-width: 840px;
      background: rgba(13, 21, 38, 0.95);
      border: 1px solid rgba(248, 113, 113, 0.25);
      border-radius: 22px; padding: 20px;
      box-shadow: 0 25px 65px rgba(0, 0, 0, 0.65);
    }
    .top {
      display: flex; justify-content: space-between; align-items: center; gap: 10px;
      margin-bottom: 14px; padding-bottom: 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.16);
    }
    .brand { font-size: 1.65rem; font-weight: 900; letter-spacing: 0.14em; color: #ef4444; }
    .brand span { color: #facc15; }
    .icon-btn {
      background: #080e1a; color: #e2e8f0; border: 1px solid rgba(148, 163, 184, 0.3);
      border-radius: 999px; padding: 6px 12px; font-size: 0.8rem; font-weight: 700; cursor: pointer;
    }
    .icon-btn:hover { border-color: #facc15; }

    .lobby-box {
      background: rgba(8, 14, 26, 0.88); border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 18px; padding: 28px 22px; text-align: center;
    }
    .lobby-box h1 { font-size: 1.75rem; margin-bottom: 8px; }
    .lobby-sub { color: #cbd5e1; font-size: 0.94rem; max-width: 560px; margin: 0 auto 18px; line-height: 1.5; }
    .stats-grid {
      display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px;
      max-width: 520px; margin: 0 auto 20px;
    }
    @media (max-width: 540px) { .stats-grid { grid-template-columns: repeat(2, 1fr); } }
    .stat-card {
      background: #050912; border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 12px; padding: 10px 8px;
    }
    .stat-val { font-size: 1.2rem; font-weight: 900; color: #facc15; }
    .stat-lbl { font-size: 0.72rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.06em; }
    .lobby-actions { display: flex; gap: 10px; justify-content: center; flex-wrap: wrap; }
    .locked-note { color: #fbbf24; font-weight: 700; margin-top: 12px; font-size: 0.9rem; }

    .game-arena { display: flex; flex-direction: column; gap: 14px; min-height: 76vh; }
    .flight-half {
      flex: 1; min-height: 38vh; background: #050912;
      border: 1px solid rgba(148, 163, 184, 0.22); border-radius: 18px;
      overflow: hidden; position: relative;
    }
    #ironCanvas { width: 100%; height: 100%; min-height: 260px; display: block; }
    .hit-badge {
      position: absolute; top: 14px; left: 50%; transform: translateX(-50%);
      background: rgba(9, 13, 22, 0.88); border: 1px solid rgba(250, 204, 21, 0.65);
      color: #fef08a; padding: 6px 14px; border-radius: 999px;
      font-weight: 900; font-size: 0.92rem; letter-spacing: 0.04em;
      opacity: 0; transition: opacity 0.25s ease, transform 0.25s ease; pointer-events: none;
    }
    .hit-badge.show { opacity: 1; transform: translateX(-50%) translateY(4px); }
    .hit-badge.oaa { border-color: #e879f9; color: #fae8ff; box-shadow: 0 0 22px rgba(232, 121, 249, 0.5); }
    .hit-badge.omega { border-color: #38bdf8; color: #e0f2fe; box-shadow: 0 0 18px rgba(56, 189, 248, 0.45); }

    .question-half {
      background: rgba(8, 14, 26, 0.92); border: 1px solid rgba(148, 163, 184, 0.2);
      border-radius: 18px; padding: 22px; display: flex; flex-direction: column; gap: 12px;
    }
    .q-counter { font-size: 0.86rem; text-transform: uppercase; letter-spacing: 0.1em; color: #facc15; font-weight: 800; }
    .q-text { font-size: 1.25rem; font-weight: 800; line-height: 1.35; }
    .input-group { display: flex; gap: 10px; margin-top: 4px; }
    @media (max-width: 540px) { .input-group { flex-direction: column; } }
    input {
      flex: 1; background: #050912; color: #f8fafc;
      border: 1px solid rgba(148, 163, 184, 0.35); border-radius: 12px;
      padding: 13px 15px; font-size: 1rem; outline: none;
    }
    input:focus { border-color: #facc15; box-shadow: 0 0 0 3px rgba(250, 204, 21, 0.2); }

    .btn { border: none; border-radius: 12px; padding: 13px 20px; font-weight: 800; font-size: 0.95rem; cursor: pointer; }
    .btn.gold { background: #eab308; color: #090d16; }
    .btn.gold:hover { background: #ca8a04; }
    .btn.gold:disabled { opacity: 0.45; cursor: not-allowed; }
    .btn.ghost { background: #0f172a; color: #e2e8f0; border: 1px solid rgba(148, 163, 184, 0.35); }
    .btn.ghost:hover { border-color: #facc15; }
    .btn.continue-btn { background: #22c55e; color: #052e16; }
    .btn.continue-btn:hover { background: #16a34a; }

    .footer-row { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; min-height: 44px; }
    .status-line { font-size: 0.92rem; font-weight: 700; }
    .continue-wrap { display: flex; align-items: center; gap: 10px; }
    .enter-hint { font-size: 0.8rem; color: #94a3b8; font-weight: 700; }
    .ok { color: #4ade80; } .omega-txt { color: #38bdf8; font-weight: 900; } .oaa-txt { color: #e879f9; font-weight: 900; }
    .bad { color: #f87171; } .warn { color: #fbbf24; }

    .summary-box { padding: 10px 4px; }
    .summary-head { text-align: center; margin-bottom: 16px; }
    .summary-head h2 { font-size: 1.6rem; margin-bottom: 6px; }
    .summary-head p { color: #cbd5e1; margin-bottom: 14px; }
    .summary-actions { display: flex; gap: 10px; justify-content: center; flex-wrap: wrap; }
    .history-list { display: flex; flex-direction: column; gap: 8px; max-height: 240px; overflow-y: auto; margin-bottom: 18px; }
    .hist-item {
      background: #080e1a; border: 1px solid rgba(148, 163, 184, 0.2); border-radius: 12px;
      padding: 10px 14px; display: flex; justify-content: space-between; align-items: center; gap: 10px; font-size: 0.88rem;
    }
    .hist-q { color: #94a3b8; font-size: 0.78rem; }

    .krillion-panel {
      background: #080e1a; border: 1px solid rgba(148, 163, 184, 0.22);
      border-radius: 16px; padding: 16px;
    }
    .krillion-panel h3 { font-size: 1.05rem; margin-bottom: 10px; color: #facc15; }
    .tier-tabs { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 12px; }
    .tab-btn {
      background: #0f172a; color: #cbd5e1; border: 1px solid rgba(148, 163, 184, 0.25);
      border-radius: 999px; padding: 5px 11px; font-size: 0.78rem; font-weight: 700; cursor: pointer;
    }
    .tab-btn.active { background: #eab308; color: #090d16; border-color: #eab308; }
    .tier-groups { display: flex; flex-direction: column; gap: 10px; max-height: 300px; overflow-y: auto; }
    .tier-group { border: 1px solid rgba(148, 163, 184, 0.15); border-radius: 12px; padding: 10px 12px; background: #050912; }
    .tier-group-title { font-size: 0.82rem; font-weight: 800; margin-bottom: 6px; color: #e2e8f0; }
    .chips { display: flex; flex-wrap: wrap; gap: 6px; }
    .chip { font-size: 0.76rem; padding: 3px 8px; border-radius: 999px; background: rgba(148, 163, 184, 0.14); color: #cbd5e1; }
    .chip.hit { background: rgba(74, 222, 128, 0.22); color: #86efac; border: 1px solid rgba(74, 222, 128, 0.5); font-weight: 700; }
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
        7 daily Marvel questions (from a 14-question rotation), 25 seconds each. Press Enter after an answer to continue.
      </p>
      <div class="stats-grid">
        <div class="stat-card"><div class="stat-val" id="statPlayed">0</div><div class="stat-lbl">Played</div></div>
        <div class="stat-card"><div class="stat-val" id="statStreak">0</div><div class="stat-lbl">Streak</div></div>
        <div class="stat-card"><div class="stat-val" id="statBest">0</div><div class="stat-lbl">Best</div></div>
        <div class="stat-card"><div class="stat-val" id="statAvg">0</div><div class="stat-lbl">Avg</div></div>
      </div>
      <div class="lobby-actions">
        <button id="btnStartDaily" class="btn gold" type="button">Start Daily</button>
        <button id="btnStartPractice" class="btn ghost" type="button">Practice (Unlimited)</button>
      </div>
      <div id="lobbyLockedMsg" class="locked-note hidden"></div>
    </div>

    <div id="gameView" class="game-arena hidden">
      <div class="flight-half">
        <canvas id="ironCanvas"></canvas>
        <div id="hitBadge" class="hit-badge"></div>
      </div>

      <div class="question-half">
        <div class="q-counter" id="qCounter">Question 1 / 7 • 25.0s</div>
        <div class="q-text" id="qPrompt">Loading question...</div>
        <div class="input-group">
          <input id="ansInput" type="text" placeholder="Type your answer..." autocomplete="off" />
          <button id="btnSubmit" class="btn gold" type="button">Submit</button>
        </div>
        <div class="footer-row">
          <div class="status-line" id="statusLine"></div>
          <div id="continueWrap" class="continue-wrap hidden">
            <span class="enter-hint">Press Enter to continue</span>
            <button id="btnContinue" class="btn continue-btn" type="button">Continue</button>
          </div>
        </div>
      </div>
    </div>

    <div id="endView" class="summary-box hidden">
      <div class="summary-head">
        <h2 id="endTitle">Round Complete (7 / 7)</h2>
        <p id="endStats"></p>
        <div class="summary-actions">
          <button id="btnShare" class="btn continue-btn" type="button">Share Result</button>
          <button id="btnEndPractice" class="btn ghost" type="button">Play Practice</button>
          <button id="btnEndLobby" class="btn gold" type="button">Lobby</button>
        </div>
      </div>
      <div id="historyList" class="history-list"></div>

      <div class="krillion-panel">
        <h3>All Possible Answers (Krillion Breakdown)</h3>
        <div class="tier-tabs" id="tierTabs"></div>
        <div class="tier-groups" id="tierGroups"></div>
      </div>
    </div>
  </div>

  <script>
    const TOTAL_QUESTIONS = 7;
    const SECONDS_PER_Q = 25.0;

    const BROAD_QUESTIONS = [
      { id: "q_char", cat: "Marvel Characters", filter: "character", q: "Name any Marvel character (hero, villain, anti-hero, or cosmic being):" },
      { id: "q_mcu", cat: "MCU & Live-Action", filter: "mcu", q: "Name anything tied to the MCU (characters, teams, places, artifacts, events):" },
      { id: "q_mutant", cat: "Mutants & X-Lore", filter: "mutant", q: "Name a mutant, X-character, team, or mutant storyline:" },
      { id: "q_villain", cat: "Villains & Symbiotes", filter: "villain", q: "Name a Marvel villain, symbiote threat, or dark force:" },
      { id: "q_cosmic", cat: "Cosmic Marvel", filter: "cosmic", q: "Name a cosmic character, entity, planet, realm, or event:" },
      { id: "q_artifact", cat: "Weapons & Realms", filter: "artifact", q: "Name a Marvel weapon, relic, artifact, or iconic location:" },
      { id: "q_sony", cat: "Sony & Symbiotes", filter: "sony", q: "Name a character or entity from Sony's Spider-Verse / symbiote lore:" },
      { id: "q_hero", cat: "Heroes & Allies", filter: "hero", q: "Name a Marvel hero or ally:" },
      { id: "q_team_member", cat: "Teams & Rosters", filter: "team_member", q: "Name a character known for joining Marvel teams:" },
      { id: "q_earth", cat: "Earthbound Lore", filter: "earth", q: "Name a character, team, place, or event tied to Earth:" },
      { id: "q_magic", cat: "Mystic & Magic", filter: "magic", q: "Name a sorcerer, relic, realm, or magical Marvel threat:" },
      { id: "q_mythic", cat: "Gods & Myth", filter: "mythic", q: "Name a god, mythic entity, weapon, or realm in Marvel:" },
      { id: "q_street", cat: "Street-Level", filter: "street", q: "Name a street-level hero, vigilante, or villain:" },
      { id: "q_event", cat: "Events & Sagas", filter: "event", q: "Name a major Marvel storyline, war, or crossover event:" }
    ];

    function getPlayerId() {
      const k = "mavellion_player_id";
      let id = localStorage.getItem(k);
      if (!id) { id = "p_" + Math.random().toString(36).slice(2, 12); localStorage.setItem(k, id); }
      return id;
    }

    const PLAYER_ID = getPlayerId();
    const STATS_KEY = "mavellion_daily_stats_v1";
    let DB = { tiers: {}, entries: [] };
    let serverDateStr = new Date().toISOString().slice(0, 10);
    let serverPlayedToday = false;
    let lastFinishedRecord = null;
    let lastFinishedMode = "daily";

    function normalizeText(str) {
      return str.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase().replace(/[^a-z0-9\\s-]/g, "").trim();
    }

    function getTodayInfo() {
      const dStr = serverDateStr;
      const [y, m, d] = dStr.split("-").map(Number);
      const dayNumber = Math.floor(Date.UTC(y, (m || 1) - 1, d || 1) / 86400000);
      return { dateStr: dStr, dayNumber };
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

    function loadStats() {
      try { return JSON.parse(localStorage.getItem(STATS_KEY) || "{}"); } catch (e) { return {}; }
    }

    function recordDailyStats(dateStr, score) {
      const s = loadStats();
      if (s.lastDate === dateStr) return;
      const prevDate = s.lastDate;
      const plays = (s.plays || 0) + 1;
      const totalScore = (s.totalScore || 0) + score;
      const best = Math.max(s.best || 0, score);

      let streak = 1;
      if (prevDate) {
        const prevDay = Math.floor(Date.parse(prevDate + "T00:00:00Z") / 86400000);
        const curDay = Math.floor(Date.parse(dateStr + "T00:00:00Z") / 86400000);
        streak = (curDay - prevDay === 1) ? (s.streak || 0) + 1 : 1;
      }
      const next = { lastDate: dateStr, plays, totalScore, best, streak };
      try { localStorage.setItem(STATS_KEY, JSON.stringify(next)); } catch (e) {}
    }

    function renderStats() {
      const s = loadStats();
      const plays = s.plays || 0;
      document.getElementById("statPlayed").textContent = String(plays);
      document.getElementById("statStreak").textContent = String(s.streak || 0);
      document.getElementById("statBest").textContent = String(s.best || 0);
      document.getElementById("statAvg").textContent = plays ? String(Math.round((s.totalScore || 0) / plays)) : "0";
    }

    function saveInProgress(mode, state) {
      try { localStorage.setItem(`mavellion_inprogress_${mode}`, JSON.stringify(state)); } catch (e) {}
    }
    function loadInProgress(mode) {
      try { return JSON.parse(localStorage.getItem(`mavellion_inprogress_${mode}`) || "null"); } catch (e) { return null; }
    }
    function clearInProgress(mode) {
      try { localStorage.removeItem(`mavellion_inprogress_${mode}`); } catch (e) {}
    }

    async function initApp() {
      try {
        const [dbRes, stRes] = await Promise.all([
          fetch("/api/db"),
          fetch(`/api/daily-status?player_id=${encodeURIComponent(PLAYER_ID)}`)
        ]);
        if (dbRes.ok) DB = await dbRes.json();
        if (stRes.ok) {
          const st = await stRes.json();
          serverDateStr = st.date_str || serverDateStr;
          serverPlayedToday = Boolean(st.played);
        }
      } catch (e) {}
    }

    // Retina-aware Canvas + Iron Man + VFX
    const IRON_SPRITE = [
      "....RRR....", "...RRRRR...", "..RRYRYRR..", "..RRRRRRR..", "...RCCCYR..", "...RRRRRR..",
      "..RRRRRRRR.", ".RR.RRR.RR.", ".RR.RCR.RR.", ".YY.RRR.YY.", "....RRR....", "...RR.RR...",
      "...FF.FF...", "....F.F...."
    ];
    const PALETTE = { R: "#dc2626", Y: "#facc15", C: "#38bdf8", F: "#fb923c" };
    const ironCanvas = document.getElementById("ironCanvas");
    const ironCtx = ironCanvas.getContext("2d");
    let logicalW = 800, logicalH = 330;

    function resizeCanvas() {
      const rect = ironCanvas.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      logicalW = Math.round(rect.width);
      logicalH = Math.round(rect.height);
      ironCanvas.width = Math.round(logicalW * dpr);
      ironCanvas.height = Math.round(logicalH * dpr);
      ironCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    window.addEventListener("resize", resizeCanvas);

    let altitude = 0.08, altVel = 0, flameBoost = 0.25;
    let cameraZoom = 1.0, targetZoom = 1.0;
    let shakeAmt = 0, flashAlpha = 0, flashColor = "#38bdf8";
    let bannerText = "", bannerAlpha = 0, bannerColor = "#facc15";
    let shockwaves = [], particles = [], badgeTimer = null;

    function showHitBadge(text, pts) {
      const el = document.getElementById("hitBadge");
      el.textContent = text;
      el.classList.remove("oaa", "omega");
      if (pts === 100) el.classList.add("oaa");
      else if (pts === 85) el.classList.add("omega");
      el.classList.add("show");
      clearTimeout(badgeTimer);
      badgeTimer = setTimeout(() => el.classList.remove("show"), pts === 100 ? 1750 : 1200);
    }

    function spawnBurst(cx, cy, count, colors, speedMin, speedMax) {
      for (let i = 0; i < count; i++) {
        const ang = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.35;
        const spd = speedMin + Math.random() * (speedMax - speedMin);
        particles.push({
          x: cx, y: cy, vx: Math.cos(ang) * spd, vy: Math.sin(ang) * spd,
          life: 1.0, decay: 0.9 + Math.random() * 0.9, size: 3 + Math.random() * 4,
          color: colors[i % colors.length]
        });
      }
    }

    function triggerIronFlight(pts, isMiss, name = "") {
      if (isMiss) { altVel = -0.55; flameBoost = 0.06; targetZoom = 1.0; return; }
      const cx = logicalW * 0.5, cy = logicalH * 0.5;
      const ratio = pts / 100;
      altVel = 0.8 + ratio * 2.4; flameBoost = 0.85 + ratio * 1.6; targetZoom = 1.7 + ratio * 1.2;
      showHitBadge(`${name} • +${pts} pts`, pts);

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

      const w = logicalW, h = logicalH;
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
        ironCtx.save(); ironCtx.globalAlpha = Math.max(0, sw.life);
        ironCtx.strokeStyle = sw.color; ironCtx.lineWidth = sw.width * sw.life;
        ironCtx.beginPath(); ironCtx.arc(sw.x, sw.y, sw.r, 0, Math.PI * 2); ironCtx.stroke();
        ironCtx.restore();
      }

      for (let i = particles.length - 1; i >= 0; i--) {
        const p = particles[i];
        p.life -= dt * p.decay;
        p.x += p.vx * dt; p.y += p.vy * dt; p.vy += 120 * dt;
        if (p.life <= 0) { particles.splice(i, 1); continue; }
        ironCtx.save(); ironCtx.globalAlpha = Math.max(0, p.life);
        ironCtx.fillStyle = p.color; ironCtx.fillRect(p.x - p.size / 2, p.y - p.size / 2, p.size, p.size);
        ironCtx.restore();
      }

      if (flashAlpha > 0) {
        ironCtx.save(); ironCtx.globalAlpha = flashAlpha; ironCtx.fillStyle = flashColor;
        ironCtx.fillRect(0, 0, w, h); ironCtx.restore();
      }
      if (bannerAlpha > 0 && bannerText) {
        ironCtx.save(); ironCtx.globalAlpha = Math.min(1, bannerAlpha * 1.4);
        ironCtx.font = "900 32px Inter, sans-serif"; ironCtx.textAlign = "center";
        ironCtx.fillStyle = bannerColor; ironCtx.shadowColor = bannerColor; ironCtx.shadowBlur = 18;
        ironCtx.fillText(bannerText, w / 2, 54); ironCtx.restore();
      }
      ironCtx.restore();
    }

    // SFX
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
      gain.gain.setValueAtTime(vol, now); gain.gain.exponentialRampToValueAtTime(0.001, now + dur);
      osc.connect(gain); gain.connect(audioCtx.destination); osc.start(now); osc.stop(now + dur);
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

    const ansInput = document.getElementById("ansInput");
    const btnSubmit = document.getElementById("btnSubmit");
    const continueWrap = document.getElementById("continueWrap");
    const btnContinue = document.getElementById("btnContinue");

    let mode = "daily";
    let deck = [], qIndex = 0, score = 0, hits = 0, oaaHits = 0;
    let usedSet = new Set(), history = [];
    let timeLeft = SECONDS_PER_Q, locked = true, waitingContinue = false, lastTick = performance.now();

    function showView(name) {
      document.getElementById("lobbyView").classList.toggle("hidden", name !== "lobby");
      document.getElementById("gameView").classList.toggle("hidden", name !== "game");
      document.getElementById("endView").classList.toggle("hidden", name !== "end");
      if (name === "game") requestAnimationFrame(resizeCanvas);
    }

    function refreshLobby() {
      renderStats();
      const btn = document.getElementById("btnStartDaily");
      const note = document.getElementById("lobbyLockedMsg");
      const savedDaily = loadInProgress("daily");
      if (serverPlayedToday) {
        btn.disabled = true;
        btn.textContent = "Daily Completed";
        note.classList.remove("hidden");
        note.textContent = `Today's (${serverDateStr}) daily run is locked. Try Practice mode!`;
      } else if (savedDaily && savedDaily.dateStr === serverDateStr) {
        btn.disabled = false;
        btn.textContent = "Resume Daily";
        note.classList.add("hidden");
      } else {
        btn.disabled = false;
        btn.textContent = "Start Daily";
        note.classList.add("hidden");
      }
    }

    function openLobby() {
      locked = true; waitingContinue = false; continueWrap.classList.add("hidden");
      refreshLobby(); showView("lobby");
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

    function buildPracticeDeck() {
      const copy = [...BROAD_QUESTIONS];
      for (let i = copy.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [copy[i], copy[j]] = [copy[j], copy[i]];
      }
      return copy.slice(0, TOTAL_QUESTIONS);
    }

    function persistCurrentRun() {
      saveInProgress(mode, {
        dateStr: serverDateStr,
        deck, qIndex, score, hits, oaaHits,
        used: [...usedSet], history, timeLeft
      });
    }

    function startRound(selectedMode) {
      mode = selectedMode;
      if (mode === "daily" && serverPlayedToday) { openLobby(); return; }

      const saved = loadInProgress(mode);
      if (saved && (mode === "practice" || saved.dateStr === serverDateStr) && Array.isArray(saved.deck) && saved.deck.length === TOTAL_QUESTIONS) {
        deck = saved.deck; qIndex = saved.qIndex || 0; score = saved.score || 0;
        hits = saved.hits || 0; oaaHits = saved.oaaHits || 0;
        usedSet = new Set(saved.used || []); history = saved.history || [];
        timeLeft = typeof saved.timeLeft === "number" ? saved.timeLeft : SECONDS_PER_Q;
      } else {
        deck = mode === "daily" ? buildDailyDeck() : buildPracticeDeck();
        qIndex = 0; score = 0; hits = 0; oaaHits = 0;
        usedSet = new Set(); history = [];
        timeLeft = SECONDS_PER_Q;
        persistCurrentRun();
      }

      document.getElementById("statusLine").textContent = "";
      continueWrap.classList.add("hidden");
      showView("game");
      loadQuestion(true);
    }

    function loadQuestion(keepSavedTime = false) {
      if (qIndex >= TOTAL_QUESTIONS) { finishRound(); return; }
      const item = deck[qIndex];
      if (!keepSavedTime) timeLeft = SECONDS_PER_Q;
      locked = false; waitingContinue = false;
      ansInput.disabled = false; btnSubmit.disabled = false;
      continueWrap.classList.add("hidden");
      const prefix = mode === "practice" ? "PRACTICE • " : "";
      document.getElementById("qCounter").textContent = `${prefix}Question ${qIndex + 1} / ${TOTAL_QUESTIONS} • ${timeLeft.toFixed(1)}s`;
      document.getElementById("qPrompt").textContent = item.q;
      ansInput.value = ""; ansInput.focus();
    }

    function enterContinueState(record) {
      history.push(record);
      locked = true; waitingContinue = true;
      ansInput.disabled = true; btnSubmit.disabled = true;
      persistCurrentRun();
      continueWrap.classList.remove("hidden");
      btnContinue.focus();
    }

    function continueNextQuestion() {
      if (!waitingContinue) return;
      waitingContinue = false; continueWrap.classList.add("hidden");
      document.getElementById("statusLine").textContent = "";
      qIndex++;
      persistCurrentRun();
      loadQuestion(false);
    }

    async function submitAnswer(isTimeout = false) {
      if (locked || waitingContinue || qIndex >= TOTAL_QUESTIONS) return;
      const item = deck[qIndex];
      const statusEl = document.getElementById("statusLine");

      if (isTimeout) {
        playMissSfx(); triggerIronFlight(0, true);
        statusEl.innerHTML = `<span class="bad">Time's up</span>`;
        enterContinueState({ qNum: qIndex + 1, cat: item.cat, filter: item.filter, label: "Timed Out", answer: "—", pts: 0 });
        return;
      }

      const raw = ansInput.value;
      if (!raw.trim()) return;

      locked = true;
      let res = { valid: false };
      try {
        const r = await fetch("/api/validate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ answer: raw, filter_tag: item.filter })
        });
        if (r.ok) res = await r.json();
      } catch (e) {}

      if (res.valid) {
        const key = normalizeText(res.name);
        if (usedSet.has(key)) {
          locked = false;
          playMissSfx(); triggerIronFlight(0, true);
          statusEl.innerHTML = `<span class="warn">Already used this round, try again</span>`;
          ansInput.select(); ansInput.focus();
          return;
        }
        usedSet.add(key);
        const pts = res.pts;
        score += pts; hits++;
        if (pts === 100) oaaHits++;
        playHitSfx(pts); triggerIronFlight(pts, false, res.name);

        const cls = pts === 100 ? "oaa-txt" : (pts === 85 ? "omega-txt" : "ok");
        statusEl.innerHTML = `<span class="${cls}">+${pts} pts (${res.label}) — ${res.name}</span>`;
        enterContinueState({ qNum: qIndex + 1, cat: item.cat, filter: item.filter, label: res.label, answer: res.name, pts });
      } else {
        locked = false;
        playMissSfx(); triggerIronFlight(0, true);
        statusEl.innerHTML = `<span class="bad">Wrong answer, try again!</span>`;
        ansInput.select(); ansInput.focus();
      }
    }

    function renderKrillionBreakdown(runHistory, runDeck) {
      const tiersOrder = ["100", "85", "60", "30", "15", "10"];
      const tabsEl = document.getElementById("tierTabs");
      const groupsEl = document.getElementById("tierGroups");
      const hitNames = new Set((runHistory || []).map((h) => normalizeText(h.answer || "")));

      let activeTier = "ALL";
      tabsEl.innerHTML = "";

      const makeTab = (key, label) => {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "tab-btn" + (activeTier === key ? " active" : "");
        b.textContent = label;
        b.addEventListener("click", () => {
          activeTier = key;
          tabsEl.querySelectorAll(".tab-btn").forEach((x) => x.classList.remove("active"));
          b.classList.add("active");
          drawGroups();
        });
        tabsEl.appendChild(b);
      };

      makeTab("ALL", "All Tiers");
      for (const t of tiersOrder) makeTab(t, `${t} pts`);

      function drawGroups() {
        groupsEl.innerHTML = "";
        const entries = DB.entries || [];
        const questions = runDeck && runDeck.length ? runDeck : BROAD_QUESTIONS;

        for (const q of questions) {
          const pool = entries.filter((e) => !q.filter || (e.categories || []).includes(q.filter));
          const card = document.createElement("div");
          card.className = "tier-group";
          card.innerHTML = `<div class="tier-group-title">${q.cat}</div>`;
          const chipsWrap = document.createElement("div");
          chipsWrap.className = "chips";

          const shown = pool
            .filter((e) => activeTier === "ALL" || String(e.pts) === activeTier)
            .sort((a, b) => b.pts - a.pts || a.name.localeCompare(b.name));

          for (const e of shown) {
            const chip = document.createElement("span");
            const isHit = hitNames.has(normalizeText(e.name));
            chip.className = "chip" + (isHit ? " hit" : "");
            chip.textContent = `${e.name} (${e.pts})`;
            chipsWrap.appendChild(chip);
          }
          card.appendChild(chipsWrap);
          groupsEl.appendChild(card);
        }
      }
      drawGroups();
    }

    function ptsToEmoji(pts) {
      if (pts === 100) return "🟪";
      if (pts === 85) return "🟦";
      if (pts === 60) return "🟨";
      if (pts === 30) return "🟩";
      if (pts === 15) return "🟧";
      if (pts === 10) return "🟥";
      return "⬛";
    }

    async function shareResult() {
      if (!lastFinishedRecord) return;
      const r = lastFinishedRecord;
      const grid = (r.history || []).map((h) => ptsToEmoji(h.pts)).join("");
      const tag = lastFinishedMode === "practice" ? "PRACTICE" : serverDateStr;
      const text = `MAVELLION (${tag})\n${grid}\nScore: ${r.score} pts • Hits: ${r.hits}/${TOTAL_QUESTIONS} • OAA: ${r.oaa_hits}×`;
      const btn = document.getElementById("btnShare");
      try {
        await navigator.clipboard.writeText(text);
        btn.textContent = "Copied!";
      } catch (e) {
        btn.textContent = "Copy Failed";
      }
      setTimeout(() => { btn.textContent = "Share Result"; }, 1600);
    }

    async function finishRound() {
      locked = true; waitingContinue = false; continueWrap.classList.add("hidden");
      clearInProgress(mode);
      lastFinishedMode = mode;

      let record = { hits, oaa_hits: oaaHits, score, history, signature: "" };
      if (mode === "daily") {
        try {
          const res = await fetch("/api/finish", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              player_id: PLAYER_ID, date_str: serverDateStr,
              hits, oaa_hits: oaaHits, score, history
            })
          });
          const data = await res.json();
          if (res.ok || res.status === 409) {
            serverPlayedToday = true;
            record = data.run || data;
          }
        } catch (e) {}
        recordDailyStats(serverDateStr, record.score);
      }

      lastFinishedRecord = record;
      showView("end");
      document.getElementById("endTitle").textContent =
        mode === "practice" ? "Practice Complete (7 / 7)" : "Daily Complete (7 / 7)";
      document.getElementById("endStats").textContent =
        `Valid: ${record.hits} / ${TOTAL_QUESTIONS} • ONE ABOVE ALL: ${record.oaa_hits}× • Total: ${record.score} pts` +
        (mode === "daily" && record.signature ? ` • Verified #${record.signature}` : "");

      const list = document.getElementById("historyList");
      list.innerHTML = "";
      for (const h of (record.history || [])) {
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
      renderKrillionBreakdown(record.history || [], deck);
    }

    document.getElementById("btnStartDaily").addEventListener("click", () => startRound("daily"));
    document.getElementById("btnStartPractice").addEventListener("click", () => startRound("practice"));
    document.getElementById("btnEndPractice").addEventListener("click", () => startRound("practice"));
    document.getElementById("btnShare").addEventListener("click", shareResult);
    document.getElementById("btnLobby").addEventListener("click", openLobby);
    document.getElementById("btnEndLobby").addEventListener("click", openLobby);
    btnSubmit.addEventListener("click", () => submitAnswer(false));
    btnContinue.addEventListener("click", continueNextQuestion);
    ansInput.addEventListener("keydown", (e) => { if (e.key === "Enter") submitAnswer(false); });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && waitingContinue && !document.getElementById("gameView").classList.contains("hidden")) {
        e.preventDefault(); continueNextQuestion();
      }
    });
    document.getElementById("btnSound").addEventListener("click", () => {
      sfxEnabled = !sfxEnabled;
      document.getElementById("btnSound").textContent = sfxEnabled ? "SFX: ON" : "SFX: OFF";
    });

    let saveTimer = 0;
    function loop(now) {
      requestAnimationFrame(loop);
      const dt = Math.min(0.1, (now - lastTick) / 1000);
      lastTick = now;
      if (!document.getElementById("gameView").classList.contains("hidden")) {
        updateAndDrawIronMan(dt, now);
        if (!locked && !waitingContinue && qIndex < TOTAL_QUESTIONS) {
          timeLeft = Math.max(0, timeLeft - dt);
          const prefix = mode === "practice" ? "PRACTICE • " : "";
          document.getElementById("qCounter").textContent =
            `${prefix}Question ${qIndex + 1} / ${TOTAL_QUESTIONS} • ${timeLeft.toFixed(1)}s`;
          saveTimer += dt;
          if (saveTimer >= 1.5) { saveTimer = 0; persistCurrentRun(); }
          if (timeLeft <= 0) submitAnswer(true);
        }
      }
    }

    initApp().then(() => {
      resizeCanvas();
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
