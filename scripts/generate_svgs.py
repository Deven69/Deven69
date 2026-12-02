from datetime import datetime, timezone
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"


def hero_svg(updated: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-labelledby="title desc">
  <title id="title">Deven Dhule — Deven69</title>
  <desc id="desc">Computer Science Engineering student interested in software development, cloud infrastructure, and hardware-software integrations.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#101827"/>
      <stop offset="1" stop-color="#172b42"/>
    </linearGradient>
    <linearGradient id="glow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#48d6bd"/>
      <stop offset="1" stop-color="#73a7ff"/>
    </linearGradient>
    <style>
      .pulse {{ animation: pulse 5s ease-in-out infinite alternate; }}
      @keyframes pulse {{ from {{ opacity: .35; }} to {{ opacity: .8; }} }}
      @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none; }} }}
    </style>
  </defs>
  <rect width="1200" height="320" rx="26" fill="url(#bg)"/>
  <circle class="pulse" cx="1050" cy="68" r="130" fill="#266785" opacity=".45"/>
  <circle class="pulse" cx="1120" cy="270" r="175" fill="#3a527e" opacity=".25"/>
  <path d="M0 270 C240 220 380 345 630 275 S990 210 1200 265" fill="none" stroke="url(#glow)" stroke-width="2" opacity=".45"/>
  <rect x="72" y="66" width="5" height="184" rx="3" fill="url(#glow)"/>
  <text x="104" y="112" fill="#9fb4ca" font-family="Segoe UI,Arial,sans-serif" font-size="18" letter-spacing="3">GITHUB PROFILE</text>
  <text x="100" y="176" fill="#f3f7fc" font-family="Segoe UI,Arial,sans-serif" font-size="48" font-weight="700">Deven Dhule</text>
  <text x="102" y="216" fill="#7fe0d0" font-family="Segoe UI,Arial,sans-serif" font-size="21">@Deven69</text>
  <text x="102" y="258" fill="#c6d3e2" font-family="Segoe UI,Arial,sans-serif" font-size="19">Computer Science Engineering · Software · Cloud &amp; DevOps</text>
  <text x="1120" y="292" text-anchor="end" fill="#8fa3b8" font-family="Segoe UI,Arial,sans-serif" font-size="12">SVG refreshed {escape(updated)}</text>
</svg>
"""


def card_svg(title: str, subtitle: str, lines: list[str], accent: str, updated: str) -> str:
    safe_title = escape(title)
    safe_subtitle = escape(subtitle)
    rows = "\n".join(
        f'  <text x="32" y="{128 + index * 36}" fill="#d3deea" font-family="Segoe UI,Arial,sans-serif" font-size="15">{escape(line)}</text>'
        for index, line in enumerate(lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="380" height="270" viewBox="0 0 380 270" role="img" aria-labelledby="title desc">
  <title id="title">{safe_title}</title>
  <desc id="desc">{safe_subtitle}. {escape(", ".join(lines))}</desc>
  <defs>
    <linearGradient id="card" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#151f2e"/>
      <stop offset="1" stop-color="#1b2b3d"/>
    </linearGradient>
    <style>
      .bar {{ animation: breathe 4s ease-in-out infinite alternate; }}
      @keyframes breathe {{ from {{ opacity: .55; }} to {{ opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{ .bar {{ animation: none; }} }}
    </style>
  </defs>
  <rect x="1" y="1" width="378" height="268" rx="20" fill="url(#card)" stroke="#2b3a4b" stroke-width="2"/>
  <rect class="bar" x="30" y="29" width="42" height="4" rx="2" fill="{accent}"/>
  <text x="30" y="69" fill="#f1f5fa" font-family="Segoe UI,Arial,sans-serif" font-size="22" font-weight="700">{safe_title}</text>
  <text x="30" y="96" fill="{accent}" font-family="Segoe UI,Arial,sans-serif" font-size="13" letter-spacing=".5">{safe_subtitle}</text>
{rows}
  <text x="350" y="250" text-anchor="end" fill="#8193a6" font-family="Segoe UI,Arial,sans-serif" font-size="10">Updated {escape(updated)}</text>
</svg>
"""


def main() -> None:
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    ASSETS.mkdir(parents=True, exist_ok=True)
    files = {
        "hero.svg": hero_svg(updated),
        "card-cloud-devops.svg": card_svg(
            "Cloud & DevOps",
            "CLOUD · CONTAINERS",
            ["AWS", "Google Cloud Platform (GCP)", "Docker · Kubernetes"],
            "#65dec9",
            updated,
        ),
        "card-backend-systems.svg": card_svg(
            "Backend & Systems",
            "LANGUAGES · FRAMEWORKS · DATA",
            ["Python · Java · JavaScript · HTML/CSS", "FastAPI · Flask · Node.js", "MySQL · MongoDB"],
            "#8db8ff",
            updated,
        ),
        "card-ai-projects.svg": card_svg(
            "Projects",
            "AI · ACCESSIBILITY",
            ["ArenaFlow · Gemini Vision · WhatsApp nudges", "Docker · GCP deployment", "HandVora · sign language · TTS / STT"],
            "#f3bd72",
            updated,
        ),
    }
    for filename, content in files.items():
        (ASSETS / filename).write_text(content, encoding="utf-8")
        print(f"Generated assets/{filename}")


if __name__ == "__main__":
    main()
