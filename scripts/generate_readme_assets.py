"""
FastAPI Tutorials Documentation SVG Asset Generator (Python Standard Library Only).

Generates deterministic, theme-aware (dark & light) SVG assets under assets/readme/:
- banners/title-dark.svg & title-light.svg (1200x180)
- cards/track-01..04-dark.svg & light.svg (560x108)
"""

from __future__ import annotations

import html
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent / "assets" / "readme"

THEMES = {
    "dark": {
        "bg": "#0F172A",
        "surface": "#1E293B",
        "text": "#F8FAFC",
        "muted": "#94A3B8",
        "accent": "#14B8A6",
        "accent2": "#10B981",
        "border": "rgba(248,250,252,0.12)",
    },
    "light": {
        "bg": "#FFFFFF",
        "surface": "#F8FAFC",
        "text": "#0F172A",
        "muted": "#475569",
        "accent": "#0D9488",
        "accent2": "#059669",
        "border": "rgba(15,23,42,0.12)",
    },
}

TRACKS = [
    ("01", "Core Routing & Validation", "Modules 01–06 · Path, Query, Body, Pydantic & CRUD", "accent"),
    ("02", "Responses, Errors & Architecture", "Modules 07–11 · Status Codes, DI & Middleware", "accent2"),
    ("03", "Databases, Async & Security", "Modules 12–17 · SQLAlchemy, SQLite, Async, OAuth2 & JWT", "accent"),
    ("04", "Files, Config, Testing & APIs", "Modules 18–22 · Uploads, CORS, Env, Pytest & External APIs", "accent2"),
]


def render_banner(theme_name: str, t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 180" width="1200" height="180" role="img" aria-labelledby="ft-title ft-desc">
  <title id="ft-title">FastAPI Tutorials — Modern Python Backend Engineering</title>
  <desc id="ft-desc">Modular developer documentation banner for FastAPI Tutorials.</desc>
  <defs>
    <style>
      .tag {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 2px; }}
      .h1 {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 38px; font-weight: 700; letter-spacing: -0.6px; }}
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 16px; font-weight: 400; }}
    </style>
  </defs>
  <rect width="1200" height="180" rx="12" fill="{t['bg']}" />
  <rect x="0.5" y="0.5" width="1199" height="179" rx="11.5" fill="none" stroke="{t['border']}" />
  <rect x="0" y="24" width="4" height="132" rx="2" fill="{t['accent']}" />

  <g transform="translate(56, 0)">
    <text x="0" y="54" class="tag" fill="{t['accent']}">PYTHON · FASTAPI · BACKEND ENGINEERING</text>
    <text x="0" y="102" class="h1" fill="{t['text']}">FastAPI Tutorials</text>
    <text x="0" y="136" class="sub" fill="{t['muted']}">22 hands-on modules from path parameters and Pydantic to SQLAlchemy, JWT, and Pytest.</text>
  </g>

  <!-- Minimal Geometric API Route Motif -->
  <g transform="translate(960, 42)" fill="none" stroke="{t['accent']}" stroke-width="2">
    <rect x="0" y="0" width="184" height="96" rx="10" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
    <path d="M 32 32 L 56 48 L 32 64" stroke="{t['accent']}" stroke-linecap="round" stroke-linejoin="round" />
    <line x1="68" y1="48" x2="112" y2="48" stroke="{t['accent2']}" stroke-linecap="round" />
    <circle cx="132" cy="48" r="10" stroke="{t['accent']}" />
    <circle cx="132" cy="48" r="3.5" fill="{t['accent2']}" stroke="none" />
  </g>
</svg>
"""


def render_track_card(num: str, title: str, desc: str, accent_key: str, t: dict[str, str]) -> str:
    accent = t[accent_key]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 104" width="560" height="104" role="img" aria-labelledby="tc-title tc-desc">
  <title id="tc-title">Track {num}: {html.escape(title)}</title>
  <desc id="tc-desc">{html.escape(desc)}</desc>
  <defs>
    <style>
      .t-num {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 1.5px; }}
      .t-h {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 17px; font-weight: 600; }}
      .t-p {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 12.5px; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="559" height="103" rx="10" fill="{t['surface']}" stroke="{t['border']}" />
  <rect x="0" y="16" width="3.5" height="72" rx="1.75" fill="{accent}" />
  <text x="22" y="30" class="t-num" fill="{accent}">TRACK {num}</text>
  <text x="22" y="56" class="t-h" fill="{t['text']}">{html.escape(title)}</text>
  <text x="22" y="80" class="t-p" fill="{t['muted']}">{html.escape(desc)}</text>
</svg>
"""


def main() -> None:
    banners_dir = BASE_DIR / "banners"
    cards_dir = BASE_DIR / "cards"
    banners_dir.mkdir(parents=True, exist_ok=True)
    cards_dir.mkdir(parents=True, exist_ok=True)

    count = 0
    for theme_name, t in THEMES.items():
        (banners_dir / f"title-{theme_name}.svg").write_text(render_banner(theme_name, t), encoding="utf-8")
        count += 1
        for num, title, desc, accent_key in TRACKS:
            (cards_dir / f"track-{num}-{theme_name}.svg").write_text(
                render_track_card(num, title, desc, accent_key, t), encoding="utf-8"
            )
            count += 1
    print(f"Generated {count} FastAPI documentation SVG assets.")


if __name__ == "__main__":
    main()
