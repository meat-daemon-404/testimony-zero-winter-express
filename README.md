# 零号证词：冬夜列车 · Testimony Zero: The Winter Express

[![Play Live on GitHub Pages](https://img.shields.io/badge/Play%20Live-GitHub%20Pages-d99b43?style=for-the-badge)](https://meat-daemon-404.github.io/testimony-zero-winter-express/)
[![Interactive BFS Graph](https://img.shields.io/badge/Explore-78--Node%20BFS%20Graph-6aa38d?style=for-the-badge)](https://meat-daemon-404.github.io/testimony-zero-winter-express/graph.html)
[![Play on itch.io](https://img.shields.io/badge/Play%20Now-itch.io-fa5c5c?style=for-the-badge)](https://meat-daemon-404.itch.io/testimony-zero-winter-express)
[![CI](https://img.shields.io/github/actions/workflow/status/meat-daemon-404/testimony-zero-winter-express/ci.yml?branch=main&style=for-the-badge&label=CI)](https://github.com/meat-daemon-404/testimony-zero-winter-express/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-7393b0?style=for-the-badge)](LICENSE)

![Testimony Zero Banner](store_art/banner_1200x400.png)

> **Play Instant Online (GitHub Pages)**: **https://meat-daemon-404.github.io/testimony-zero-winter-express/**  
> **Interactive 78-Node Story & BFS Proof Graph**: **https://meat-daemon-404.github.io/testimony-zero-winter-express/graph.html**  
> **itch.io Jam Release**: **https://meat-daemon-404.itch.io/testimony-zero-winter-express**  
> Built for **itch.io AI Game Jam 2027 (Jan 1–8)** & **Sealed With A Kiss Jam** — featuring an instant in-game **`中 / EN`** toggle so both Chinese and international players can experience the complete mystery start-to-finish.

---

## Synopsis / 故事简介

**English**:  
On the twenty-third night of the twelfth lunar month, 1936, a howling blizzard halts the obsidian-black international sleeper *Trans-Birch Express* above Frost River Iron Bridge. At 00:20, rare-book master **Shen Yanbai** is found dead inside locked Cabin 0—no wounds, a bitter-almond teacup, an amber pocket watch shattered at **00:12**, and an unbroken crimson camellia wax seal bearing a lipstick imprint: ***Testimony Zero***. Playing as insurance investigator and former forensics archivist **Zhou Minglan**, you have until 6:00 AM to search four carriages, gather 12 forensic clues, shatter four rounds of courtroom-style cross-examination, and uncover the promise hidden beneath the wax seal.

**中文**：  
一九三六年腊月廿三，暴风雪截断霜河铁桥，国际卧铺快车「白桦号」停驶于冰封河谷之上。午夜零点二十分，古籍大家**沈砚白**倒毙在从内部反锁的 0 号特等包厢内，桌上留着停摆在 **00:12** 的碎裂琥珀怀表、残留苦杏仁味的骨瓷红茶杯，以及一封封口压有唇印与山茶花暗纹的火漆密信——**《零号证词》**。你饰演古籍保险调查员、前法医档案员**周明澜**，在清晨六点铁道宪兵登车之前，搜集 12 件可查物证，于四轮公开质询中拆穿谎言，揭开四重命运分支。

---

## Key Features / 核心特色

- **Instant `中 / EN` Bilingual Switch**: Switch seamlessly between literary Chinese (`ZH`, default) and full noir English (`EN`) from the title screen or top HUD at any moment without losing progress (or launch directly with `?lang=en`).
- **78 Pre-Baked Branching Nodes & 4 Endings**: Prologue + 3 Acts + 4-round Cross-Examination climax leading to *Daybreak Over Frost River* (`END I`), *Sealed With A Kiss* (`END S` Hidden Ending), *The Silent Witness* (`END II`), and *Train of Eternal Frost* (`END III`).
- **Formally Verified Story Graph (`scripts/verify_story.py`)**: Exhaustive state-space BFS across **9,893 exact `(node, evidence, flags)` states** proves **0 broken links**, **78/78 reachable nodes**, **12/12 obtainable clues**, **4/4 solvable contradictions**, **4/4 reachable endings**, **100% EN/ZH UI key & placeholder parity**, **0 stray CJK/mojibake**, and **exact JSON/bundle sync**.
- **Bespoke 100% Offline Art & Procedural WebAudio v1.2**: Zero external CDNs, zero external fonts, zero audio asset URLs, zero runtime LLM/API calls. Includes 8 handcrafted inline SVG carriage scenes, 4 characters × 4 expressions (16 SVG portraits with kerosene rim-lighting), 12 custom SVG evidence icons, and a real-time WebAudio synthesizer (winter rail double-clack, blizzard wind LFO, forensic evidence stamp, courtroom gavel & chime, with `localStorage`-persisted volume & mute).
- **Collector Gallery, Integrity Saves & Evidence Cross-Links (v1.3)**: Press + Present contradiction tribunal, 5-pip Credibility meter, **in-HUD Spoiler-Free Evidence Cross-Link Inspector** (dynamically maps each clue to its origin scene, linked cross-examination rounds, and story gates without spoilers), Case Transcript backlog, **3-slot + Auto-Save manager with deterministic `FNV1a-64` integrity checksum & corrupt-save Safe Recovery/Purge**, **Endings (`4/4`) & Detective Achievements (`6/6`) Collector Gallery** with title-screen badges, **Auto-Read (`A`)**, **Keyboard Shortcuts & Audio Controls overlay (`H`)**, and `prefers-reduced-motion` support.

---

## Architecture: Burn Tokens at Build Time

Instead of shipping brittle runtime LLM prompts that fail offline or burn per-player API costs, this project demonstrates the **compile-time narrative engineering** paradigm:

```text
scripts/generate_story.py     -> data/story.json + data/story-bundle.js
scripts/generate_i18n_en.py   -> data/i18n_en.json + data/i18n-en-bundle.js
scripts/build_graph.py        -> graph.html (zero-CDN interactive 78-node SVG & BFS proof visualizer)
scripts/verify_story.py       -> Exhaustive 9,893-state BFS proof + 100% EN coverage gate
scripts/render_store_art.py   -> store_art/cover_630x500.png + store_art/banner_1200x400.png
scripts/pack_itch.py          -> Offline link audit + flat-root dist/zero-testimony-winter-express-itch.zip
```

---

## Local Play & Verification / 本地运行与验证

### Play Immediately (Zero Server Required)
- Play directly in your browser at **https://meat-daemon-404.github.io/testimony-zero-winter-express/** (or explore the interactive 78-node BFS graph at **`/graph.html`**).
- Or open `index.html` / `graph.html` directly from disk via `file://`, or play on **https://meat-daemon-404.itch.io/testimony-zero-winter-express**.

### Verify & Build Package
```bash
# 1. Rebuild story, EN localization, and interactive BFS graph (optional)
python scripts/generate_story.py
python scripts/generate_i18n_en.py
python scripts/build_graph.py

# 2. Run formal 9,893-state BFS verifier & 100% EN localization check
python scripts/verify_story.py

# 3. Check JS syntax
node --check app.js
node --check data/story-bundle.js
node --check data/i18n-en-bundle.js

# 4. Run offline audit & build itch.io uploadable HTML5 zip
python scripts/pack_itch.py
```

### Controls / 操作快捷键

| Action / 操作 | Pointer | Keyboard |
|---|---|---|
| Advance / Skip typewriter | Click dialogue box | `Space` / `Enter` |
| Pick branching choice | Click choice card | `1` – `9` |
| Cycle testimony statements | Click `◀` / `▶` or dots | `←` / `→` |
| Press statement during tribunal | Click Press button | `P` |
| Toggle Auto-Read dialogue mode | HUD Auto button | `A` |
| Toggle Evidence Notebook | HUD Evidence button | `E` |
| Toggle Case Transcript | HUD Log button | `L` |
| Toggle Save / Load | HUD Save button | `S` |
| Mute / unmute procedural WebAudio | HUD SFX button | `M` |
| Open Controls & Audio Volume overlay | Title / HUD Help button | `H` |
| Switch Language (`中 / EN`) | Header `中 / EN` button | — |
| Close drawer / modal | Click backdrop or `✕` | `Esc` |

---

## Storefront Art

<p align="center">
  <img src="store_art/cover_630x500.png" alt="Testimony Zero 630x500 Cover" width="420" />
</p>

---

## License

Released under the [MIT License](LICENSE).
