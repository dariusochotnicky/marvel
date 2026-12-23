import hashlib
import hmac
import json
import os
import random
import re
import unicodedata
from datetime import datetime, timezone
from difflib import get_close_matches
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "marvel_db.json"
RUNS_PATH = BASE_DIR / "data" / "daily_runs.json"
SECRET_KEY = os.environ.get("MAVELLION_SECRET", "mavellion-dev-secret-change-in-prod").encode("utf-8")

# 100 viac niche otázok (bez príliš širokých "Name any character / MCU / Earth" otázok)
BROAD_QUESTIONS = [
    {"id": "q_001", "cat": "Symbiote Hosts & Kin", "filter": "symbiote", "q": "Name a symbiote, bonded host, or Klyntar threat:"},
    {"id": "q_002", "cat": "Mystic Relics & Tomes", "filter": "magic", "q": "Name a sorcerer, demon, spellbook, or cursed relic:"},
    {"id": "q_003", "cat": "Pantheon & Realms", "filter": "mythic", "q": "Name a god, valkyrie, mythic weapon, or divine realm:"},
    {"id": "q_004", "cat": "Fox Mutant Era", "filter": "fox", "q": "Name a character, team, or storyline from Fox's X/FF films:"},
    {"id": "q_005", "cat": "Sony Spider-Lore", "filter": "sony", "q": "Name a Spider-Verse variant, rogue, or Sony-era character:"},
    {"id": "q_006", "cat": "Major Crossovers", "filter": "event", "q": "Name a Marvel war, crisis, or crossover event:"},
    {"id": "q_007", "cat": "Weapons & Armor", "filter": "artifact", "q": "Name an iconic Marvel weapon, suit, metal, or relic:"},
    {"id": "q_008", "cat": "Off-World & Pocket Realms", "filter": "place", "q": "Name a Marvel planet, dimension, base, or hidden nation:"},
    {"id": "q_009", "cat": "Covert & Strike Teams", "filter": "team", "q": "Name a specialized Marvel squad, agency, or faction:"},
    {"id": "q_010", "cat": "Morally Gray Outlaws", "filter": "antihero", "q": "Name a Marvel anti-hero or lethal vigilante:"},
    {"id": "q_011", "cat": "Abstract & Deep Space", "filter": "cosmic", "q": "Name a Celestial, herald, abstract entity, or cosmic menace:"},
    {"id": "q_012", "cat": "Omega & Krakoa Mutants", "filter": "mutant", "q": "Name a mutant from X-Men, X-Force, or Krakoa lore:"},
    {"id": "q_013", "cat": "Underworld & Syndicates", "filter": "street", "q": "Name a street-tier vigilante, crime boss, or merc:"},
    {"id": "q_014", "cat": "Symbiote Villains", "filter": "symbiote", "q": "Name a hostile symbiote spawn or dark Klyntar force:"},
    {"id": "q_015", "cat": "Dark Dimension Lore", "filter": "magic", "q": "Name a magic user or artifact tied to the arcane arts:"},
    {"id": "q_016", "cat": "Asgardian Armory", "filter": "mythic", "q": "Name a Norse/mythic figure or weapon in Marvel:"},
    {"id": "q_017", "cat": "Mutant Brotherhood", "filter": "fox", "q": "Name a mutant villain or rival from the Fox era:"},
    {"id": "q_018", "cat": "Spider-Rogues Gallery", "filter": "sony", "q": "Name a Spider-Man villain or supporting cast member:"},
    {"id": "q_019", "cat": "Multiverse Sagas", "filter": "event", "q": "Name a timeline-shattering or universe-wide Marvel arc:"},
    {"id": "q_020", "cat": "Infinity & Vault Tech", "filter": "artifact", "q": "Name a stone, cube, reactor, or signature gadget:"},
    {"id": "q_021", "cat": "Sanctums & Strongholds", "filter": "place", "q": "Name a notable headquarters, city, or realm:"},
    {"id": "q_022", "cat": "Syndicates & Councils", "filter": "team", "q": "Name a secret society, council, or villain cabal:"},
    {"id": "q_023", "cat": "Mercenaries & Revenants", "filter": "antihero", "q": "Name a Marvel character who walks the anti-hero line:"},
    {"id": "q_024", "cat": "Heralds & Judges", "filter": "cosmic", "q": "Name a cosmic ruler, judge, or planet-scale being:"},
    {"id": "q_025", "cat": "X-Force & Academy", "filter": "mutant", "q": "Name a student, telepath, or X-team member:"},
    {"id": "q_026", "cat": "Hell's Kitchen & Noir", "filter": "street", "q": "Name a gritty street-level character in Marvel:"},
    {"id": "q_027", "cat": "Symbiote Bonding", "filter": "symbiote", "q": "Name a character famous for bonding with a symbiote:"},
    {"id": "q_028", "cat": "Eldritch Threats", "filter": "magic", "q": "Name a demon lord, mystic entity, or grimoire:"},
    {"id": "q_029", "cat": "Olympus & Heliopolis", "filter": "mythic", "q": "Name a non-Asgardian god or mythic patron:"},
    {"id_030", "cat": "Weapon X & Sentinels", "filter": "fox", "q": "Name a mutant weaponized or hunted in Fox lore:"},
    {"id": "q_031", "cat": "Clone & Variant Net", "filter": "sony", "q": "Name a clone, alternate Spider, or symbiote host:"},
    {"id": "q_032", "cat": "Civil & Mutant Wars", "filter": "event", "q": "Name a faction war or ideological conflict in Marvel:"},
    {"id": "q_033", "cat": "Cursed Blades", "filter": "artifact", "q": "Name a sword, hammer, or relic with a dark legacy:"},
    {"id": "q_034", "cat": "Negative & Quantum", "filter": "place", "q": "Name an exotic realm or micro/macro dimension:"},
    {"id": "q_035", "cat": "Cosmic Factions", "filter": "team", "q": "Name an empire, corps, or spacefaring group:"},
    {"id": "q_036", "cat": "Lethal Protectors", "filter": "antihero", "q": "Name an anti-hero known for brutal methods:"},
    {"id": "q_037", "cat": "Annihilation Front", "filter": "cosmic", "q": "Name a threat or hero from cosmic Marvel:"},
    {"id": "q_038", "cat": "Mutant Villains", "filter": "mutant", "q": "Name a mutant antagonist or mastermind:"},
    {"id": "q_039", "cat": "Bounty & Hitmen", "filter": "street", "q": "Name an assassin, rival, or street villain:"},
    {"id": "q_040", "cat": "Klyntar Pantheon", "filter": "symbiote", "q": "Name anything tied to symbiotes or Knull:"},
    {"id": "q_041", "cat": "Sorcerer Circle", "filter": "magic", "q": "Name a character linked to magic or witchcraft:"},
    {"id": "q_042", "cat": "Ragnarok & Doom", "filter": "mythic", "q": "Name a mythic destroyer, king, or artifact:"},
    {"id": "q_043", "cat": "First Class & Days", "filter": "fox", "q": "Name a mutant from Fox's prequel or crossover films:"},
    {"id": "q_044", "cat": "Daily Bugle & Allies", "filter": "sony", "q": "Name a Spider-Man ally, mentor, or villain:"},
    {"id": "q_045", "cat": "Symbiote Crossovers", "filter": "event", "q": "Name a symbiote-centric or cosmic event:"},
    {"id": "q_046", "cat": "Exotic Alloys", "filter": "artifact", "q": "Name a rare metal, shield, or tech artifact:"},
    {"id": "q_047", "cat": "Sovereign Nations", "filter": "place", "q": "Name a fictional country or island nation in Marvel:"},
    {"id": "q_048", "cat": "Mutant Squads", "filter": "team", "q": "Name an X-affiliated team or mutant faction:"},
    {"id": "q_049", "cat": "Redemption Arcs", "filter": "antihero", "q": "Name a villain-turned-antihero or rogue ally:"},
    {"id": "q_050", "cat": "Singularity Beings", "filter": "cosmic", "q": "Name an entity beyond normal planetary scale:"},
    {"id": "q_051", "cat": "Telepaths & Speedsters", "filter": "mutant", "q": "Name a mutant hero with powers from X-lore:"},
    {"id": "q_052", "cat": "Masked Vigilantes", "filter": "street", "q": "Name a street-level hero who patrols cities:"},
    {"id": "q_053", "cat": "Deep Cut Symbiotes", "filter": "symbiote", "q": "Name a lesser-known symbiote or host:"},
    {"id": "q_054", "cat": "Occult Artifacts", "filter": "magic", "q": "Name a book, wand, cloak, or mystic item:"},
    {"id": "q_055", "cat": "Divine Patrons", "filter": "mythic", "q": "Name a mythic god, monster, or realm:"},
    {"id": "q_056", "cat": "New Mutants Era", "filter": "fox", "q": "Name a character from Fox's extended mutant roster:"},
    {"id": "q_057", "cat": "Sinister & Symbiote", "filter": "sony", "q": "Name a Spider-Man villain or symbiote threat:"},
    {"id": "q_058", "cat": "Secret Wars & Siege", "filter": "event", "q": "Name a major Marvel storyline or crossover:"},
    {"id": "q_059", "cat": "Reliquary Pieces", "filter": "artifact", "q": "Name a Marvel artifact or signature weapon:"},
    {"id": "q_060", "cat": "Cosmic Arenas", "filter": "place", "q": "Name a junk world, moon, or space station:"},
    {"id": "q_061", "cat": "Villain Teams", "filter": "team", "q": "Name a Marvel villain group or syndicate:"},
    {"id": "q_062", "cat": "Midnight Outlaws", "filter": "antihero", "q": "Name a supernatural or street anti-hero:"},
    {"id": "q_063", "cat": "Nova & Guardians", "filter": "cosmic", "q": "Name a cosmic character or empire figure:"},
    {"id": "q_064", "cat": "Genosha & Limbo", "filter": "mutant", "q": "Name a mutant character tied to X-history:"},
    {"id": "q_065", "cat": "Syndicate Enforcers", "filter": "street", "q": "Name a street-tier villain or vigilante:"},
    {"id": "q_066", "cat": "Hive Mind", "filter": "symbiote", "q": "Name anything from the symbiote mythos:"},
    {"id": "q_067", "cat": "Astral Sorcery", "filter": "magic", "q": "Name a mystic character or artifact:"},
    {"id": "q_068", "cat": "Allfather & Kin", "filter": "mythic", "q": "Name a mythic Marvel character or relic:"},
    {"id": "q_069", "cat": "Dark Phoenix Era", "filter": "fox", "q": "Name a Fox-era mutant, team, or event:"},
    {"id": "q_070", "cat": "Spider-Verse Allies", "filter": "sony", "q": "Name a character from Spider-Verse / Sony lore:"},
    {"id": "q_071", "cat": "Judgment & Reign", "filter": "event", "q": "Name a Marvel event, war, or saga:"},
    {"id": "q_072", "cat": "Stark & Pym Tech", "filter": "artifact", "q": "Name a piece of Marvel gear, armor, or relic:"},
    {"id": "q_073", "cat": "Hidden Sanctuaries", "filter": "place", "q": "Name a Marvel location, realm, or city:"},
    {"id": "q_074", "cat": "Strike Factions", "filter": "team", "q": "Name a Marvel team or organization:"},
    {"id": "q_075", "cat": "Wildcard Outlaws", "filter": "antihero", "q": "Name a Marvel anti-hero:"},
    {"id": "q_076", "cat": "Eternal & Celestial", "filter": "cosmic", "q": "Name a cosmic Marvel entry:"},
    {"id": "q_077", "cat": "Mutantkind Roster", "filter": "mutant", "q": "Name a mutant in Marvel:"},
    {"id": "q_078", "cat": "Alleyway Legends", "filter": "street", "q": "Name a street-level Marvel figure:"},
    {"id": "q_079", "cat": "Klyntar Spawn", "filter": "symbiote", "q": "Name a symbiote or host:"},
    {"id": "q_080", "cat": "Grimoire & Sigil", "filter": "magic", "q": "Name something magical in Marvel:"},
    {"id": "q_081", "cat": "Mythic Relics", "filter": "mythic", "q": "Name a god or mythic weapon:"},
    {"id": "q_082", "cat": "Cerebro Files", "filter": "fox", "q": "Name a Fox-universe entry:"},
    {"id": "q_083", "cat": "Web Variants", "filter": "sony", "q": "Name a Sony/Spider-Verse entry:"},
    {"id": "q_084", "cat": "World-Shaking Arcs", "filter": "event", "q": "Name a Marvel crossover event:"},
    {"id": "q_085", "cat": "Vault Weapons", "filter": "artifact", "q": "Name a Marvel weapon or artifact:"},
    {"id": "q_086", "cat": "Outer Realms", "filter": "place", "q": "Name a Marvel realm or planet:"},
    {"id": "q_087", "cat": "Rival Leagues", "filter": "team", "q": "Name a Marvel faction or team:"},
    {"id": "q_088", "cat": "Lone Wolves", "filter": "antihero", "q": "Name a Marvel anti-hero or vigilante:"},
    {"id": "q_089", "cat": "Starborn", "filter": "cosmic", "q": "Name a cosmic being or threat:"},
    {"id": "q_090", "cat": "X-Archives", "filter": "mutant", "q": "Name an X-lore character or team:"},
    {"id": "q_091", "cat": "City Shadows", "filter": "street", "q": "Name a street-tier character:"},
    {"id": "q_092", "cat": "Symbiote Codex", "filter": "symbiote", "q": "Name a symbiote entity:"},
    {"id": "q_093", "cat": "Arcane Sanctum", "filter": "magic", "q": "Name a mystic figure or relic:"},
    {"id": "q_094", "cat": "Gods & Titans", "filter": "mythic", "q": "Name a mythic figure:"},
    {"id": "q_095", "cat": "Mutant Films", "filter": "fox", "q": "Name a Fox-era character:"},
    {"id": "q_096", "cat": "Spider-Chronicles", "filter": "sony", "q": "Name a Spider-Verse character:"},
    {"id": "q_097", "cat": "Cataclysms", "filter": "event", "q": "Name a Marvel event:"},
    {"id": "q_098", "cat": "Relics", "filter": "artifact", "q": "Name a Marvel artifact:"},
    {"id": "q_099", "cat": "Realms", "filter": "place", "q": "Name a Marvel location:"},
    {"id": "q_100", "cat": "Factions", "filter": "team", "q": "Name a Marvel team:"},
]


def normalize_text(s: str) -> str:
    nfkd = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    cleaned = re.sub(r"[^a-z0-9\s]", " ", nfkd.lower())
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if cleaned.startswith("the "):
        cleaned = cleaned[4:]
    return cleaned


def load_marvel_db() -> tuple[dict, dict[str, dict], list[str]]:
    default_tiers = {
        "10": "Civilian",
        "15": "Street Hero",
        "30": "Avenger",
        "60": "Cosmic",
        "85": "Omega",
        "100": "ONE ABOVE ALL",
    }
    if not DB_PATH.exists():
        return {"tiers": default_tiers, "entries": []}, {}, []

    data = json.loads(DB_PATH.read_text(encoding="utf-8"))
    tiers = data.get("tiers", default_tiers)
    entries = []
    alias_index: dict[str, dict] = {}

    for entry in data.get("entries", []):
        clean = {
            "name": entry["name"],
            "aliases": entry.get("aliases", []),
            "categories": entry.get("categories", []),
            "pts": int(entry["pts"]),
        }
        entries.append(clean)

        norm_name = normalize_text(clean["name"])
        if norm_name and norm_name not in alias_index:
            alias_index[norm_name] = clean
        for al in clean["aliases"]:
            nal = normalize_text(al)
            if nal and nal not in alias_index:
                alias_index[nal] = clean

    return {"tiers": tiers, "entries": entries}, alias_index, list(alias_index.keys())


DB_CACHE, ALIAS_INDEX, ALL_KEYS = load_marvel_db()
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
    return load_persisted_runs().get(key)


def sign_run(player_id: str, date_str: str, score: int, hits: int) -> str:
    msg = f"{player_id}|{date_str}|{score}|{hits}".encode("utf-8")
    return hmac.new(SECRET_KEY, msg, hashlib.sha256).hexdigest()[:24]


def current_utc_date() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def get_daily_questions(day_str: str, total: int = 7) -> list[dict]:
    rng = random.Random(day_str)
    pool = BROAD_QUESTIONS[:]
    rng.shuffle(pool)
    selected = []
    used_filters = set()
    for q in pool:
        if len(selected) >= total:
            break
        if q["filter"] not in used_filters:
            selected.append(q)
            used_filters.add(q["filter"])
    for q in pool:
        if len(selected) >= total:
            break
        if q not in selected:
            selected.append(q)
    return selected


def find_entry(raw_answer: str, filter_tag: str) -> dict | None:
    norm = normalize_text(raw_answer)
    if not norm:
        return None

    entry = ALIAS_INDEX.get(norm)
    if entry and (not filter_tag or filter_tag in entry["categories"]):
        return entry

    if len(norm) <= 2:
        return None

    cutoff = 0.84 if len(norm) >= 6 else 0.88
    for match in get_close_matches(norm, ALL_KEYS, n=4, cutoff=cutoff):
        cand = ALIAS_INDEX[match]
        if not filter_tag or filter_tag in cand["categories"]:
            return cand
    return None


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
def daily_status(request: Request, player_id: str = "anon"):
    date_str = current_utc_date()
    existing = get_persisted_run(player_id, date_str)
    return {
        "date_str": date_str,
        "played": existing is not None,
        "run": existing,
        "questions": get_daily_questions(date_str, total=7),
    }


@app.post("/api/validate")
def validate_answer(req: ValidateRequest):
    entry = find_entry(req.answer, req.filter_tag)
    if not entry:
        return {"valid": False}
    pts = entry["pts"]
    tiers = DB_CACHE["tiers"]
    return {
        "valid": True,
        "name": entry["name"],
        "pts": pts,
        "label": tiers.get(str(pts), f"{pts} pts"),
    }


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
      color: #f8fafc; min-height: 100vh; display: flex;
      justify-content: center; align-items: center; padding: 16px 12px;
    }
    .app {
      width: 100%; max-width: 840px; background: rgba(13, 21, 38, 0.95);
      border: 1px solid rgba(248, 113, 113, 0.25); border-radius: 22px; padding: 20px;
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
      flex: 1; min-height: 36vh; background: #050912;
      border: 1px solid rgba(148, 163, 184, 0.22); border-radius: 18px;
      overflow: hidden; position: relative;
    }
    #ironCanvas { width: 100%; height: 100%; min-height: 250px; display: block; }
    .hit-badge {
      position: absolute; top: 14px; left: 50%; transform: translateX(-50%);
      background: rgba(9, 13, 22, 0.88); border: 1px solid rgba(250, 204, 21, 0.65);
      color: #fef08a; padding: 6px 14px; border-radius: 999px;
      font-weight: 900; font-size: 0.92rem; opacity: 0; transition: opacity 0.25s ease; pointer-events: none;
    }
    .hit-badge.show { opacity: 1; }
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
    .tier-groups { display: flex; flex-direction: column; gap: 12px; max-height: 360px; overflow-y: auto; }
    .tier-group { border: 1px solid rgba(148, 163, 184, 0.16); border-radius: 12px; padding: 12px 14px; background: #050912; }
    .tier-group-title { font-size: 0.86rem; font-weight: 800; color: #facc15; }
    .tier-group-q { font-size: 0.78rem; color: #94a3b8; margin: 2px 0 8px; }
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
        7 niche Marvel prompts per day (100-question pool), 25 seconds each. Press Enter after an answer to continue.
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
        <h3>Possible Answers by Today's Questions</h3>
        <div class="tier-tabs" id="tierTabs"></div>
        <div class="tier-groups" id="tierGroups"></div>
      </div>
    </div>
  </div>

  <script>
    const TOTAL_QUESTIONS = 7;
    const SECONDS_PER_Q = 25.0;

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
    let serverDailyQuestions = [];
    let lastFinishedRecord = null;
    let lastFinishedMode = "daily";

    function normalizeText(str) {
      return str.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase().replace(/[^a-z0-9\\s-]/g, "").trim();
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
      try { localStorage.setItem(STATS_KEY, JSON.stringify({ lastDate: dateStr, plays, totalScore, best, streak })); } catch (e) {}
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
          serverDailyQuestions = st.questions || [];
        }
      } catch (e) {}
    }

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
        btn.disabled = true; btn.textContent = "Daily Completed";
        note.classList.remove("hidden");
        note.textContent = `Today's (${serverDateStr}) daily run is locked. Try Practice mode!`;
      } else if (savedDaily && savedDaily.dateStr === serverDateStr) {
        btn.disabled = false; btn.textContent = "Resume Daily"; note.classList.add("hidden");
      } else {
        btn.disabled = false; btn.textContent = "Start Daily"; note.classList.add("hidden");
      }
    }

    function openLobby() {
      locked = true; waitingContinue = false; continueWrap.classList.add("hidden");
      refreshLobby(); showView("lobby");
    }

    function persistCurrentRun() {
      saveInProgress(mode, { dateStr: serverDateStr, deck, qIndex, score, hits, oaaHits, used: [...usedSet], history, timeLeft });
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
        deck = serverDailyQuestions.length ? [...serverDailyQuestions] : [];
        qIndex = 0; score = 0; hits = 0; oaaHits = 0;
        usedSet = new Set(); history = []; timeLeft = SECONDS_PER_Q;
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
      qIndex++; persistCurrentRun(); loadQuestion(false);
    }

    async function submitAnswer(isTimeout = false) {
      if (locked || waitingContinue || qIndex >= TOTAL_QUESTIONS) return;
      const item = deck[qIndex];
      const statusEl = document.getElementById("statusLine");

      if (isTimeout) {
        playMissSfx(); triggerIronFlight(0, true);
        statusEl.innerHTML = `<span class="bad">Time's up</span>`;
        enterContinueState({ qNum: qIndex + 1, cat: item.cat, q: item.q, filter: item.filter, label: "Timed Out", answer: "—", pts: 0 });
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
          locked = false; playMissSfx(); triggerIronFlight(0, true);
          statusEl.innerHTML = `<span class="warn">Already used this round, try again</span>`;
          ansInput.select(); ansInput.focus(); return;
        }
        usedSet.add(key);
        const pts = res.pts;
        score += pts; hits++; if (pts === 100) oaaHits++;
        playHitSfx(pts); triggerIronFlight(pts, false, res.name);
        const cls = pts === 100 ? "oaa-txt" : (pts === 85 ? "omega-txt" : "ok");
        statusEl.innerHTML = `<span class="${cls}">+${pts} pts (${res.label}) — ${res.name}</span>`;
        enterContinueState({ qNum: qIndex + 1, cat: item.cat, q: item.q, filter: item.filter, label: res.label, answer: res.name, pts });
      } else {
        locked = false; playMissSfx(); triggerIronFlight(0, true);
        statusEl.innerHTML = `<span class="bad">Wrong answer, try again!</span>`;
        ansInput.select(); ansInput.focus();
      }
    }

    function renderAnswersByQuestions(runHistory, runDeck) {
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
          b.classList.add("active"); drawGroups();
        });
        tabsEl.appendChild(b);
      };

      makeTab("ALL", "All Tiers");
      for (const t of tiersOrder) makeTab(t, `${t} pts`);

      function drawGroups() {
        groupsEl.innerHTML = "";
        const entries = DB.entries || [];
        (runDeck || []).forEach((q, idx) => {
          const pool = entries.filter((e) => !q.filter || (e.categories || []).includes(q.filter));
          const shown = pool
            .filter((e) => activeTier === "ALL" || String(e.pts) === activeTier)
            .sort((a, b) => b.pts - a.pts || a.name.localeCompare(b.name));

          const card = document.createElement("div");
          card.className = "tier-group";
          card.innerHTML = `
            <div class="tier-group-title">#${idx + 1} • ${q.cat} (${shown.length})</div>
            <div class="tier-group-q">${q.q}</div>
          `;
          const chipsWrap = document.createElement("div");
          chipsWrap.className = "chips";
          for (const e of shown) {
            const chip = document.createElement("span");
            chip.className = "chip" + (hitNames.has(normalizeText(e.name)) ? " hit" : "");
            chip.textContent = `${e.name} (${e.pts})`;
            chipsWrap.appendChild(chip);
          }
          card.appendChild(chipsWrap);
          groupsEl.appendChild(card);
        });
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
      const text = `MAVELLION (${tag})\\n${grid}\\nScore: ${r.score} pts • Hits: ${r.hits}/${TOTAL_QUESTIONS} • OAA: ${r.oaa_hits}×`;
      const btn = document.getElementById("btnShare");
      try { await navigator.clipboard.writeText(text); btn.textContent = "Copied!"; }
      catch (e) { btn.textContent = "Copy Failed"; }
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
            method: "POST", headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ player_id: PLAYER_ID, date_str: serverDateStr, hits, oaa_hits: oaaHits, score, history })
          });
          const data = await res.json();
          if (res.ok || res.status === 409) { serverPlayedToday = true; record = data.run || data; }
        } catch (e) {}
        recordDailyStats(serverDateStr, record.score);
      }
      lastFinishedRecord = record;
      showView("end");
      document.getElementById("endTitle").textContent = mode === "practice" ? "Practice Complete (7 / 7)" : "Daily Complete (7 / 7)";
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
          <div><div class="hist-q">#${h.qNum} • ${h.cat}</div><strong>${h.answer}</strong> <span style="color:#94a3b8;">(${h.label})</span></div>
          <span class="${ptsClass}">+${h.pts} pts</span>`;
        list.appendChild(row);
      }
      renderAnswersByQuestions(record.history || [], deck);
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
          document.getElementById("qCounter").textContent = `${prefix}Question ${qIndex + 1} / ${TOTAL_QUESTIONS} • ${timeLeft.toFixed(1)}s`;
          saveTimer += dt;
          if (saveTimer >= 1.5) { saveTimer = 0; persistCurrentRun(); }
          if (timeLeft <= 0) submitAnswer(true);
        }
      }
    }

    initApp().then(() => { resizeCanvas(); openLobby(); requestAnimationFrame(loop); });
  </script>
</body>
</html>
"""

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
