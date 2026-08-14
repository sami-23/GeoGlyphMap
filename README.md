# 🗺️ GeoGlyphMap

> *Explore the world, one ASCII character at a time.*

---

## About

GeoGlyphMap is an interactive ASCII world map explorer that renders countries, capitals, and borders in a charming retro terminal-style web UI. Powered by a lightweight GeoJSON parser and a custom ASCII rasterizer, it brings geography to life without a single pixel of traditional mapping software.

Whether you're a geography enthusiast or just looking for a unique way to explore the world, GeoGlyphMap lets you hover over regions for fun country facts, switch between map projections, and test your knowledge in a timed country-capital quiz — all from your browser.

---

## ✨ Features

- 🌍 **ASCII World Map** — Countries and borders rendered in a lovingly crafted retro terminal style
- 🖱️ **Hover Interactions** — Mouse over any region to reveal country facts, capitals, population, currency, and more
- 🔄 **Map Projections** — Toggle between multiple geographic projections on the fly
- 🧠 **Quiz Mode** — Race against the clock in a timed country-capital quiz to sharpen your geography skills
- ⚡ **Lightweight Backend** — Minimal dependencies; no heavy mapping libraries required
- 🗂️ **Slug-based Routing** — Clean, human-readable URLs powered by `python-slugify`
- 📦 **Self-contained** — Everything runs locally with a single Flask server

---

## 🚀 Installation & Running

Make sure you have **Python 3.10+** installed, then follow these steps:

```bash
# 1. Clone the repository
git clone https://github.com/sami-23/GeoGlyphMap.git
cd GeoGlyphMap

# 2. (Recommended) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the development server
python server.py
```

Then open your browser and navigate to:

```
http://localhost:5000
```

You should see `Server started OK on :5000` in your terminal — you're good to go! 🎉

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Backend** | [Flask](https://flask.palletsprojects.com/) `>= 3.0.0` | Web server & API routing |
| **Slugging** | [python-slugify](https://github.com/un33k/python-slugify) `>= 8.0.0` | Clean URL generation for country names |
| **Rendering** | Custom ASCII Rasterizer | Converts GeoJSON geometry into terminal-style characters |
| **Data** | Lightweight GeoJSON Parser | Parses country boundaries and metadata |
| **Language** | Python 3.10+ | Core application logic |
| **Frontend** | HTML / CSS / Vanilla JS | Retro terminal UI, hover events, quiz mode |

---

## 📸 Screenshot

![Screenshot](screenshot.png)

---

## 🙌 Credits

Built by **Sami Malik** using **Claude** (Anthropic) + **GPT-4o** (OpenAI) via [Project Factory](https://github.com/sami-23)