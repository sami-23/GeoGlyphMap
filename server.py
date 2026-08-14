from flask import Flask, request, jsonify, render_template_string
from slugify import slugify
import math, random, uuid, os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=os.path.join(BASE_DIR, 'templates'),
                      static_folder=os.path.join(BASE_DIR, 'static'))

# ---------- Hardcoded country data ----------
COUNTRIES_RAW = [
    ("United States", "Washington D.C.", 38.9, -77.0, "North America", 331000000, 9833517, "US Dollar", ["English"],
     "The US has the world's largest economy by nominal GDP.", ["canada","mexico"], "U", [-125,25,-66,49]),
    ("Canada", "Ottawa", 45.4, -75.7, "North America", 38000000, 9984670, "Canadian Dollar", ["English","French"],
     "Canada has more lakes than the rest of the world combined.", ["united-states"], "C", [-141,42,-52,70]),
    ("Mexico", "Mexico City", 19.4, -99.1, "North America", 128000000, 1964375, "Mexican Peso", ["Spanish"],
     "Mexico City is built on the ruins of the Aztec capital Tenochtitlan.", ["united-states","guatemala"], "M", [-117,15,-87,32]),
    ("Brazil", "Brasília", -15.8, -47.9, "South America", 215000000, 8515767, "Brazilian Real", ["Portuguese"],
     "Brazil contains about 60% of the Amazon rainforest.", ["argentina","peru","colombia","venezuela"], "B", [-74,-33,-35,5]),
    ("Argentina", "Buenos Aires", -34.6, -58.4, "South America", 46000000, 2780400, "Argentine Peso", ["Spanish"],
     "Argentina is home to the world's southernmost city, Ushuaia.", ["brazil","chile","peru"], "A", [-73,-55,-53,-22]),
    ("Chile", "Santiago", -33.4, -70.6, "South America", 19000000, 756102, "Chilean Peso", ["Spanish"],
     "Chile's Atacama is the driest non-polar desert on Earth.", ["argentina","peru"], "H", [-75,-55,-66,-17]),
    ("Peru", "Lima", -12.0, -77.0, "South America", 33000000, 1285216, "Sol", ["Spanish","Quechua"],
     "Machu Picchu was built in the 15th century by the Incas.", ["brazil","chile","colombia"], "P", [-81,-18,-68,0]),
    ("Colombia", "Bogotá", 4.7, -74.1, "South America", 51000000, 1141748, "Colombian Peso", ["Spanish"],
     "Colombia is the world's leading source of emeralds.", ["brazil","peru","venezuela"], "O", [-79,-4,-66,12]),
    ("Venezuela", "Caracas", 10.5, -66.9, "South America", 28000000, 916445, "Bolívar", ["Spanish"],
     "Angel Falls in Venezuela is the world's highest waterfall.", ["brazil","colombia"], "V", [-73,0,-59,12]),
    ("United Kingdom", "London", 51.5, -0.1, "Europe", 67000000, 243610, "Pound Sterling", ["English"],
     "The UK's Big Ben tower is officially named Elizabeth Tower.", ["ireland"], "K", [-8,49,2,59]),
    ("Ireland", "Dublin", 53.3, -6.3, "Europe", 5000000, 70273, "Euro", ["English","Irish"],
     "Ireland has more sheep than people.", ["united-kingdom"], "R", [-10,51,-6,55]),
    ("France", "Paris", 48.9, 2.4, "Europe", 68000000, 551695, "Euro", ["French"],
     "France is the most visited country in the world.", ["spain","germany","italy","belgium"], "F", [-5,42,8,51]),
    ("Spain", "Madrid", 40.4, -3.7, "Europe", 47000000, 505990, "Euro", ["Spanish"],
     "Spain produces nearly half the world's olive oil.", ["france","portugal"], "E", [-9,36,3,44]),
    ("Portugal", "Lisbon", 38.7, -9.1, "Europe", 10000000, 92090, "Euro", ["Portuguese"],
     "Portugal is one of the oldest countries in Europe (1139).", ["spain"], "T", [-9,37,-6,42]),
    ("Germany", "Berlin", 52.5, 13.4, "Europe", 84000000, 357022, "Euro", ["German"],
     "Germany has over 1,500 different beers.", ["france","poland","netherlands","belgium"], "G", [6,47,15,55]),
    ("Italy", "Rome", 41.9, 12.5, "Europe", 59000000, 301340, "Euro", ["Italian"],
     "Italy has more UNESCO World Heritage sites than any country.", ["france","switzerland","austria"], "I", [7,36,18,47]),
    ("Poland", "Warsaw", 52.2, 21.0, "Europe", 38000000, 312696, "Złoty", ["Polish"],
     "Poland has the world's largest castle by area, Malbork.", ["germany","russia","ukraine"], "L", [14,49,24,55]),
    ("Russia", "Moscow", 55.8, 37.6, "Europe", 144000000, 17098242, "Russian Ruble", ["Russian"],
     "Russia spans 11 time zones — the most of any country.", ["china","poland","ukraine","kazakhstan"], "S", [30,42,180,78]),
    ("Ukraine", "Kyiv", 50.5, 30.5, "Europe", 41000000, 603500, "Hryvnia", ["Ukrainian"],
     "Ukraine is the largest country entirely within Europe.", ["russia","poland"], "N", [22,44,40,52]),
    ("China", "Beijing", 39.9, 116.4, "Asia", 1410000000, 9596961, "Yuan", ["Mandarin"],
     "The Great Wall of China is over 21,000 km long.", ["russia","india","mongolia","kazakhstan"], "C", [73,18,135,53]),
    ("India", "New Delhi", 28.6, 77.2, "Asia", 1400000000, 3287263, "Rupee", ["Hindi","English"],
     "India has the world's largest film industry by output.", ["china","pakistan","bangladesh"], "D", [68,8,97,35]),
    ("Japan", "Tokyo", 35.7, 139.7, "Asia", 125000000, 377975, "Yen", ["Japanese"],
     "Tokyo has been Japan's capital since 1869.", [], "J", [129,31,146,45]),
    ("South Korea", "Seoul", 37.6, 127.0, "Asia", 52000000, 100210, "Won", ["Korean"],
     "South Korea has the world's fastest average internet speed.", [], "K", [126,33,130,38]),
    ("Thailand", "Bangkok", 13.8, 100.5, "Asia", 70000000, 513120, "Baht", ["Thai"],
     "Thailand is the only Southeast Asian country never colonized.", [], "L", [97,6,105,20]),
    ("Indonesia", "Jakarta", -6.2, 106.8, "Asia", 275000000, 1904569, "Rupiah", ["Indonesian"],
     "Indonesia consists of over 17,000 islands.", [], "N", [95,-10,141,6]),
    ("Australia", "Canberra", -35.3, 149.1, "Oceania", 26000000, 7692024, "Australian Dollar", ["English"],
     "Australia is home to 21 of the 25 most venomous snakes.", [], "A", [113,-39,153,-11]),
    ("Egypt", "Cairo", 30.0, 31.2, "Africa", 104000000, 1001450, "Egyptian Pound", ["Arabic"],
     "The Great Pyramid of Giza is over 4,500 years old.", ["libya","sudan"], "Y", [25,22,35,32]),
    ("South Africa", "Pretoria", -25.7, 28.2, "Africa", 60000000, 1221037, "Rand", ["Zulu","English","Afrikaans"],
     "South Africa has three capital cities.", [], "Z", [16,-35,33,-22]),
    ("Nigeria", "Abuja", 9.1, 7.5, "Africa", 220000000, 923768, "Naira", ["English"],
     "Nigeria is Africa's most populous country.", [], "G", [3,4,15,14]),
    ("Kenya", "Nairobi", -1.3, 36.8, "Africa", 55000000, 580367, "Kenyan Shilling", ["Swahili","English"],
     "Kenya's Great Rift Valley is visible from space.", [], "Q", [34,-5,42,5]),
    ("Saudi Arabia", "Riyadh", 24.7, 46.7, "Asia", 36000000, 2149690, "Riyal", ["Arabic"],
     "Saudi Arabia has no rivers.", [], "W", [35,17,55,32]),
    ("Turkey", "Ankara", 39.9, 32.9, "Asia", 85000000, 783562, "Lira", ["Turkish"],
     "Turkey spans two continents: Europe and Asia.", [], "X", [26,36,45,42]),
]

COUNTRIES = {}
for name, cap, clat, clon, cont, pop, area, cur, langs, fact, neigh, ch, bbox in COUNTRIES_RAW:
    slug = slugify(name)
    COUNTRIES[slug] = {
        "slug": slug, "name": name, "capital": cap,
        "capital_lat": clat, "capital_lon": clon,
        "continent": cont, "population": pop, "area_km2": area,
        "currency": cur, "languages": langs, "fun_fact": fact,
        "neighbors": neigh, "ascii_char": ch,
        "bbox": bbox
    }

QUIZ_SESSIONS = {}

# ---------- Projections ----------
def project(lon, lat, proj):
    if proj == "mercator":
        lat = max(min(lat, 82), -82)
        y = math.log(math.tan(math.pi/4 + math.radians(lat)/2))
        y_max = math.log(math.tan(math.pi/4 + math.radians(82)/2))
        return (lon + 180) / 360.0, 1 - (y + y_max) / (2 * y_max)
    if proj == "robinson":
        # Simple approximation
        t = abs(lat) / 90.0
        x_scale = 1 - 0.3 * t * t
        return (lon * x_scale + 180) / 360.0, (90 - lat) / 180.0
    # equirectangular
    return (lon + 180) / 360.0, (90 - lat) / 180.0

def unproject_approx(px, py, proj, width, height):
    """Given pixel coords, return approx lon/lat (equirect inverse)."""
    lon = (px / width) * 360 - 180
    lat = 90 - (py / height) * 180
    return lon, lat

# ---------- Rasterizer ----------
def rasterize(width=120, height=40, projection="equirectangular"):
    grid = [['.' for _ in range(width)] for _ in range(height)]
    cell_map = {}
    country_pixels = []  # (area, slug, char, r0,r1,c0,c1)
    for slug, cty in COUNTRIES.items():
        min_lon, min_lat, max_lon, max_lat = cty["bbox"]
        # Get all 4 corners projected
        pts = [project(min_lon, min_lat, projection),
               project(max_lon, min_lat, projection),
               project(min_lon, max_lat, projection),
               project(max_lon, max_lat, projection)]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        c0 = max(0, int(min(xs) * width))
        c1 = min(width-1, int(max(xs) * width))
        r0 = max(0, int(min(ys) * height))
        r1 = min(height-1, int(max(ys) * height))
        area = (c1-c0+1) * (r1-r0+1)
        country_pixels.append((area, slug, cty["ascii_char"], r0, r1, c0, c1))
    # Sort largest first so smaller countries overwrite
    country_pixels.sort(reverse=True)
    for area, slug, ch, r0, r1, c0, c1 in country_pixels:
        for r in range(r0, r1+1):
            for c in range(c0, c1+1):
                # Border logic
                if r == r0 or r == r1:
                    grid[r][c] = '-'
                elif c == c0 or c == c1:
                    grid[r][c] = '|'
                else:
                    grid[r][c] = ch
                cell_map[f"{r},{c}"] = slug
    return {
        "projection": projection,
        "width": width,
        "height": height,
        "grid": [''.join(row) for row in grid],
        "cell_map": cell_map
    }

# ---------- Routes ----------
@app.route("/api/map")
def api_map():
    proj = request.args.get("projection", "equirectangular")
    w = int(request.args.get("width", 120))
    h = int(request.args.get("height", 40))
    return jsonify(rasterize(w, h, proj))

@app.route("/api/countries")
def api_countries():
    return jsonify({"countries": [
        {"slug": c["slug"], "name": c["name"], "capital": c["capital"],
         "continent": c["continent"], "population": c["population"],
         "area_km2": c["area_km2"], "fun_fact": c["fun_fact"]}
        for c in COUNTRIES.values()
    ]})

@app.route("/api/countries/<slug>")
def api_country(slug):
    c = COUNTRIES.get(slug)
    if not c:
        return jsonify({"error": "not found"}), 404
    return jsonify(c)

@app.route("/api/hover")
def api_hover():
    r = request.args.get("row")
    c = request.args.get("col")
    proj = request.args.get("projection", "equirectangular")
    if r is None or c is None:
        return jsonify({"slug": None})
    w = int(request.args.get("width", 120))
    h = int(request.args.get("height", 40))
    m = rasterize(w, h, proj)
    slug = m["cell_map"].get(f"{r},{c}")
    if not slug:
        return jsonify({"slug": None})
    cty = COUNTRIES[slug]
    return jsonify({"slug": slug, "name": cty["name"], "capital": cty["capital"],
                    "fun_fact": cty["fun_fact"], "ascii_char": cty["ascii_char"]})

@app.route("/api/quiz/question")
def api_quiz_question():
    exclude = set((request.args.get("exclude", "") or "").split(","))
    pool = [c for c in COUNTRIES.values() if c["slug"] not in exclude]
    if len(pool) < 4:
        pool = list(COUNTRIES.values())
    country = random.choice(pool)
    wrong = random.sample([c for c in COUNTRIES.values() if c["slug"] != country["slug"]], 3)
    choices = [country["capital"]] + [w["capital"] for w in wrong]
    random.shuffle(choices)
    qid = str(uuid.uuid4())
    QUIZ_SESSIONS[qid] = country["slug"]
    return jsonify({
        "question_id": qid,
        "country": country["name"],
        "country_slug": country["slug"],
        "choices": choices,
        "time_limit_seconds": 15
    })

@app.route("/api/quiz/answer", methods=["POST"])
def api_quiz_answer():
    data = request.get_json() or {}
    qid = data.get("question_id")
    slug = data.get("country_slug") or QUIZ_SESSIONS.get(qid)
    ans = data.get("answer", "")
    elapsed = float(data.get("elapsed_seconds", 15))
    c = COUNTRIES.get(slug)
    if not c:
        return jsonify({"error": "invalid"}), 400
    correct = ans.strip().lower() == c["capital"].strip().lower()
    pts = max(10, int(100 - elapsed * 6)) if correct else 0
    return jsonify({
        "correct": correct,
        "correct_answer": c["capital"],
        "points_earned": pts,
        "explanation": c["fun_fact"]
    })

@app.route("/api/projections")
def api_projections():
    return jsonify({"projections": [
        {"id": "equirectangular", "label": "Equirectangular", "description": "Simple lat/lon mapping"},
        {"id": "mercator", "label": "Mercator", "description": "Conformal cylindrical"},
        {"id": "robinson", "label": "Robinson (approx)", "description": "Compromise pseudo-cylindrical"}
    ]})

INDEX_HTML = r"""<!doctype html>
<html data-bs-theme="dark" lang="en">
<head>
<meta charset="utf-8">
<title>GeoGlyphMap — ASCII World Explorer</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=VT323&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#020608; --surface:#071016; --accent:#22ff88; --accent2:#7bffcf;
  --text:#c8ffe0; --muted:#4a8a6c; --danger:#ff5566; --warn:#ffcc33;
}
html,body{background:var(--bg);color:var(--text);font-family:'Inter',sans-serif;min-height:100vh;}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:1;
  background:repeating-linear-gradient(0deg,rgba(0,255,140,0.04) 0 1px,transparent 1px 3px);}
body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:2;
  background:radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.7) 100%);}
.container-app{position:relative;z-index:5;}
.navbar-app{background:linear-gradient(90deg,#031014,#052018);border-bottom:1px solid var(--accent);
  padding:.75rem 1.25rem;position:sticky;top:0;z-index:20;box-shadow:0 0 20px rgba(34,255,136,.15);}
.brand{font-family:'VT323',monospace;font-size:1.9rem;color:var(--accent);text-shadow:0 0 8px var(--accent);letter-spacing:2px;}
.btn-term{background:transparent;border:1px solid var(--accent);color:var(--accent);border-radius:6px;
  padding:.35rem .75rem;font-family:'VT323',monospace;font-size:1.05rem;transition:all .2s ease;margin-right:.35rem;}
.btn-term:hover{background:var(--accent);color:#001208;transform:translateY(-2px);box-shadow:0 4px 14px rgba(34,255,136,.35);}
.btn-term.active{background:var(--accent);color:#001208;}
.score-badge{background:linear-gradient(90deg,#0e3020,#154a30);color:var(--accent2);border:1px solid var(--accent);
  padding:.35rem .8rem;border-radius:20px;font-family:'VT323',monospace;font-size:1.1rem;}
main{padding:1rem 1.25rem;}
.map-card{background:var(--surface);border:1px solid var(--muted);border-radius:10px;
  padding:.75rem;box-shadow:inset 0 0 40px rgba(0,255,140,.05),0 4px 24px rgba(0,0,0,.5);overflow:auto;}
pre#map{font-family:'VT323',monospace;font-size:14px;line-height:14px;letter-spacing:0;margin:0;color:var(--muted);white-space:pre;}
pre#map span{cursor:default;transition:color .05s;}
pre#map span[data-slug]{color:var(--accent);cursor:pointer;}
pre#map span.active-country{color:#fff !important;background:rgba(34,255,136,.25);text-shadow:0 0 6px var(--accent);}
pre#map span:hover[data-slug]{background:rgba(34,255,136,.25);color:#fff;}
.sidebar{background:var(--surface);border:1px solid var(--muted);border-radius:10px;padding:1rem;min-height:400px;
  box-shadow:0 4px 24px rgba(0,0,0,.5);}
.sidebar h3{font-family:'VT323',monospace;color:var(--accent);text-shadow:0 0 6px var(--accent);letter-spacing:1px;}
.sidebar .kv{display:flex;justify-content:space-between;padding:.3rem 0;border-bottom:1px dashed rgba(74,138,108,.3);}
.sidebar .kv .k{color:var(--muted);}
.neighbor{display:inline-block;margin:.15rem;padding:.15rem .5rem;border:1px solid var(--muted);border-radius:4px;
  color:var(--accent2);cursor:pointer;font-family:'VT323',monospace;transition:all .2s;}
.neighbor:hover{background:var(--accent);color:#001208;border-color:var(--accent);}
.tooltip-box{position:fixed;background:#001a0e;border:1px solid var(--accent);color:var(--text);
  padding:.5rem .7rem;border-radius:6px;pointer-events:none;font-size:.85rem;max-width:280px;z-index:50;
  box-shadow:0 0 20px rgba(34,255,136,.4);display:none;}
.tooltip-box b{color:var(--accent);}
.quiz-box{padding:.5rem;}
.quiz-q{font-family:'VT323',monospace;font-size:1.5rem;color:var(--accent2);margin-bottom:.5rem;}
.quiz-choice{display:block;width:100%;text-align:left;margin-bottom:.5rem;padding:.6rem .9rem;background:#031a10;
  border:1px solid var(--muted);color:var(--text);border-radius:6px;transition:all .2s;cursor:pointer;font-family:'VT323',monospace;font-size:1.1rem;}
.quiz-choice:hover{border-color:var(--accent);transform:translateX(4px);background:#052818;}
.quiz-choice.correct{background:linear-gradient(90deg,#0a4a20,#1a7a40);border-color:var(--accent);color:#fff;}
.quiz-choice.wrong{background:linear-gradient(90deg,#4a0a0a,#7a1a1a);border-color:var(--danger);color:#fff;}
.timer-bar{height:6px;background:#032015;border-radius:3px;overflow:hidden;margin-bottom:.75rem;}
.timer-fill{height:100%;background:linear-gradient(90deg,var(--accent),var(--warn));width:100%;transition:width 1s linear;}
footer{text-align:center;padding:1rem;color:var(--muted);font-family:'VT323',monospace;border-top:1px solid rgba(74,138,108,.3);margin-top:1.5rem;}
.help-btn{background:transparent;border:1px solid var(--muted);color:var(--muted);border-radius:50%;width:28px;height:28px;padding:0;margin-left:.5rem;}
.help-btn:hover{border-color:var(--accent);color:var(--accent);}
.modal-content{background:var(--surface);border:1px solid var(--accent);color:var(--text);}
kbd{background:#031a10;color:var(--accent);border:1px solid var(--muted);padding:.1rem .4rem;border-radius:3px;font-family:'VT323',monospace;}
.grade{font-family:'VT323',monospace;font-size:5rem;color:var(--accent);text-shadow:0 0 20px var(--accent);text-align:center;}
</style>
</head>
<body>
<div class="container-app">
<nav class="navbar-app d-flex align-items-center flex-wrap">
  <div class="brand me-auto">[ GeoGlyphMap ]</div>
  <div class="me-3">
    <button class="btn-term proj-btn active" data-proj="equirectangular">[EQ]</button>
    <button class="btn-term proj-btn" data-proj="mercator">[MC]</button>
    <button class="btn-term proj-btn" data-proj="robinson">[RB]</button>
  </div>
  <button class="btn-term" id="quizBtn"><i class="bi bi-controller"></i> [QUIZ MODE]</button>
  <span class="score-badge ms-2" id="scoreBadge" style="display:none;">SCORE: <span id="scoreVal">0</span></span>
</nav>

<main>
<div class="row g-3">
  <div class="col-lg-8">
    <div class="map-card">
      <pre id="map">Loading world...</pre>
    </div>
  </div>
  <div class="col-lg-4">
    <div class="sidebar" id="sidebar">
      <h3>&gt; INFO_PANEL</h3>
      <p class="text-muted">Hover to explore. Click to inspect.</p>
      <div id="funfact" style="color:var(--accent2);font-style:italic;"></div>
    </div>
  </div>
</div>
</main>

<footer>
  GeoGlyphMap v1.0 | ASCII World Explorer | Data: Hardcoded GeoJSON Subset
  <button class="help-btn" data-bs-toggle="modal" data-bs-target="#helpModal">?</button>
</footer>
</div>

<div class="tooltip-box" id="tt"></div>

<div class="modal fade" id="helpModal" tabindex="-1"><div class="modal-dialog"><div class="modal-content">
  <div class="modal-header"><h5 class="modal-title" style="color:var(--accent);font-family:'VT323',monospace;">KEYBOARD SHORTCUTS</h5>
  <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button></div>
  <div class="modal-body">
    <p><kbd>H</kbd> Hover mode &nbsp; <kbd>Q</kbd> Quiz &nbsp; <kbd>1</kbd>/<kbd>2</kbd>/<kbd>3</kbd> Projections &nbsp; <kbd>ESC</kbd> Close/Reset</p>
  </div>
</div></div></div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
<script>
let CURRENT_PROJ="equirectangular", CELL_MAP={}, ALL_COUNTRIES=[], MAP_W=120, MAP_H=40;
let QUIZ_STATE=null;

async function loadMap(){
  const r=await fetch(`/api/map?projection=${CURRENT_PROJ}&width=${MAP_W}&height=${MAP_H}`);
  const d=await r.json(); CELL_MAP=d.cell_map;
  const pre=document.getElementById("map"); pre.innerHTML="";
  d.grid.forEach((row,ri)=>{
    for(let ci=0;ci<row.length;ci++){
      const ch=row[ci]; const slug=CELL_MAP[`${ri},${ci}`];
      const s=document.createElement("span");
      s.textContent=ch; s.dataset.row=ri; s.dataset.col=ci;
      if(slug){s.dataset.slug=slug;}
      pre.appendChild(s);
    }
    pre.appendChild(document.createTextNode("\n"));
  });
}

async function loadCountries(){
  const r=await fetch("/api/countries"); const d=await r.json(); ALL_COUNTRIES=d.countries;
  cycleFunFact();
}

function cycleFunFact(){
  const el=document.getElementById("funfact"); if(!el)return;
  const c=ALL_COUNTRIES[Math.floor(Math.random()*ALL_COUNTRIES.length)];
  if(c) el.textContent=`\u203b ${c.name}: ${c.fun_fact}`;
  setTimeout(cycleFunFact,8000);
}

const tt=document.getElementById("tt");
let hoverTimeout=null;
document.getElementById("map").addEventListener("mousemove",e=>{
  const s=e.target; if(s.tagName!=="SPAN"){tt.style.display="none";return;}
  const slug=s.dataset.slug;
  if(!slug){tt.style.display="none";return;}
  clearTimeout(hoverTimeout);
  hoverTimeout=setTimeout(async()=>{
    const c=ALL_COUNTRIES.find(x=>x.slug===slug);
    if(c){
      tt.innerHTML=`<b>${c.name}</b><br>\u2605 ${c.capital}<br><small>${c.fun_fact}</small>`;
      tt.style.left=(e.clientX+14)+"px"; tt.style.top=(e.clientY+14)+"px"; tt.style.display="block";
    }
  },30);
});
document.getElementById("map").addEventListener("mouseleave",()=>tt.style.display="none");

document.getElementById("map").addEventListener("click",async e=>{
  const s=e.target; if(s.tagName!=="SPAN")return;
  const slug=s.dataset.slug; if(!slug)return;
  showCountry(slug);
});

async function showCountry(slug){
  document.querySelectorAll("#map span.active-country").forEach(x=>x.classList.remove("active-country"));
  document.querySelectorAll(`#map span[data-slug="${slug}"]`).forEach(x=>x.classList.add("active-country"));
  const r=await fetch(`/api/countries/${slug}`); const c=await r.json();
  const sb=document.getElementById("sidebar");
  sb.innerHTML=`
    <div class="d-flex justify-content-between align-items-start">
      <h3>&gt; ${c.name.toUpperCase()}</h3>
      <button class="btn-term" onclick="resetSidebar()">[X]</button>
    </div>
    <div class="kv"><span class="k">Capital</span><span>\u2605 ${c.capital}</span></div>
    <div class="kv"><span class="k">Continent</span><span>${c.continent}</span></div>
    <div class="kv"><span class="k">Population</span><span>${c.population.toLocaleString()}</span></div>
    <div class="kv"><span class="k">Area</span><span>${c.area_km2.toLocaleString()} km\u00b2</span></div>
    <div class="kv"><span class="k">Currency</span><span>${c.currency}</span></div>
    <div class="kv"><span class="k">Languages</span><span>${c.languages.join(", ")}</span></div>
    <p class="mt-3" style="color:var(--accent2);">\u203b ${c.fun_fact}</p>
    <div><span class="k" style="color:var(--muted);">Neighbors:</span><br>
      ${c.neighbors.map(n=>`<span class="neighbor" onclick="showCountry('${n}')">${n}</span>`).join("") || '<span class="text-muted">\u2014 none \u2014</span>'}
    </div>`;
}

function resetSidebar(){
  document.querySelectorAll("#map span.active-country").forEach(x=>x.classList.remove("active-country"));
  document.getElementById("sidebar").innerHTML=`<h3>&gt; INFO_PANEL</h3>
    <p class="text-muted">Hover to explore. Click to inspect.</p>
    <div id="funfact" style="color:var(--accent2);font-style:italic;"></div>`;
  cycleFunFact();
}

// Projection buttons
document.querySelectorAll(".proj-btn").forEach(b=>b.onclick=()=>{
  document.querySelectorAll(".proj-btn").forEach(x=>x.classList.remove("active"));
  b.classList.add("active"); CURRENT_PROJ=b.dataset.proj; loadMap();
});

// Quiz mode
document.getElementById("quizBtn").onclick=()=>startQuiz();

async function startQuiz(){
  QUIZ_STATE={score:0,q:0,total:10,asked:[],wrong:[]};
  document.getElementById("scoreBadge").style.display="inline-block";
  document.getElementById("scoreVal").textContent=0;
  await nextQuestion();
}

async function nextQuestion(){
  if(QUIZ_STATE.q>=QUIZ_STATE.total){return endQuiz();}
  QUIZ_STATE.q++;
  const r=await fetch(`/api/quiz/question?exclude=${QUIZ_STATE.asked.join(",")}`);
  const q=await r.json(); QUIZ_STATE.current=q; QUIZ_STATE.asked.push(q.country_slug);
  QUIZ_STATE.startTime=Date.now();
  renderQuiz(q);
  QUIZ_STATE.timerId=setInterval(tickTimer,250);
}

function renderQuiz(q){
  const sb=document.getElementById("sidebar");
  sb.innerHTML=`<div class="quiz-box">
    <div class="d-flex justify-content-between"><h3>&gt; QUIZ Q ${QUIZ_STATE.q}/${QUIZ_STATE.total}</h3>
      <button class="btn-term" onclick="exitQuiz()">[X]</button></div>
    <div class="timer-bar"><div class="timer-fill" id="tfill"></div></div>
    <div class="quiz-q">What is the capital of <b>${q.country}</b>?</div>
    <div id="choices">
      ${q.choices.map((c,i)=>`<button class="quiz-choice" data-c="${c}">${String.fromCharCode(65+i)}. ${c}</button>`).join("")}
    </div>
  </div>`;
  document.querySelectorAll(".quiz-choice").forEach(b=>b.onclick=()=>submitAnswer(b.dataset.c));
}

function tickTimer(){
  const el=Date.now()-QUIZ_STATE.startTime;
  const pct=Math.max(0,100-(el/15000)*100);
  const f=document.getElementById("tfill"); if(f) f.style.width=pct+"%";
  if(el>=15000){clearInterval(QUIZ_STATE.timerId); submitAnswer("");}
}

async function submitAnswer(ans){
  clearInterval(QUIZ_STATE.timerId);
  const elapsed=(Date.now()-QUIZ_STATE.startTime)/1000;
  const q=QUIZ_STATE.current;
  const r=await fetch("/api/quiz/answer",{method:"POST",headers:{"Content-Type":"application/json"},
    body:JSON.stringify({question_id:q.question_id,country_slug:q.country_slug,answer:ans,elapsed_seconds:elapsed})});
  const d=await r.json();
  QUIZ_STATE.score+=d.points_earned;
  document.getElementById("scoreVal").textContent=QUIZ_STATE.score;
  document.querySelectorAll(".quiz-choice").forEach(b=>{
    if(b.dataset.c===d.correct_answer) b.classList.add("correct");
    else if(b.dataset.c===ans && !d.correct) b.classList.add("wrong");
    b.disabled=true;
  });
  if(!d.correct) QUIZ_STATE.wrong.push(q.country_slug);
  setTimeout(nextQuestion,1500);
}

function endQuiz(){
  const pct=Math.round((QUIZ_STATE.score/(QUIZ_STATE.total*100))*100);
  const grade=pct>=90?"A":pct>=75?"B":pct>=60?"C":pct>=45?"D":"F";
  const sb=document.getElementById("sidebar");
  sb.innerHTML=`<div class="d-flex justify-content-between"><h3>&gt; QUIZ COMPLETE</h3>
    <button class="btn-term" onclick="exitQuiz()">[X]</button></div>
    <div class="grade">${grade}</div>
    <p class="text-center">Score: <b>${QUIZ_STATE.score}</b> / ${QUIZ_STATE.total*100} (${pct}%)</p>
    <button class="btn-term w-100 mb-3" onclick="startQuiz()">\u25b6 REPLAY</button>
    ${QUIZ_STATE.wrong.length?`<div><span style="color:var(--muted);">Missed:</span><br>
      ${QUIZ_STATE.wrong.map(s=>`<span class="neighbor" onclick="showCountry('${s}')">${s}</span>`).join("")}</div>`:''}`;
}

function exitQuiz(){
  if(QUIZ_STATE&&QUIZ_STATE.timerId) clearInterval(QUIZ_STATE.timerId);
  QUIZ_STATE=null;
  document.getElementById("scoreBadge").style.display="none";
  resetSidebar();
}

// Keyboard shortcuts
document.addEventListener("keydown",e=>{
  if(e.key==="q"||e.key==="Q") document.getElementById("quizBtn").click();
  if(e.key==="1") document.querySelector('[data-proj="equirectangular"]').click();
  if(e.key==="2") document.querySelector('[data-proj="mercator"]').click();
  if(e.key==="3") document.querySelector('[data-proj="robinson"]').click();
  if(e.key==="Escape") exitQuiz();
});

loadCountries().then(loadMap);
</script>
</body></html>
"""

@app.route("/")
def index():
    return render_template_string(INDEX_HTML)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)