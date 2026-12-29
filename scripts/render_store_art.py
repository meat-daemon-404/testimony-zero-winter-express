#!/usr/bin/env python3
"""
Bespoke itch.io Storefront Art Renderer for 《零号证词：冬夜列车》.
Renders publication-grade 100% offline SVG/HTML templates via Playwright Chromium:
  - store_art/cover_630x500.png   (630x500 itch.io cover)
  - store_art/banner_1200x400.png (1200x400 itch.io page header banner)
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "store_art"

COVER_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 630px; height: 500px; overflow: hidden;
    background: #080c14;
    font-family: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "STSong", "SimSun", Georgia, serif;
    color: #efe6d5;
    -webkit-font-smoothing: antialiased;
  }
  .canvas {
    position: relative; width: 630px; height: 500px; overflow: hidden;
  }
  .bg-svg { position: absolute; inset: 0; width: 100%; height: 100%; }
  .frame {
    position: absolute; inset: 14px;
    border: 1.5px solid rgba(217, 155, 67, 0.55);
    pointer-events: none;
  }
  .frame::before {
    content: ""; position: absolute; inset: 5px;
    border: 1px solid rgba(217, 155, 67, 0.22);
  }
  .corner {
    position: absolute; width: 16px; height: 16px;
    border-color: #f0c57d; border-style: solid;
  }
  .c-tl { top: 10px; left: 10px; border-width: 2.5px 0 0 2.5px; }
  .c-tr { top: 10px; right: 10px; border-width: 2.5px 2.5px 0 0; }
  .c-bl { bottom: 10px; left: 10px; border-width: 0 0 2.5px 2.5px; }
  .c-br { bottom: 10px; right: 10px; border-width: 0 2.5px 2.5px 0; }
  .content {
    position: relative; z-index: 4; height: 100%;
    display: flex; flex-direction: column; align-items: center;
    justify-content: space-between;
    padding: 32px 34px 28px;
    text-align: center;
  }
  .kicker {
    font-family: ui-monospace, Consolas, monospace;
    font-size: 11px; letter-spacing: 3.2px; color: #e6b364;
    padding: 4px 12px;
    background: rgba(10, 14, 22, 0.72);
    border: 1px solid rgba(217, 155, 67, 0.42);
    border-radius: 999px;
  }
  .emblem-wrap {
    margin-top: 4px;
    filter: drop-shadow(0 12px 26px rgba(135, 22, 34, 0.65));
  }
  .title-block {
    background: linear-gradient(180deg, rgba(10, 14, 22, 0.25), rgba(10, 14, 22, 0.86) 45%, rgba(10, 14, 22, 0.92));
    padding: 12px 22px 14px;
    border-radius: 8px;
    border: 1px solid rgba(217, 155, 67, 0.25);
    width: 100%;
  }
  h1 {
    font-size: 38px; font-weight: 700; letter-spacing: 4px;
    color: #f6eedf;
    text-shadow: 0 4px 18px rgba(0, 0, 0, 0.85);
    line-height: 1.22;
  }
  .sub {
    margin-top: 6px;
    font-family: Georgia, serif; font-style: italic;
    font-size: 14.5px; letter-spacing: 1.8px; color: #efc482;
  }
  .tag-row {
    margin-top: 10px;
    font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
    font-size: 12px; letter-spacing: 1.2px; color: #c7bfb0;
    display: flex; justify-content: center; gap: 10px;
  }
  .dot { color: #d99b43; }
</style>
</head>
<body>
  <div class="canvas">
    <svg class="bg-svg" viewBox="0 0 630 500" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#060a12"/>
          <stop offset="52%" stop-color="#142338"/>
          <stop offset="100%" stop-color="#0e1623"/>
        </linearGradient>
        <radialGradient id="moon" cx="78%" cy="22%" r="38%">
          <stop offset="0%" stop-color="#d8e6f5" stop-opacity="0.34"/>
          <stop offset="100%" stop-color="#142338" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="crimsonHalo" cx="50%" cy="38%" r="34%">
          <stop offset="0%" stop-color="#a62c38" stop-opacity="0.34"/>
          <stop offset="100%" stop-color="#080c14" stop-opacity="0"/>
        </radialGradient>
        <linearGradient id="winGlow" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#ffe09c"/>
          <stop offset="100%" stop-color="#c97d28"/>
        </linearGradient>
      </defs>
      <rect width="630" height="500" fill="url(#sky)"/>
      <rect width="630" height="500" fill="url(#moon)"/>
      <rect width="630" height="500" fill="url(#crimsonHalo)"/>
      <circle cx="495" cy="96" r="24" fill="#dfe8f2" opacity="0.65"/>
      <!-- Snowy ridges -->
      <polygon points="0,335 120,215 245,285 375,195 510,275 630,220 630,500 0,500" fill="#0c1522"/>
      <polygon points="0,365 180,275 340,335 495,265 630,315 630,500 0,500" fill="#080f19"/>
      <!-- Iron bridge -->
      <rect x="0" y="330" width="630" height="10" fill="#05080d"/>
      <g stroke="#203044" stroke-width="3.5" fill="none">
        <path d="M0 332 L52 276 L104 332 L156 276 L208 332 L260 276 L312 332 L364 276 L416 332 L468 276 L520 332 L572 276 L630 332"/>
        <line x1="0" y1="276" x2="630" y2="276" stroke-width="3"/>
      </g>
      <rect x="92" y="340" width="22" height="160" fill="#06090f"/>
      <rect x="516" y="340" width="22" height="160" fill="#06090f"/>
      <!-- Express train -->
      <g transform="translate(52, 286)">
        <ellipse cx="95" cy="-24" rx="70" ry="18" fill="#8ca3ba" opacity="0.22"/>
        <rect x="28" y="10" width="128" height="34" rx="3" fill="#0b0f17" stroke="#42546b" stroke-width="1.4"/>
        <rect x="46" y="-2" width="14" height="14" fill="#0b0f17"/>
        <polygon points="28,22 -90,-14 -90,62" fill="#f7ca7b" opacity="0.2"/>
        <circle cx="28" cy="22" r="4.5" fill="#ffe7ad"/>
        <rect x="166" y="8" width="180" height="36" rx="3" fill="#10151f" stroke="#614a2e" stroke-width="1.4"/>
        <rect x="356" y="8" width="180" height="36" rx="3" fill="#10151f" stroke="#614a2e" stroke-width="1.4"/>
        <g fill="url(#winGlow)">
          <rect x="182" y="18" width="22" height="12" rx="1.5"/>
          <rect x="214" y="18" width="22" height="12" rx="1.5"/>
          <rect x="246" y="18" width="22" height="12" rx="1.5"/>
          <rect x="278" y="18" width="22" height="12" rx="1.5"/>
          <rect x="310" y="18" width="22" height="12" rx="1.5"/>
          <rect x="372" y="18" width="28" height="12" rx="1.5" fill="#ffdf91"/>
          <rect x="410" y="18" width="22" height="12" rx="1.5" opacity="0.3"/>
          <rect x="442" y="18" width="22" height="12" rx="1.5"/>
          <rect x="474" y="18" width="22" height="12" rx="1.5"/>
          <rect x="506" y="18" width="22" height="12" rx="1.5"/>
        </g>
      </g>
      <!-- Snow specks -->
      <g fill="#f0f6ff" opacity="0.58">
        <circle cx="66" cy="72" r="1.8"/><circle cx="142" cy="128" r="1.4"/><circle cx="218" cy="64" r="2"/>
        <circle cx="394" cy="82" r="1.6"/><circle cx="556" cy="148" r="2.2"/><circle cx="114" cy="212" r="1.5"/>
        <circle cx="468" cy="204" r="1.7"/><circle cx="584" cy="252" r="1.4"/><circle cx="42" cy="244" r="1.9"/>
      </g>
    </svg>
    <div class="frame"></div>
    <div class="corner c-tl"></div><div class="corner c-tr"></div>
    <div class="corner c-bl"></div><div class="corner c-br"></div>

    <div class="content">
      <div class="kicker">1936 · TRANS-BIRCH EXPRESS · 00:12</div>

      <div class="emblem-wrap">
        <svg width="146" height="146" viewBox="0 0 146 146" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <radialGradient id="sealG" cx="36%" cy="32%" r="70%">
              <stop offset="0%" stop-color="#d6414f"/>
              <stop offset="62%" stop-color="#8f1e29"/>
              <stop offset="100%" stop-color="#4e0c13"/>
            </radialGradient>
          </defs>
          <!-- Outer brass pocket-watch dial halo -->
          <circle cx="73" cy="73" r="68" fill="none" stroke="#d99b43" stroke-opacity="0.48" stroke-width="1.5" stroke-dasharray="2 5"/>
          <circle cx="73" cy="73" r="60" fill="none" stroke="#e9be78" stroke-opacity="0.28" stroke-width="1"/>
          <!-- Organic wax seal body -->
          <path d="M73 16 C92 14 109 24 120 38 C132 54 134 78 124 98 C114 118 94 132 71 132 C49 132 29 119 20 98 C11 77 15 52 28 36 C41 21 56 17 73 16 Z" fill="url(#sealG)" stroke="#3b070c" stroke-width="2.5"/>
          <circle cx="73" cy="73" r="44" fill="none" stroke="#f2ca8c" stroke-opacity="0.52" stroke-width="1.6" stroke-dasharray="4 3"/>
          <!-- Lipstick kiss imprint motif -->
          <path d="M46 69 C54 60 64 61 73 66 C82 61 92 60 100 69 C91 79 82 84 73 84 C64 84 55 79 46 69 Z" fill="#f7cfd3" fill-opacity="0.26" stroke="#f5cf93" stroke-width="1.8"/>
          <path d="M49 69 C60 72 86 72 97 69" fill="none" stroke="#f5cf93" stroke-width="1.2" stroke-opacity="0.8"/>
          <text x="73" y="106" text-anchor="middle" fill="#f5cf93" font-size="14" letter-spacing="3.5" font-family="Georgia, serif" font-weight="700">NO.0</text>
        </svg>
      </div>

      <div class="title-block">
        <h1>零号证词：冬夜列车</h1>
        <div class="sub">Testimony Zero · Sealed With A Kiss</div>
        <div class="tag-row">
          <span>100% 离线推理视觉小说</span>
          <span class="dot">·</span>
          <span>12 件物证</span>
          <span class="dot">·</span>
          <span>4 轮质询</span>
          <span class="dot">·</span>
          <span>4 重结局</span>
        </div>
      </div>
    </div>
  </div>
</body>
</html>
"""

BANNER_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1200px; height: 400px; overflow: hidden;
    background: #070b12;
    font-family: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "STSong", "SimSun", Georgia, serif;
    color: #efe6d5;
    -webkit-font-smoothing: antialiased;
  }
  .banner {
    position: relative; width: 1200px; height: 400px; overflow: hidden;
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 72px;
  }
  .bg-svg { position: absolute; inset: 0; width: 100%; height: 100%; }
  .frame {
    position: absolute; inset: 14px;
    border: 1.5px solid rgba(217, 155, 67, 0.45);
    pointer-events: none;
  }
  .left-emblem {
    position: relative; z-index: 4;
    display: flex; align-items: center; justify-content: center;
    width: 240px; height: 240px;
    filter: drop-shadow(0 16px 32px rgba(135, 22, 34, 0.6));
  }
  .right-copy {
    position: relative; z-index: 4;
    max-width: 790px;
    background: linear-gradient(90deg, rgba(10, 14, 22, 0.68), rgba(10, 14, 22, 0.88));
    border: 1px solid rgba(217, 155, 67, 0.32);
    border-left: 4px solid #d99b43;
    border-radius: 8px;
    padding: 28px 36px;
  }
  .kicker {
    font-family: ui-monospace, Consolas, monospace;
    font-size: 12px; letter-spacing: 3.4px; color: #e5b262;
    margin-bottom: 10px;
  }
  h1 {
    font-size: 48px; font-weight: 700; letter-spacing: 5px;
    color: #f7efe1; line-height: 1.15;
    text-shadow: 0 4px 20px rgba(0, 0, 0, 0.8);
  }
  .sub {
    margin-top: 6px;
    font-family: Georgia, serif; font-style: italic;
    font-size: 18px; letter-spacing: 2px; color: #efc482;
  }
  .tagline {
    margin-top: 14px;
    font-size: 15.5px; line-height: 1.65; color: #d6cebe;
  }
  .pills {
    margin-top: 18px;
    display: flex; flex-wrap: wrap; gap: 10px;
    font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
  }
  .pill {
    font-size: 12px; padding: 5px 12px; border-radius: 999px;
    background: rgba(217, 155, 67, 0.14);
    border: 1px solid rgba(217, 155, 67, 0.42);
    color: #f2cf94;
  }
  .pill-crimson {
    background: rgba(166, 44, 56, 0.24);
    border-color: rgba(212, 71, 85, 0.55);
    color: #f8c0c6;
  }
</style>
</head>
<body>
  <div class="banner">
    <svg class="bg-svg" viewBox="0 0 1200 400" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="bSky" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#060a12"/>
          <stop offset="50%" stop-color="#142337"/>
          <stop offset="100%" stop-color="#0c131f"/>
        </linearGradient>
        <radialGradient id="bGlow" cx="18%" cy="48%" r="36%">
          <stop offset="0%" stop-color="#a62c38" stop-opacity="0.34"/>
          <stop offset="100%" stop-color="#070b12" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="bMoon" cx="88%" cy="22%" r="28%">
          <stop offset="0%" stop-color="#dce8f5" stop-opacity="0.28"/>
          <stop offset="100%" stop-color="#0c131f" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <rect width="1200" height="400" fill="url(#bSky)"/>
      <rect width="1200" height="400" fill="url(#bGlow)"/>
      <rect width="1200" height="400" fill="url(#bMoon)"/>
      <circle cx="1062" cy="86" r="24" fill="#dfe8f2" opacity="0.6"/>
      <polygon points="0,305 180,175 380,260 610,150 860,245 1060,175 1200,235 1200,400 0,400" fill="#0b1320"/>
      <!-- Iron bridge & express silhouette spanning full width -->
      <rect x="0" y="328" width="1200" height="10" fill="#05080e"/>
      <g stroke="#203146" stroke-width="3.5" fill="none">
        <path d="M0 330 L60 278 L120 330 L180 278 L240 330 L300 278 L360 330 L420 278 L480 330 L540 278 L600 330 L660 278 L720 330 L780 278 L840 330 L900 278 L960 330 L1020 278 L1080 330 L1140 278 L1200 330"/>
        <line x1="0" y1="278" x2="1200" y2="278" stroke-width="2.5"/>
      </g>
      <g transform="translate(80, 286)">
        <rect x="20" y="10" width="140" height="32" rx="3" fill="#0b1018" stroke="#3c4f66" stroke-width="1.2"/>
        <polygon points="20,22 -90,-10 -90,56" fill="#f7ca7b" opacity="0.18"/>
        <circle cx="20" cy="22" r="4.5" fill="#ffe5a6"/>
        <rect x="172" y="8" width="230" height="34" rx="2" fill="#10151f" stroke="#614a2e" stroke-width="1.2"/>
        <rect x="414" y="8" width="230" height="34" rx="2" fill="#10151f" stroke="#614a2e" stroke-width="1.2"/>
        <rect x="656" y="8" width="230" height="34" rx="2" fill="#10151f" stroke="#614a2e" stroke-width="1.2"/>
        <g fill="#f2ba63" opacity="0.88">
          <rect x="190" y="18" width="24" height="12" rx="1.5"/>
          <rect x="228" y="18" width="24" height="12" rx="1.5"/>
          <rect x="266" y="18" width="24" height="12" rx="1.5"/>
          <rect x="304" y="18" width="24" height="12" rx="1.5"/>
          <rect x="342" y="18" width="24" height="12" rx="1.5"/>
          <rect x="434" y="18" width="30" height="12" rx="1.5" fill="#ffe39c"/>
          <rect x="478" y="18" width="24" height="12" rx="1.5"/>
          <rect x="516" y="18" width="24" height="12" rx="1.5"/>
          <rect x="554" y="18" width="24" height="12" rx="1.5"/>
          <rect x="676" y="18" width="24" height="12" rx="1.5"/>
          <rect x="714" y="18" width="24" height="12" rx="1.5"/>
          <rect x="752" y="18" width="24" height="12" rx="1.5"/>
          <rect x="790" y="18" width="24" height="12" rx="1.5"/>
        </g>
      </g>
      <!-- Drifting snow -->
      <g fill="#eef5ff" opacity="0.55">
        <circle cx="92" cy="54" r="2"/><circle cx="235" cy="96" r="1.5"/><circle cx="384" cy="48" r="2.2"/>
        <circle cx="612" cy="72" r="1.6"/><circle cx="888" cy="58" r="1.8"/><circle cx="1115" cy="148" r="2"/>
        <circle cx="322" cy="242" r="1.4"/><circle cx="988" cy="236" r="1.8"/><circle cx="52" cy="212" r="1.6"/>
      </g>
    </svg>
    <div class="frame"></div>

    <div class="left-emblem">
      <svg width="212" height="212" viewBox="0 0 180 180" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <radialGradient id="bSeal" cx="35%" cy="30%" r="72%">
            <stop offset="0%" stop-color="#da4452"/>
            <stop offset="60%" stop-color="#911e2a"/>
            <stop offset="100%" stop-color="#4c0b12"/>
          </radialGradient>
        </defs>
        <circle cx="90" cy="90" r="84" fill="none" stroke="#d99b43" stroke-opacity="0.5" stroke-width="1.6" stroke-dasharray="3 6"/>
        <circle cx="90" cy="90" r="74" fill="none" stroke="#efc482" stroke-opacity="0.26" stroke-width="1"/>
        <path d="M90 18 C114 16 135 28 148 46 C163 67 166 96 154 121 C141 146 116 163 88 163 C60 163 35 147 24 121 C13 95 18 64 34 44 C50 25 69 20 90 18 Z" fill="url(#bSeal)" stroke="#38060b" stroke-width="3"/>
        <circle cx="90" cy="90" r="55" fill="none" stroke="#f5cf93" stroke-opacity="0.54" stroke-width="1.8" stroke-dasharray="5 3"/>
        <path d="M56 85 C66 74 79 75 90 81 C101 75 114 74 124 85 C113 98 101 104 90 104 C79 104 67 98 56 85 Z" fill="#f7cfd3" fill-opacity="0.26" stroke="#f5cf93" stroke-width="2"/>
        <path d="M60 85 C74 89 106 89 120 85" fill="none" stroke="#f5cf93" stroke-width="1.4" stroke-opacity="0.82"/>
        <text x="90" y="131" text-anchor="middle" fill="#f5cf93" font-size="17" letter-spacing="4" font-family="Georgia, serif" font-weight="700">NO.0</text>
      </svg>
    </div>

    <div class="right-copy">
      <div class="kicker">1936 · TRANS-BIRCH EXPRESS · ITCH.IO AI GAME JAM 2027</div>
      <h1>零号证词：冬夜列车</h1>
      <div class="sub">Testimony Zero · Sealed With A Kiss</div>
      <p class="tagline">暴风雪封锁霜河铁桥，六小时内拆穿四轮谎言，读懂唇印火漆下的最后约定。</p>
      <div class="pills">
        <span class="pill">78 节点分支推理</span>
        <span class="pill">12 件可查物证</span>
        <span class="pill">4 轮法庭质询</span>
        <span class="pill pill-crimson">隐藏结局 · 吻缄之约</span>
        <span class="pill">100% 离线零 API</span>
      </div>
    </div>
  </div>
</body>
</html>
"""


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cover_path = OUT_DIR / "cover_630x500.png"
    banner_path = OUT_DIR / "banner_1200x400.png"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        # Render 630x500 Cover
        page_cover = browser.new_page(viewport={"width": 630, "height": 500}, device_scale_factor=1)
        page_cover.set_content(COVER_HTML, wait_until="load")
        page_cover.screenshot(path=str(cover_path))
        page_cover.close()

        # Render 1200x400 Banner
        page_banner = browser.new_page(viewport={"width": 1200, "height": 400}, device_scale_factor=1)
        page_banner.set_content(BANNER_HTML, wait_until="load")
        page_banner.screenshot(path=str(banner_path))
        page_banner.close()

        browser.close()

    print(f"[OK] Rendered {cover_path} ({cover_path.stat().st_size} B)")
    print(f"[OK] Rendered {banner_path} ({banner_path.stat().st_size} B)")


if __name__ == "__main__":
    main()
