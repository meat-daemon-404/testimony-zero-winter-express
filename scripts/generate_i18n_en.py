#!/usr/bin/env python3
"""
Deterministic English localization compiler for 《零号证词：冬夜列车》
(Testimony Zero: The Winter Express).

Reads data/story.json, validates 100% coverage of every character, scene,
evidence item, ending, node, choice, and cross-examination statement, and emits:
  - data/i18n_en.json
  - data/i18n-en-bundle.js  (zero-server file:// offline fallback)
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
STORY_PATH = DATA_DIR / "story.json"


def build_en_pack():
    ui = {
        "pageTitle": "Testimony Zero: The Winter Express · 零号证词",
        "titleKicker": "1936 · TRANS-BIRCH EXPRESS · 100% OFFLINE MYSTERY VN",
        "titleMain": "Testimony Zero: Winter Express",
        "titleSub": "A 1936 Frost River Locked-Room Mystery · Sealed With A Kiss",
        "titleBlurbHtml": (
            "A blizzard halts the Trans-Birch Express over Frost River Bridge. Inside locked Cabin 0, bitter almonds linger beside a stopped amber watch.<br />"
            "Before railway gendarmes board at 6:00 AM, shatter four cross-examinations and read the vow hidden beneath a lipstick wax seal."
        ),
        "btnNewGame": "Board & Investigate",
        "btnContinue": "Resume Case File",
        "btnTitleLoad": "Load Save",
        "btnTitleEndings": "Gallery",
        "btnTitleGraph": "BFS Graph",
        "btnTitleHelp": "Controls (H)",
        "btnAudioTitleOn": "Audio: {vol}%",
        "btnAudioTitleOff": "Audio: Muted",
        "btnAudioHudOn": "SFX {vol}%",
        "btnAudioHudOff": "Muted",
        "titleMeta": [
            "4 Suspects & Allies",
            "12 Forensic Clues",
            "4 Cross-Examinations",
            "4 Branching Endings",
        ],
        "titleBadgesLabel": "Unlocked Endings",
        "titleAchLabel": "Achievements",
        "credLabel": "Credibility",
        "credTitle": "Credibility: presenting wrong evidence during cross-examination deducts 1 pip",
        "hudEvidence": "Evidence",
        "hudEvidenceTitle": "Evidence Notebook (Hotkey E)",
        "hudAutoOff": "Auto",
        "hudAutoOn": "Auto ON",
        "hudAutoTitle": "Toggle Auto-Read dialogue (Hotkey A)",
        "hudLog": "Log",
        "hudLogTitle": "Case Transcript (Hotkey L)",
        "hudSave": "Save",
        "hudSaveTitle": "Save & Load (Hotkey S)",
        "hudEndings": "Gallery",
        "hudEndingsTitle": "Endings & Achievements Gallery",
        "hudHelp": "Help",
        "hudHelpTitle": "Keyboard Shortcuts & Audio Controls (Hotkey H)",
        "hudAudioTitle": "Toggle mute (Hotkey M) · Adjust volume in Help (H)",
        "hudHome": "Title",
        "hudHomeTitle": "Return to Title Screen",
        "stmtPrevTitle": "Previous Statement (←)",
        "stmtNextTitle": "Next Statement (→)",
        "titleScreenAria": "Game Title Screen",
        "dialogueBoxAria": "Click to advance dialogue",
        "dockFooterAria": "Keyboard shortcuts",
        "evidenceDrawerAria": "Evidence Notebook",
        "logModalAria": "Case Transcript",
        "saveModalAria": "Save & Load Case Files",
        "endingsModalAria": "Endings & Achievements Gallery",
        "helpModalAria": "Keyboard Shortcuts and Audio Settings",
        "closeAria": "Close",
        "clueToastTag": "EVIDENCE LOGGED",
        "achToastTag": "ACHIEVEMENT UNLOCKED",
        "testimonyPill": "FROST RIVER SALON · CROSS-EXAMINATION",
        "btnPress": "Press Statement",
        "btnPresentOpen": "Present Evidence",
        "testimonyShortcutsHtml": (
            'Keys: <kbd>←</kbd>/<kbd>→</kbd> Cycle · <kbd>P</kbd> Press · <kbd>E</kbd> Evidence'
        ),
        "dockFooterHtml": (
            '<span><kbd>Space</kbd> Advance</span>'
            '<span><kbd>1</kbd>–<kbd>9</kbd> Choice</span>'
            '<span><kbd>A</kbd> Auto</span>'
            '<span><kbd>E</kbd> Evidence</span>'
            '<span><kbd>L</kbd> Log</span>'
            '<span><kbd>S</kbd> Save</span>'
            '<span><kbd>M</kbd> Mute</span>'
            '<span><kbd>H</kbd> Help</span>'
        ),
        "advanceDialogue": "▾ Click or press Space to continue",
        "advanceDialogueAuto": "▸ Auto-reading… (Press A to pause)",
        "advanceOverlay": "▾ Click to return to testimony",
        "pressOverlayBadge": "Press Note · Click to return",
        "rebuttalOverlayBadge": "Rebuttal · Credibility -1",
        "bannerObjection": "HOLD IT! CONTRADICTION!",
        "bannerCredFail": "CREDIBILITY LOST",
        "lockPrefix": "Locked: ",
        "hintContradiction": "\n(Hint: There truly is a flaw in this statement—recheck your forensic notes.)",
        "hintWrongStmt": "\n(Hint: This line may hold up—cycle through adjacent statements and Press for details.)",
        "evidenceDrawerTitle": "Evidence Notebook",
        "presentDrawerTitle": "Select Evidence to Present",
        "presentTargetLabel": "Targeting testimony:",
        "evidenceEmpty": "No evidence logged yet.",
        "evidencePlaceholder": "Select any item on the left to inspect forensic notes.",
        "foundAtPrefix": "Found at ",
        "confirmPresentBtn": "Present “{name}” to Expose Contradiction",
        "logTitle": "Case Transcript",
        "logEmpty": "No dialogue recorded yet.",
        "saveTitle": "Save & Load Case Files",
        "autoSaveLabel": "Auto-Save",
        "autoSaveEmpty": "No auto-save yet",
        "manualSlotLabel": "Case Slot #{n}",
        "manualSlotEmpty": "Empty slot",
        "slotEvidenceCount": "Clues {n}/12",
        "btnSaveSlot": "Save",
        "btnLoadSlot": "Load",
        "btnDelSlot": "Clear",
        "btnRecoverSlot": "Safe Recover",
        "btnPurgeSlot": "Purge Corrupt",
        "saveIntegrityOk": "✓ Verified · FNV1a-64 #{hash}",
        "saveIntegrityLegacy": "Legacy Save (Re-save to seal)",
        "saveIntegrityCorrupt": "⚠ Checksum Mismatch / Corrupt Save",
        "saveCorruptDetail": "This local archive failed integrity verification ({reason}). Use Safe Recover to salvage valid progress or Purge Corrupt to reset.",
        "saveUnrecoverableDetail": "Malformed JSON archive ({reason}). Purge this slot to restore normal saving.",
        "crossLinkTitle": "Evidence Cross-Link Inspector (Spoiler-Free)",
        "crossLinkOrigin": "Origin",
        "crossLinkTribunals": "Linked Cross-Examinations",
        "crossLinkBranches": "Linked Investigation / Story Gates",
        "crossLinkContextOnly": "Forensic & narrative context clue (cross-check with related exhibits).",
        "crossLinkCount": "{n} links",
        "crossLinkNoDirect": "Context",
        "crossLinkBranchLabel": "{act} · {scene}",
        "endingsTitle": "Endings & Achievements Gallery",
        "endingsSecTitle": "Case Outcomes ({n}/4)",
        "achievementsSecTitle": "Detective Achievements ({n}/6)",
        "endingUnlocked": "Unlocked",
        "endingLocked": "Locked",
        "endingLockedName": "???",
        "endingHintPrefix": "Hint: ",
        "btnEndingReplay": "Play Again",
        "btnEndingGallery": "Endings Gallery",
        "btnEndingLoad": "Load Save",
        "testimonyHistoryTag": "{name} (Line {idx}/{total})",
        "pressHistorySpeaker": "Zhou Minglan (Press)",
        "helpModalTitle": "Controls & Offline Audio Synth",
        "helpShortcutsTitle": "Keyboard Shortcuts",
        "helpAudioTitle": "100% Offline Procedural WebAudio",
        "helpAudioNote": "Winter rail double-clack, blizzard wind, evidence stamp, and courtroom gavel — synthesized live with zero external audio files.",
        "helpVolLabel": "Master Volume",
        "helpMuteBtnOn": "Mute Audio (M)",
        "helpMuteBtnOff": "Unmute Audio (M)",
        "helpTestStamp": "Test Stamp",
        "helpTestGavel": "Test Gavel",
        "helpTestChime": "Test Clue Chime",
        "helpShortcuts": [
            ["Space / Enter", "Advance dialogue or skip typewriter"],
            ["1 – 9", "Pick branching choice"],
            ["← / →", "Cycle testimony statements"],
            ["P", "Press current testimony statement"],
            ["A", "Toggle Auto-Read dialogue mode"],
            ["E", "Toggle Evidence Notebook"],
            ["L", "Toggle Case Transcript backlog"],
            ["S", "Toggle Save & Load archive"],
            ["M", "Mute / unmute procedural WebAudio"],
            ["H", "Toggle this Controls & Audio overlay"],
            ["Esc", "Close any open drawer or modal"],
        ],
        "achievements": {
            "first_contradiction": {
                "title": "First Crack in the Alibi",
                "desc": "Expose a contradiction during cross-examination.",
            },
            "forensic_sweep": {
                "title": "Complete Forensic Sweep",
                "desc": "Collect all 12/12 evidence items in a single run.",
            },
            "lamp_decoder": {
                "title": "Flame & Lemon Ink",
                "desc": "Heat-reveal Shen Yanbai's invisible postscript in the dining car.",
            },
            "flawless_tribunal": {
                "title": "Flawless Prosecutor",
                "desc": "Reach a True or Hidden Ending with 5/5 Credibility intact.",
            },
            "bilingual_sleuth": {
                "title": "Bilingual Sleuth",
                "desc": "Switch seamlessly between Chinese and English during your investigation.",
            },
            "master_archivist": {
                "title": "Master Archivist",
                "desc": "Unlock all 4/4 case endings in the collector gallery.",
            },
        },
        "endingHints": {
            "true_ending": "Gather the full evidence chain and indict Gu Changfeng for the railway gendarmes.",
            "hidden_ending": "Earn Lin Wanqing's trust and ferry ticket, heat-reveal the wax-sealed letter in the dining car, and gather all core evidence.",
            "partial_ending": "Name Gu Changfeng while key physical evidence is missing, or opt for a cautious indictment.",
            "bad_ending": "Lose all credibility during cross-examination or indict an innocent passenger.",
        },
        "langToggleLabel": "EN / 中",
        "langToggleTitle": "Switch language (Chinese / English)",
    }

    characters = {
        "narrator": {"name": "Narration", "role": ""},
        "zhou": {"name": "Zhou Minglan", "role": "Antiquities Insurance Investigator · Former Forensics Archivist"},
        "wanqing": {"name": "Lin Wanqing", "role": "Opera Soprano · Shen Yanbai's Former Fiancée"},
        "changfeng": {"name": "Gu Changfeng", "role": "Manuscript Restorer · Shen Yanbai's Protégé"},
        "boyong": {"name": "Cheng Boyong", "role": "Veteran Conductor of the Trans-Birch Express"},
        "ruowei": {"name": "Su Ruowei", "role": "Undercover Columnist · Confidential Informant"},
    }

    scenes = {
        "snow_exterior": {"name": "Frost River Iron Bridge · Blizzard Exterior", "actLabel": "Prologue · Frost River Halt"},
        "cabin_zero": {"name": "Cabin 0 · The Frozen Locked Room", "actLabel": "Act I · The Frozen Room"},
        "corridor": {"name": "First-Class Sleeper Corridor · Kerosene Lamps", "actLabel": "Act I · The Frozen Room"},
        "dining_car": {"name": "Dining Car · Dying Hearth", "actLabel": "Act II · Dark Currents"},
        "conductor_office": {"name": "Conductor's Office · Brass Key & Ledger", "actLabel": "Act II · Dark Currents"},
        "luggage_car": {"name": "Baggage Car · Freezing Cargo Hold", "actLabel": "Act II · Dark Currents"},
        "salon_court": {"name": "First-Class Salon · Frost River Confrontation", "actLabel": "Act III · Testimony Zero"},
        "dawn_station": {"name": "Frost River Platform · Daybreak After Snow", "actLabel": "Finale · Dawn Signature"},
    }

    evidence = {
        "telegram_zero": {
            "name": "Encrypted Telegram No. 0",
            "short": "Shen Yanbai's final urgent dispatch",
            "category": "Document",
            "location": "Zhou Minglan's overcoat pocket",
            "summary": "A coded telegram sent by Shen Yanbai six hours before departure, signed simply “0”.",
            "detail": "The message is terse and urgent: “Minglan, board the Trans-Birch Express at once. The Yongle Frost River Scroll has been swapped; the mole is inside the restoration studio. If I fall silent tonight, look beneath the wax seal.”",
        },
        "broken_watch": {
            "name": "Stopped Amber Pocket Watch",
            "short": "Shattered watch frozen at 00:12",
            "category": "Physical",
            "location": "Cabin 0 mahogany desk",
            "summary": "Shen Yanbai's amber-cased pocket watch, crystal cracked and hands frozen at 00:12.",
            "detail": "Under close inspection, faint thermal condensation rings the inner crystal, and fresh brass scrape marks scar the winding crown. It did not shatter at the moment of death—someone carried it out, wound it forward to 00:12, and smashed it to stage a false time of death.",
        },
        "tea_cup": {
            "name": "Bitter-Almond Teacup",
            "short": "Porcelain cup with white preservative crystals",
            "category": "Toxicology",
            "location": "Cabin 0 tea table",
            "summary": "Half a cup of cold Ceylon black tea carrying a crisp scent of bitter almonds.",
            "detail": "Undissolved translucent white micro-crystals line the bottom—not common liquid poison, but crushed cyanide-soot archival fumigation tablets used exclusively in rare-book restoration studios. Dissolved in hot tea, it kills within thirty seconds.",
        },
        "lock_scratch": {
            "name": "Brass Bolt Wire Scratches",
            "short": "Fresh 45° abrasion across the interior latch",
            "category": "Trace",
            "location": "Cabin 0 interior door frame",
            "summary": "The cabin's interior brass slide-bolt was latched from within, yet the frame bears telling marks.",
            "detail": "Both the brass bolt groove and the upper mahogany doorjamb carry a razor-thin 45-degree scratch flecked with microscopic brass dust. Loop a fine, tensile wire over the bolt through the upper door gap, and anyone can slide the latch shut from the corridor outside.",
        },
        "wax_letter": {
            "name": "Lipstick Wax-Sealed Letter (Testimony Zero)",
            "short": "Ivory envelope sealed with a crimson kiss & camellia",
            "category": "Core",
            "location": "Clutched in Shen Yanbai's left hand",
            "summary": "A heavy ivory envelope sealed in dark crimson wax bearing a sharp lipstick imprint over half a camellia blossom.",
            "detail": "The wax seal is completely unbroken, yet the letter inside holds only two mundane inventory lines amid vast blank paper—and gives off a faint citrus tang. Warmed gently over a flame, invisible ink might reveal Shen's true final words.",
        },
        "cuff_stain": {
            "name": "Soot-Glue Monogrammed Handkerchief",
            "short": "Linen handkerchief embroidered with “G”",
            "category": "Physical",
            "location": "Behind the dining-car cast-iron radiator",
            "summary": "A white linen handkerchief crammed hastily behind the radiator pipes, initialed with a cursive “G”.",
            "detail": "Its folds are crusted with dried pine-soot bookbinding glue, pale archival cyanide crystals, and brown tea stains from wiping a porcelain rim—an exact chemical match to the teacup in Cabin 0.",
        },
        "invisible_postscript": {
            "name": "Revealed Testimony Zero Postscript",
            "short": "Lemon-ink farewell revealed by flame",
            "category": "Secret",
            "location": "Revealed over the dining-car alcohol lamp",
            "summary": "Gently toasted above the brass spirit lamp, Shen Yanbai's urgent calligraphy blooms across the blank page.",
            "detail": "“Wanqing, if I do not survive this night, place our kiss-sealed letter in Minglan's hands. Changfeng took a comprador's bribe to smuggle the authentic scroll across the border; I secretly entrusted the genuine roll to Boyong. The steamer ticket I owed you for ten years is ready. Sail south in safety with the memory of our mountains and rivers. —Yanbai”",
        },
        "duty_log": {
            "name": "Altered Conductor's Duty Log",
            "short": "Blackout hours scraped and rewritten",
            "category": "Document",
            "location": "Conductor's Office desk",
            "summary": "Tonight's official train-circuit and timetable ledger, meticulously penned save for one tampered line.",
            "detail": "Held at an angle to the banker's lamp, razor-scraped fibers roughen the entry “Full-train circuit blackout: 00:05–00:15.” Beneath the fresh strokes, blue-black ink originally read “23:45–23:55.” Someone shifted the blackout window twenty minutes later.",
        },
        "master_key_wax": {
            "name": "Impression Wax on the Master Key",
            "short": "Blue-grey molding wax caught in brass key teeth",
            "category": "Trace",
            "location": "Cheng Boyong's waist keyring",
            "summary": "The sole spare brass master key capable of unlocking First-Class Cabin 0.",
            "detail": "Wedged deep inside the key grooves is a warm speck of blue-grey soft beeswax—the exact impression compound used in antique seal carving and bookbinding. Someone deliberately spilled wine against Cheng Boyong at dinner to take a mold of the key.",
        },
        "smuggled_scroll": {
            "name": "Scroll-Swap Darkroom Print",
            "short": "Photo exposing the forged Yongle Frost River Scroll",
            "category": "Photo",
            "location": "Baggage Car · Su Ruowei's negatives",
            "summary": "A crisp black-and-white print snapped by Su Ruowei inside the baggage car's hidden compartment.",
            "detail": "The frame proves the scroll resting in the official escort crate bears clumsy modern colophons—a forgery. Beneath the false bottom of Gu Changfeng's portable restoration chest lie Yokohama trading-house bills of lading and antique mounting paper.",
        },
        "piano_wire": {
            "name": "0.2mm Brass Zither Wire",
            "short": "Fine brass wire matching the door-frame abrasion",
            "category": "Physical",
            "location": "False bottom of Gu Changfeng's repair chest",
            "summary": "A bamboo bobbin wound with ultra-fine, high-tensile brass wire used to tension scroll rollers and zither strings.",
            "detail": "Forty centimeters from the tip, the wire shows a fresh snip, a taut bend crease, and specks of mahogany lacquer matching the 45-degree scratch on Cabin 0's doorjamb—the exact tool used to stage the locked room.",
        },
        "ticket_stub": {
            "name": "Taku Harbor First-Class Steamer Ticket",
            "short": "Southbound passage purchased by Shen Yanbai",
            "category": "Document",
            "location": "Connecting vestibule · Lin Wanqing's coat pocket",
            "summary": "A first-class steamship ticket departing Taku Harbor at dawn for the southern seas, pressed with half a dried camellia petal.",
            "detail": "Passenger: “Lin Wanqing.” Purchaser signature: “Shen Yanbai,” dated three days before departure. Lin Wanqing did not board this train for bitter revenge—she came to keep a ten-year-old farewell promise.",
        },
    }

    endings = {
        "true_ending": {
            "code": "END I",
            "title": "Daybreak Over Frost River",
            "subtitle": "True Ending · Ironclad Verdict",
        },
        "hidden_ending": {
            "code": "END S",
            "title": "Sealed With A Kiss",
            "subtitle": "Hidden Ending · The Unbroken Vow",
        },
        "partial_ending": {
            "code": "END II",
            "title": "The Silent Witness",
            "subtitle": "Partial Truth · Unfinished Dossier",
        },
        "bad_ending": {
            "code": "END III",
            "title": "Train of Eternal Frost",
            "subtitle": "Misdirection Bad End · The Killer Escapes",
        },
    }

    nodes = {
        # PROLOGUE
        "pro_01": {
            "text": "The twenty-third night of the twelfth lunar month, 1936. A howling blizzard swallows Frost River Iron Bridge. With a piercing whistle, the obsidian-black international sleeper “Trans-Birch Express” grinds to a halt above the frozen gorge—snowdrifts have buried the rails ahead.",
        },
        "pro_02": {
            "text": "My fingers brush the yellowed “Telegram No. 0” inside my overcoat. Six hours ago, master rare-book connoisseur Shen Yanbai summoned me aboard with a cryptic plea: “The Yongle Frost River Scroll has been swapped; the mole is inside the studio. If I fall silent tonight, look beneath the wax seal.”",
        },
        "pro_03": {
            "text": "At 00:20, urgent knocking jolts the entire first-class carriage awake. Conductor Cheng Boyong bars my path, his face drained of color. “Mr. Zhou—something terrible has happened to Master Shen. Cabin 0 was bolted from the inside. When we broke down the door, he was already dead.”",
        },
        "pro_04": {
            "text": "“With the tracks buried, the railway gendarmes won't reach us before six in the morning.” I take the kerosene lantern from his hand. “Until dawn, nobody leaves this carriage. Keep everyone who saw Master Shen in the corridor—I'll inspect the cabin first.”",
        },
        "pro_05": {
            "text": "Pushing open the heavy teak door of Cabin 0, a whisper of bitter almonds mingles with old ink and aged paper. Shen Yanbai slumps peacefully across his mahogany desk without a single external wound. Beyond the double-glazed panes, snow lashes the glass; inside, the room feels like an amber casket frozen in time.",
        },
        # ACT 1
        "act1_hub": {
            "text": "The truth must be locked down before 6:00 AM. I should inspect all four key spots inside Cabin 0, then question the three witnesses waiting in the corridor.",
            "choices": [
                {"text": "Inspect the mahogany desk and shattered amber pocket watch", "tag": "Physical"},
                {"text": "Examine the half-drunk cup of cold black tea on the side table", "tag": "Toxicology"},
                {"text": "Check the forced brass slide-bolt and interior door frame", "tag": "Locked Room"},
                {"text": "Retrieve the wax-sealed envelope clutched in Shen Yanbai's left hand", "tag": "Core"},
                {"text": "Step into the corridor and question opera soprano Lin Wanqing", "tag": "Interview"},
                {"text": "Step into the corridor and question restoration assistant Gu Changfeng", "tag": "Interview"},
                {"text": "Step into the corridor and verify Conductor Cheng Boyong's account", "tag": "Interview"},
                {
                    "text": "Crime-scene clues secured—search the rest of the train (Advance to Act II)",
                    "tag": "Advance",
                    "lockReason": "Inspect all four pieces of evidence inside Cabin 0 first",
                },
            ],
        },
        "act1_desk_01": {
            "text": "At the corner of the mahogany desk lies a cracked amber pocket watch, its hands frozen dead at 00:12. At first glance, it looks as though Shen knocked it to the floor in his final collapse.",
        },
        "act1_desk_02": {
            "text": "Holding it to the kerosene lamp, however, I spot a faint halo of condensation inside the crystal—and fresh brass gouges on the winding crown. This watch left the warm cabin, was deliberately wound forward to 00:12, and was smashed to forge the time of death!",
        },
        "act1_tea_01": {
            "text": "Half a cup of Ceylon black tea sits ice-cold in bone china. Leaning close, a sharp whiff of bitter almonds cuts through the tea aroma—the textbook signature of cyanide poisoning.",
        },
        "act1_tea_02": {
            "text": "Oddly, translucent white micro-crystals coat the bottom of the cup. I saw this compound once in the forensics archive: cyanide-soot archival fumigation tablets used to protect rare manuscripts from bookworms. Crushed into hot tea, it stops a heart in thirty seconds.",
        },
        "act1_door_01": {
            "text": "Solid ice seals the compartment window shut; the only way in or out is this thick teak door. The interior brass slide-bolt bent into an arc when they forced the lock, proving the door really was bolted from within.",
        },
        "act1_door_02": {
            "text": "Wait... along the upper doorjamb and the bolt's recessed notch runs a razor-thin fresh lacquer scratch glinting with microscopic brass dust. Loop a fine wire through the upper door gap, and a killer could snap the bolt shut from the corridor outside!",
        },
        "act1_letter_01": {
            "text": "Shen Yanbai's cold left hand guards a heavy ivory envelope. Its dark crimson wax seal remains completely intact, stamped with a crisp plum-red lipstick kiss layered over half a camellia blossom.",
        },
        "act1_letter_02": {
            "text": "Four characters are inked across the back: “Testimony Zero.” Peeking through an unglued fold, I see only two plain inventory lines amid acres of blank paper—yet the sheet carries a faint scent of citrus. Held over gentle heat, hidden words might surface.",
        },
        "act1_wanqing_01": {
            "text": "Beneath a flickering brass sconce stands Lin Wanqing in an emerald velvet coat, clutching an embroidered silk handkerchief. Her voice is hushed yet carries an opera singer's crystalline edge: “Mr. Zhou—have you come to put my lipstick seal on trial as well?”",
        },
        "act1_wanqing_choice": {
            "text": "Her eyes are faintly rimmed with red, though she refuses to let a crack show in her poise. How should I approach her?",
            "choices": [
                {"text": "“Master Shen wired me before departure. I know he was waiting for someone he could trust.”", "tag": "Gentle Probe"},
                {"text": "“Someone saw you near Cabin 0 at 00:10, and the wax seal matches your exact shade of lipstick.”", "tag": "Direct Pressure"},
            ],
        },
        "act1_wanqing_trust": {
            "text": "She stills for a beat, the tension ebbing slightly from her shoulders. “...So you are Minglan. Ten years ago when we broke off our engagement, I gave him a camellia wax stamp and joked that only a kiss-sealed letter speaks the truth. I handed him the envelope at 11:30 and returned to my berth. I never poisoned him.”",
        },
        "act1_wanqing_press": {
            "text": "Lin Wanqing lets out a cold laugh and meets my gaze squarely. “If I meant to murder him, why leave my own lipstick mark brazenly at the scene? I delivered the letter at 11:30 and went straight to my room. If you swallow a clumsy frame-up whole, you're no better than the railway gendarmes.”",
        },
        "act1_changfeng_01": {
            "text": "Gu Changfeng adjusts his round gold-rimmed spectacles, the backs of his hands still trembling faintly. “Mr. Zhou, Master Shen raised me like a son—I can scarcely breathe. After 11:30 I stayed in the dining car checking our escort ledger. I never set foot in this corridor!”",
        },
        "act1_changfeng_02": {
            "text": "He nudges his glasses higher and lowers his voice. “Still... at 00:10 when I went for water, I thought I saw Miss Lin hurrying back from Cabin 0 through the glass door. And that envelope on his desk—isn't it sealed with a woman's kiss?”",
        },
        "act1_boyong_01": {
            "text": "Cheng Boyong stands beside the splintered doorway with hands clasped behind his back, steady as an iron stanchion. “Eighteen years I've worked this line. The sole spare key to Cabin 0 hangs right here on my belt—it never left my side tonight.”",
        },
        "act1_boyong_02": {
            "text": "“As for the blackout?” He hesitates half a heartbeat before answering. “The gale snapped an exterior battery lead; the train went dark for ten minutes from 00:05 to 00:15. Every other minute the corridor lamps burned bright. Nobody could slip into Cabin 0 unseen.”",
        },
        "act1_to_act2": {
            "text": "All four pieces of evidence in Cabin 0 whisper the same rebuttal: this was no 00:12 crime of passion, but a precision-timed locked-room poisoning. As the blizzard howls harder, it is time to search the dining car, conductor's office, and baggage car.",
        },
        # ACT 2
        "act2_hub": {
            "text": "Three hours remain until the gendarmes arrive. The frozen train groans in the gale—where should I investigate next?",
            "choices": [
                {"text": "Visit the Dining Car: verify Gu Changfeng's alibi and inspect the hearth", "tag": "Dining Car"},
                {"text": "Return to the Dining Car lamp: gently heat the wax-sealed letter to reveal hidden ink", "tag": "Reveal Ink"},
                {"text": "Visit the Conductor's Office: inspect Cheng Boyong's duty log and master key", "tag": "Office"},
                {"text": "Visit the Baggage Car: track down informant Su Ruowei and the Frost River Scroll", "tag": "Baggage Car"},
                {
                    "text": "Convene the First-Class Salon Confrontation and expose Testimony Zero (Advance to Act III)",
                    "tag": "Confront",
                    "lockReason": "Inspect the Conductor's Office duty log at minimum first",
                },
            ],
        },
        "act2_dining_01": {
            "text": "The copper stove in the dining car glows with dying embers. Gu Changfeng sits alone in a window booth over spread-out manifests, a small brass alcohol tea-warmer burning steadily beside his elbow.",
        },
        "act2_dining_02": {
            "text": "Spotting me, Gu snaps his ledger shut. “Mr. Zhou, I truly sat here the entire evening. Ask the steward—just before 11:30 I even ordered a fresh pot of black coffee.”",
        },
        "act2_dining_03": {
            "text": "“And between 11:30 and midnight, the steward was already dozing in the galley, wasn't he?” Circling the table, my eye catches a corner of white linen jammed behind the cast-iron radiator pipes near his boots.",
        },
        "act2_dining_04": {
            "text": "I hook the handkerchief free with my fountain pen. A cursive “G” is stitched in the corner—and its folds are smeared with pine-soot glue, tea stains, and white cyanide crystals! Gu turns chalk-pale: “That's—I dirtied it repairing a scroll earlier today and tossed it away!”",
        },
        "act2_dining_choice": {
            "text": "Muttering an excuse about fetching clean spectacles, Gu bolts from the dining car. The brass spirit lamp still flickers warmly on the table, reminding me of the faint citrus aroma on Shen Yanbai's blank wax-sealed letter.",
            "choices": [
                {"text": "While alone, hold the letter gently above the spirit flame to test for invisible ink", "tag": "Reveal Ink"},
                {"text": "Don't risk scorching physical evidence—pocket the handkerchief and leave", "tag": "Preserve"},
            ],
        },
        "act2_decode_01": {
            "text": "Holding the paper three inches above the steady blue-gold flame, I keep the crimson lipstick seal safely clear. Slowly, amber-brown calligraphy blooms across the empty sheet—Shen Yanbai really did write his true “Testimony Zero” in lemon juice!",
        },
        "act2_decode_02": {
            "text": "“Changfeng took a comprador's bribe to smuggle the authentic scroll; I secretly entrusted the true roll to Boyong. The steamer ticket I owed you for ten years is ready—sail south safely with the memory of our mountains and rivers.” ...So everyone's silence was protecting the very same promise!",
        },
        "act2_office_01": {
            "text": "Timetables and a brass station clock crowd the cramped conductor's office. Cheng Boyong stands with his back turned boiling kettle water, his leather-bound duty log held open beneath a brass paperweight.",
        },
        "act2_office_02": {
            "text": "Tilting the green banker's lamp across the page, I spot scraped paper fibers immediately: beneath “Blackout 00:05–00:15,” the original blue-black ink clearly read “23:45–23:55”!",
        },
        "act2_office_choice": {
            "text": "Cheng Boyong pivots with the iron kettle, his hawk-sharp gaze locking onto my hand. How should I press my advantage?",
            "choices": [
                {"text": "Hold back on the log for now; study the brass master key on his belt as I take a cup", "tag": "Observe"},
                {"text": "Confront him directly over altering the blackout hours and force the hidden truth", "tag": "Press Hard"},
            ],
        },
        "act2_office_key": {
            "text": "Steadying his tilted keyring, my fingertip brushes a warm speck of blue-grey molding beeswax wedged in the brass teeth! “Conductor—did someone spill wine and bump against your hip during dinner?”",
        },
        "act2_office_key_02": {
            "text": "Cheng Boyong jolts visibly, his voice dropping to a rumble. “It was Mr. Gu... He claimed he slipped carrying claret and caught my waist. So that's how!” He snaps the ledger shut. “Mr. Zhou, when we face off in the salon, I won't shield a viper.”",
        },
        "act2_office_press": {
            "text": "Cheng Boyong exhales heavily and lowers his guard. “I hid the 11:45 blackout because I was secretly stashing a sealed scroll box for Master Shen inside the locomotive vault! And look at this master key—Gu Changfeng spilled wine against my belt at dinner, and somehow left blue-grey wax right in its teeth!”",
        },
        "act2_cargo_01": {
            "text": "Sliding back the heavy iron door, the baggage car hits me like an icebox. Between stacked crates flares the brief blue flash of a magnesium bulb—a young woman in a camel trench coat deftly tucks away a vintage Leica camera.",
        },
        "act2_cargo_02": {
            "text": "“Freeze, investigator. Su Ruowei, Morning Bell Gazette.” She blows frost off her lens with a knowing smirk. “Master Shen invited me aboard to expose an antiquities smuggling ring. Pity—I no sooner photographed the hidden cargo than murder struck up front.”",
        },
        "act2_cargo_choice": {
            "text": "Su Ruowei holds the decisive darkroom print of the Yongle Frost River Scroll, yet she is clearly sizing up how far I can be trusted.",
            "choices": [
                {"text": "Show her “Telegram No. 0”, pool every lead, and inspect Gu's portable repair chest", "tag": "Full Alliance"},
                {"text": "Stay strictly by the book—take only her scroll photograph without prying open luggage", "tag": "Cautious"},
            ],
        },
        "act2_cargo_ally_01": {
            "text": "Seeing the telegram cipher, Su Ruowei hands over a still-damp darkroom print without hesitation. “Deal! The scroll in the escort crate is a hasty forgery. Under the false bottom of Gu Changfeng's portable repair chest sit Yokohama trading-house bills of lading.”",
        },
        "act2_cargo_ally_02": {
            "text": "Together we lift the false panel inside Gu's restoration box—beside glue jars and mounting paper lies a spool of 0.2mm brass zither wire! Its freshly clipped kink and traces of red mahogany lacquer match the doorjamb scratches in Cabin 0 down to the hair.",
        },
        "act2_cargo_ally_03": {
            "text": "Su Ruowei lowers her voice with one more lead: “Something else. Earlier in the vestibule, a paper slipped out of Lin Wanqing's coat pocket. She snatched it up fast, but I caught the stamp—a first-class steamer ticket sailing from Taku Harbor at dawn. Go ask her about it.”",
        },
        "act2_wanqing_ticket_01": {
            "text": "In the frost-rimmed vestibule between carriages, Lin Wanqing finally opens her gloved palm. The first-class steamer ticket bears “Shen Yanbai” on the purchaser line, folded around half a dried camellia petal.",
        },
        "act2_wanqing_ticket_02": {
            "text": "“He told me storms were closing in and begged me to board at dawn for the south.” Her fingers trace the ticket's crease as tears gloss her eyes. “I thought he was pushing me away all over again... Mr. Zhou, please uncover what he truly meant to tell me.”",
        },
        "act2_cargo_cautious": {
            "text": "Su Ruowei raises an eyebrow and slips only the scroll-swap print into my palm. “Suit yourself, textbook investigator. Just remember—without the physical locked-room gimmick in hand, a photograph alone won't bury a cunning restorer.”",
        },
        "act2_to_act3": {
            "text": "4:30 AM. Every brass chandelier burns bright inside the first-class salon. Lin Wanqing, Gu Changfeng, Cheng Boyong, and Su Ruowei gather around the velvet table as the storm finally ebbs above the pale ice of Frost River.",
        },
        "act3_intro_02": {
            "text": "“Ninety minutes remain before the railway gendarmes board.” I set Testimony Zero squarely at the center of the table. “Now let us place every testimony under the lamp—wherever a statement contradicts the facts, I will present the evidence on the spot.”",
        },
        # ACT 3 CROSS-EXAMINATIONS
        "cx1_testimony": {
            "title": "Round 1 · The Conductor's Blackout Window",
            "subtitle": "Cycle through Cheng Boyong's four statements and click “Present Evidence” on the contradiction",
            "statements": [
                {
                    "text": "Tonight's blizzard shook loose an exterior wire, cutting power across every carriage for ten full minutes.",
                    "press": "“Storm failure, or did someone pull a breaker?” Cheng replies firmly: “The fuse box lead seal is unbroken—it was the storm.”",
                },
                {
                    "text": "My duty log states it plain as day: the blackout ran from 00:05 to 00:15.",
                    "press": "“Conductor, will you swear the corridor lights were burning at 23:45?” His throat tightens, yet he stubbornly nods.",
                    "hint": "Check the scraped ink times recorded in the Conductor's Office duty log.",
                },
                {
                    "text": "Outside those ten minutes, every kerosene sconce and ceiling lamp lit the corridor from end to end.",
                    "press": "“Meaning only during that ten-minute blackout did the killer have total darkness.” Cheng does not dispute it.",
                },
                {
                    "text": "When we forced the cabin door at 00:20, Master Shen had already stopped breathing.",
                    "press": "“And the interior brass bolt was latched solid—Miss Lin and Mr. Gu both saw it firsthand.”",
                },
            ],
            "wrongRebuttal": "Cheng Boyong frowns darkly. “Mr. Zhou, that item has nothing to do with the blackout schedule. Produce real proof before accusing me of dereliction!”",
        },
        "cx1_break_01": {
            "text": "“Hold it! You scraped ‘23:45–23:55’ off your own duty log and rewrote it as ‘00:05–00:15’!” I lay the ledger beneath the chandelier, revealing the frayed fibers and blue-black ink underneath.",
        },
        "cx1_break_02": {
            "text": "Silence stretches before Cheng Boyong slowly removes his peaked cap. “...I altered it. During the 23:45 blackout I was stashing a secret scroll crate for Master Shen inside the engine vault. I shifted the time to stay out of trouble, but I swear I never harmed him!”",
        },
        "cx1_break_03": {
            "text": "Gu Changfeng rises at once, a cold glint crossing his lenses. “If the blackout happened earlier at 23:45, that clears me even further! Hear my testimony, Mr. Zhou—the exact time of death is sitting right on Master Shen's desk!”",
        },
        "cx2_testimony": {
            "title": "Round 2 · The 00:12 Alibi & Frame-Up",
            "subtitle": "Gu Changfeng tries to pin the murder on 00:12 and frame Lin Wanqing—expose the lie",
            "statements": [
                {
                    "text": "After 11:30 I remained in the dining car auditing manuscripts; I had no reason to run back in the dark.",
                    "press": "“Who can vouch for you during the 23:45 blackout?” Gu adjusts his glasses: “In pitch darkness everyone kept to their seats—are you accusing me of murder by guesswork?”",
                },
                {
                    "text": "More decisively, Master Shen's amber pocket watch shattered at 00:12—proving the exact minute he was killed!",
                    "press": "“How do you know the watch broke the moment he died?” Gu sneers: “The hands froze at 00:12—did they walk forward by themselves?”",
                    "hint": "Re-examine the inner condensation and fresh crown scratches on the stopped amber pocket watch.",
                },
                {
                    "text": "At 00:10 I stepped over for water and saw Miss Lin hurrying down the corridor from Cabin 0.",
                    "press": "Lin Wanqing cuts in icily: “I went to the washroom for a hot-water bottle—I never touched his door!”",
                },
                {
                    "text": "Her lipstick-sealed letter sits right beside his body. Motive and opportunity—what more proof do you need?",
                    "press": "“An unopened envelope makes someone a killer?” Su Ruowei scoffs softly.",
                },
            ],
            "wrongRebuttal": "Gu Changfeng smirks coldly. “Mr. Zhou, that hardly overturns a pocket watch frozen at 00:12. Surely you aren't making excuses for Miss Lin?”",
        },
        "cx2_break_01": {
            "text": "“Watch hands don't walk on their own—a killer winds them!” I hold up the amber watch. “Fresh scratches scar the crown teeth, and thermal mist rings the inside of the glass. Someone wound this watch forward to 00:12 and smashed it to conceal the real murder window during the 23:45 blackout!”",
        },
        "cx2_break_02": {
            "text": "Lin Wanqing's eyes flash bright. “So you merely seized on seeing me in the corridor at 00:10—using a rigged pocket watch to shove me onto the gallows!”",
        },
        "cx2_break_03": {
            "text": "Beads of cold sweat break across Gu's temple, yet he slams the table in counterattack: “Absurd! Even if he died at 23:45, Cabin 0 was bolted solid from the inside! How could any killer slip in, poison him, and latch the interior bolt after leaving?”",
        },
        "cx3_testimony": {
            "title": "Round 3 · The Frozen Locked-Room Trick",
            "subtitle": "Shatter Gu Changfeng's claim that nobody could latch the interior door bolt from outside",
            "statements": [
                {
                    "text": "Cabin 0's window is frozen shut in solid ice; no one could possibly escape through the pane.",
                    "press": "“Agreed. The killer never used the window—he walked right out the front door.”",
                },
                {
                    "text": "When they broke in, the interior brass slide-bolt bent in its bracket—proving it was bolted from within.",
                    "press": "“It was bolted, yes—but who said the hand pulling the bolt had to stay inside the room?” Gu's jaw stiffens.",
                },
                {
                    "text": "Nobody walks through solid teak, and no tool can slide an interior bolt shut from the corridor—it's an airtight locked room!",
                    "press": "“No tool?” I lock onto his curling fingers. “An antique scroll restorer is never short of fine, tensile wire.”",
                    "hint": "Present the trace abrasion or brass wire proving the bolt was drawn shut from outside.",
                },
                {
                    "text": "If you can't even explain the locked room, what right do you have to accuse me?",
                    "press": "“Patience. Once the locked room falls, you can explain the poison dust on your linen.”",
                },
            ],
            "wrongRebuttal": "Gu wipes his brow and snaps back: “Does that explain an interior brass bolt? Speculation isn't proof, Mr. Zhou!”",
        },
        "cx3_break_01": {
            "text": "“A fresh 45-degree brass abrasion scores both the bolt notch and upper doorjamb! Loop a 0.2mm brass zither wire through the upper gap, tug the interior slide-bolt home from the corridor, and whip the wire clear—instant forged locked room!”",
        },
        "cx3_break_02": {
            "text": "Cheng Boyong rises sharply and slams his master key onto the velvet. “And during dinner someone spilled wine against my hip, leaving blue-grey molding wax inside my key teeth—duplicate the key, enter during the 23:45 blackout, poison the tea, and lock the door with wire!”",
        },
        "cx3_break_03": {
            "text": "Gu Changfeng drops every vestige of polite warmth, his voice colder than Frost River ice: “A dazzling fairy tale! Pity you possess zero proof tying me to the poison—or giving me any reason to betray my own teacher!”",
        },
        "cx4_testimony": {
            "title": "Final Round · Fatal Crystals & Motive",
            "subtitle": "Deliver the decisive physical evidence that breaks Gu Changfeng completely",
            "statements": [
                {
                    "text": "Master Shen ran a restoration studio—half the staff handled cyanide fumigation tablets. Bitter almonds prove nothing about me!",
                    "press": "“Yet aboard the Trans-Birch Express, besides Master Shen, only his traveling assistant carried pine-soot glue and archival tablets.”",
                },
                {
                    "text": "I never touched a single cup of black tea in the dining car, and my clothes are spotless—not a speck of poison or tea stain on me!",
                    "press": "“Spotless?” I slide my hand into my trench coat pocket. “Cast-iron radiators make poor hiding places.”",
                    "hint": "Present the physical proof directly linking the cyanide tea stains or scroll-swap plot to Gu Changfeng.",
                },
                {
                    "text": "I served Master Shen seven years and escorted the Yongle Frost River Scroll beside him—what motive could I have to kill him?",
                    "press": "Su Ruowei speaks up coolly: “What if the scroll in that escort crate was already a fake?”",
                },
                {
                    "text": "Without tangible proof directly implicating me, when the gendarmes board at dawn I walk off an innocent man.",
                    "press": "“Then let this piece of evidence deliver the verdict.”",
                },
            ],
            "wrongRebuttal": "Gu's lip curls into an icy smile. “That's your grand finale? Without direct proof against me, your little tribunal is over.”",
        },
        "cx4_break_01": {
            "text": "“What's over is your masquerade!” I slam the decisive evidence onto the salon table. Pine-soot glue, cyanide crystals, Ceylon tea stains, and the scroll-swap conspiracy stand exposed beneath the white lamps—the entire salon falls dead silent.",
        },
        "act3_accuse_choice": {
            "text": "Every lie has been torn apart, and the first pale silver of dawn breaks over Frost River. As lead investigator, I must name Shen Yanbai's killer and make my final choice.",
            "choices": [
                {"text": "Indict Gu Changfeng—the evidence chain is airtight; hand every exhibit to the gendarmes", "tag": "Ironclad Verdict"},
                {"text": "Indict Gu Changfeng—but before the gendarmes board, place the revealed Testimony Zero into Lin Wanqing's hands", "tag": "Sealed With A Kiss"},
                {"text": "Name Gu Changfeng prime suspect—yet with gaps in the physical chain, detain him for smuggling first", "tag": "Cautious Close"},
                {"text": "Indict Lin Wanqing—the lipstick seal and 00:10 corridor sighting still raise unanswered doubt", "tag": "Misdirect"},
                {"text": "Indict Cheng Boyong—only he held the master key and tampered with the official duty log", "tag": "Misdirect"},
            ],
        },
        # ENDINGS
        "act3_verdict_gu_full": {
            "text": "Confronted with the “G”-monogrammed poisoned handkerchief, the 0.2mm brass zither wire, and the scroll-swap darkroom print, Gu Changfeng collapses back into his armchair as his gold spectacles shatter on the floor. “...He was too stubborn! Hand over one scroll and we'd both live like kings—why did he have to hide the genuine piece from me!”",
        },
        "act3_verdict_gu_full_02": {
            "text": "At 6:00 AM the blizzard dies completely. Railway gendarmes trudge through knee-deep drifts aboard the Trans-Birch Express and lead a handcuffed Gu Changfeng away. Cheng Boyong quietly retrieves the authentic Yongle Frost River Scroll from the locomotive vault, sealing it alongside the full evidentiary file.",
        },
        "end_true": {
            "text": "Morning sun pierces the leaden clouds above Frost River, gilding the black carriages in warm amber light. The killer faces justice and the national treasure is safe—yet the unopened wax-sealed letter rests locked inside the iron dossier box, its unspoken devotion still waiting for eyes wise enough to hold it near a flame.",
            "epilogue": "[True Ending · Daybreak Over Frost River]\nThrough rigorous forensic work and sharp cross-examination, you shattered the locked-room poisoning and rescued the authentic Yongle Frost River Scroll.\nTip: Heat-reveal the wax-sealed letter in the dining car and earn Lin Wanqing's trust and steamer ticket to unlock Hidden Ending S (Sealed With A Kiss).",
        },
        "act3_verdict_hidden": {
            "text": "Poisoned handkerchief, 0.2mm brass wire, scroll-swap negative, and impression wax—four ironclad exhibits pin Gu Changfeng to the velvet table. His voice breaks into a hoarse confession as Cheng Boyong and the train guards bind his wrists.",
        },
        "act3_verdict_hidden_02": {
            "text": "Ten minutes remain before the gendarmes arrive. Fine sunlit snow drifts across Frost River Platform. By the quiet carriage steps I stop Lin Wanqing and gently lay the heat-revealed “Testimony Zero”—its crimson camellia lipstick seal still whole—into her open palm.",
        },
        "act3_verdict_hidden_03": {
            "text": "As Lin Wanqing reads the scorched calligraphy blooming across the page, a single hot tear falls onto the edge of her Taku Harbor steamer ticket. She lifts the crimson camellia wax seal softly to her lips and whispers: “Yanbai—this time, I won't be late. I'll carry our mountains and rivers safely into spring.”",
        },
        "end_hidden": {
            "text": "At 6:05 AM, the southbound transfer whistle echoes serenely down Frost River Gorge. The culprit is in custody and the authentic scroll rides safely under Su Ruowei and Cheng Boyong's watch. At the far end of the platform, a figure in emerald velvet clasps a kiss-sealed letter and steps into the sunlit snow.",
            "epilogue": "[Hidden Ending · Sealed With A Kiss]\nYou not only cracked the locked-room murder and antiquities conspiracy, but read the final devotion Shen Yanbai hid beneath an unbroken lipstick wax seal.\nAll twelve clues and all four passengers' fates find closure in the winter dawn.",
        },
        "act3_verdict_partial": {
            "text": "“Hah... just as I thought.” Gu Changfeng straightens his crooked tie with icy composure. “Without the complete locked-room gimmick and poison link, the gendarmes can only question me over a swapped painting. For murder, a courtroom demands ironclad proof.”",
        },
        "act3_verdict_partial_02": {
            "text": "The gendarmes detain Gu Changfeng on suspicion of antiquities smuggling, yet gaps in the physical chain leave Shen Yanbai's death filed as an open inquiry. On the snowy platform, Su Ruowei sighs softly: “We were only one final puzzle piece away from burying him.”",
        },
        "end_partial": {
            "text": "The express pulls slowly off Frost River Bridge into pale winter mist. The mastermind did not walk completely free, yet loopholes remain in the margins of the case file. Gripping Telegram No. 0 in my pocket, I know this winter duel is far from finished.",
            "epilogue": "[Partial Truth · The Silent Witness]\nYou identified the true culprit, yet lacked the complete triad of decisive evidence (poisoned handkerchief + scroll-swap photo + brass wire) or chose a cautious close.\nTip: Search both the Dining Car and Baggage Car thoroughly—and form a full alliance with Su Ruowei—to secure the True or Hidden Ending.",
        },
        "act3_wrong_wanqing": {
            "text": "Lin Wanqing steps back in disbelief, then closes her eyes with a bitter, wintry smile. “...So even the one man Shen Yanbai trusted most chose to believe a planted lipstick seal.” In the shadowed corner, Gu Changfeng quietly unclenches his fist.",
        },
        "act3_wrong_boyong": {
            "text": "Cheng Boyong lets out a wry sigh and lays his brass keyring on the table. “I altered the log out of stubborn loyalty—but if you clap irons on me, the one man smiling tonight will walk right off this train with the real scroll.”",
        },
        "act3_credibility_fail": {
            "text": "“Enough!” Gu Changfeng springs up to cut off the chaotic inquiry. “Mr. Zhou has waved irrelevant trinkets one time too many and lost all credibility! Conductor Cheng, seal the salon—at dawn we hand Miss Lin over for the 00:12 locked-room murder!”",
        },
        "act3_bad_epilogue": {
            "text": "At 5:30 AM, while everyone rushes to guard the wrong suspect, the rear baggage-car door glides quietly ajar. A slender silhouette clutching a portable restoration chest leaps into the snowdrifts and vanishes along the frozen riverbank before sunrise.",
        },
        "end_bad": {
            "text": "By the time I finally notice what was tucked behind the dining-car radiator, only a trail of footprints fading beneath fresh snow remains beside the platform. On the mahogany desk, an amber pocket watch sits frozen at 00:12—mocking a winter trial led completely astray.",
            "epilogue": "[Misdirection Bad End · Train of Eternal Frost]\nDeduction errors or an unjust indictment allowed the true killer to slip into the blizzard.\nTip: Use “Press” on each testimony line to uncover subtle openings, then cross-check your Evidence Notebook before presenting.",
        },
    }

    return {
        "lang": "en",
        "ui": ui,
        "characters": characters,
        "scenes": scenes,
        "evidence": evidence,
        "endings": endings,
        "nodes": nodes,
    }


def validate_coverage(story, pack):
    errors = []

    for cid in story["characters"]:
        if cid not in pack["characters"]:
            errors.append(f"Missing EN character: {cid}")
    for sid in story["scenes"]:
        if sid not in pack["scenes"]:
            errors.append(f"Missing EN scene: {sid}")
    for eid in story["evidence"]:
        if eid not in pack["evidence"]:
            errors.append(f"Missing EN evidence: {eid}")
    for end_id in story["endings"]:
        if end_id not in pack["endings"]:
            errors.append(f"Missing EN ending: {end_id}")

    for nid, node in story["nodes"].items():
        en_node = pack["nodes"].get(nid)
        if not en_node:
            errors.append(f"Missing EN node: {nid}")
            continue
        ntype = node["type"]
        if ntype in ("dialogue", "choice", "ending"):
            if not en_node.get("text"):
                errors.append(f"Missing EN text on node: {nid}")
        if ntype == "choice":
            en_choices = en_node.get("choices", [])
            if len(en_choices) != len(node["choices"]):
                errors.append(
                    f"Choice count mismatch on {nid}: zh={len(node['choices'])} vs en={len(en_choices)}"
                )
            else:
                for i, ch in enumerate(node["choices"]):
                    if ch.get("lockReason") and not en_choices[i].get("lockReason"):
                        errors.append(f"Missing EN lockReason on {nid}.choices[{i}]")
        elif ntype == "testimony":
            if not en_node.get("title") or not en_node.get("subtitle") or not en_node.get("wrongRebuttal"):
                errors.append(f"Missing EN testimony header/rebuttal on {nid}")
            en_stmts = en_node.get("statements", [])
            if len(en_stmts) != len(node["statements"]):
                errors.append(
                    f"Statement count mismatch on {nid}: zh={len(node['statements'])} vs en={len(en_stmts)}"
                )
            else:
                for i, st in enumerate(node["statements"]):
                    if not en_stmts[i].get("text") or not en_stmts[i].get("press"):
                        errors.append(f"Missing EN statement/press on {nid}.statements[{i}]")
        elif ntype == "ending":
            if node.get("epilogue") and not en_node.get("epilogue"):
                errors.append(f"Missing EN epilogue on {nid}")

    if errors:
        print("EN I18N COVERAGE CHECK FAILED:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)


def main():
    story = json.loads(STORY_PATH.read_text(encoding="utf-8"))
    pack = build_en_pack()
    validate_coverage(story, pack)

    json_path = DATA_DIR / "i18n_en.json"
    bundle_path = DATA_DIR / "i18n-en-bundle.js"

    json_path.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    bundle_path.write_text(
        "// Auto-generated offline EN localization bundle from data/i18n_en.json\n"
        "window.__I18N_EN__ = " + json.dumps(pack, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    print(
        f"[OK] Built {json_path.name} & {bundle_path.name}: "
        f"100% coverage across {len(pack['nodes'])} nodes, "
        f"{len(pack['evidence'])} evidence items, "
        f"{len(pack['characters'])} characters, "
        f"{len(pack['scenes'])} scenes, {len(pack['endings'])} endings."
    )


if __name__ == "__main__":
    main()
