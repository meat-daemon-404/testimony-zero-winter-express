/* ==========================================================================
   《零号证词：冬夜列车》 · 100% Offline Mystery Visual Novel Engine
   Includes: Bespoke SVG Scene & Multi-Expression Portrait Renderer,
             Evidence Notebook & Cross-Examination UI, localStorage Saves,
             and Offline Procedural WebAudio Synth.
   ========================================================================== */
(() => {
  "use strict";

  const STORAGE_KEYS = {
    AUTO: "ztwe_autosave_v1",
    SLOT_PREFIX: "ztwe_slot_v1_",
    ENDINGS: "ztwe_endings_v1",
    ACHIEVEMENTS: "ztwe_achievements_v1",
    AUDIO: "ztwe_audio_v1",
    VOLUME: "ztwe_volume_v1",
    LANG: "ztwe_lang_v1",
  };

  const ACHIEVEMENT_IDS = [
    "first_contradiction",
    "forensic_sweep",
    "lamp_decoder",
    "flawless_tribunal",
    "bilingual_sleuth",
    "master_archivist",
  ];

  const ZH_UI = {
    pageTitle: "零号证词：冬夜列车 · Testimony Zero",
    titleKicker: "1936 · TRANS-BIRCH EXPRESS · 100% OFFLINE MYSTERY VN",
    titleMain: "零号证词：冬夜列车",
    titleSub: "Testimony Zero · Sealed With A Kiss",
    titleBlurbHtml:
      "暴风雪截断霜河铁桥，0号特等包厢传出苦杏仁气味与反锁死局。<br />在清晨六点宪兵登车之前，拆穿四轮矛盾证词，读懂唇印火漆下的最后约定。",
    btnNewGame: "登车调查 · 开始新局",
    btnContinue: "继续上次卷宗",
    btnTitleLoad: "读取存档",
    btnTitleEndings: "陈列室",
    btnTitleGraph: "BFS 图谱",
    btnTitleHelp: "快捷键 (H)",
    btnAudioTitleOn: "音效：{vol}%",
    btnAudioTitleOff: "音效：静音",
    btnAudioHudOn: "音效 {vol}%",
    btnAudioHudOff: "已静音",
    titleMeta: ["4位嫌疑与线人", "12件可查证物", "4轮法庭质询", "4重分支结局"],
    titleBadgesLabel: "已解锁结局",
    titleAchLabel: "侦探成就",
    credLabel: "信誉",
    credTitle: "推理信誉值：质询出示错误证物将扣除 1 点",
    hudEvidence: "证物",
    hudEvidenceTitle: "证物笔记 (快捷键 E)",
    hudAutoOff: "自动",
    hudAutoOn: "自动中",
    hudAutoTitle: "切换自动播放对话 (快捷键 A)",
    hudLog: "回看",
    hudLogTitle: "卷宗回看 (快捷键 L)",
    hudSave: "存档",
    hudSaveTitle: "存档与读档 (快捷键 S)",
    hudEndings: "陈列",
    hudEndingsTitle: "结局与成就陈列室",
    hudHelp: "帮助",
    hudHelpTitle: "快捷键与离线音效控制 (快捷键 H)",
    hudAudioTitle: "切换静音 (M) · 在帮助 (H) 中调节音量",
    hudHome: "标题",
    hudHomeTitle: "返回标题",
    stmtPrevTitle: "上一句 (←)",
    stmtNextTitle: "下一句 (→)",
    titleScreenAria: "游戏标题画面",
    dialogueBoxAria: "点击继续对话",
    dockFooterAria: "快捷键提示",
    evidenceDrawerAria: "证物笔记",
    logModalAria: "卷宗回看",
    saveModalAria: "存档管理",
    endingsModalAria: "结局与成就陈列室",
    helpModalAria: "快捷键与音效设置",
    closeAria: "关闭",
    clueToastTag: "新证物收录",
    achToastTag: "解锁侦探成就",
    testimonyPill: "霜河对质 · 证词质询",
    btnPress: "追问此句细节",
    btnPresentOpen: "出示证物 · 指证矛盾",
    testimonyShortcutsHtml:
      "快捷键：<kbd>←</kbd>/<kbd>→</kbd> 切换证词 · <kbd>P</kbd> 追问 · <kbd>E</kbd> 证物",
    dockFooterHtml:
      "<span><kbd>Space</kbd> 推进</span><span><kbd>1</kbd>–<kbd>9</kbd> 选择</span><span><kbd>A</kbd> 自动</span><span><kbd>E</kbd> 证物</span><span><kbd>L</kbd> 回看</span><span><kbd>S</kbd> 存档</span><span><kbd>M</kbd> 静音</span><span><kbd>H</kbd> 帮助</span>",
    advanceDialogue: "▾ 点击或按空格继续",
    advanceDialogueAuto: "▸ 自动播放中…（按 A 暂停）",
    advanceOverlay: "▾ 点击返回证词",
    pressOverlayBadge: "追问结果 · 点击返回证词",
    rebuttalOverlayBadge: "指证反驳 · 信誉 -1",
    bannerObjection: "且 慢 ！ 矛 盾 确 凿",
    bannerCredFail: "信 誉 耗 尽",
    lockPrefix: "未解锁：",
    hintContradiction: "\n（提示：这句证词确实有破绽，再核对一下证物笔记的细节。）",
    hintWrongStmt: "\n（提示：这句证词本身或许没有矛盾，试着翻看前后几句证词并点击「追问」。）",
    evidenceDrawerTitle: "证物笔记",
    presentDrawerTitle: "选择证物指证矛盾",
    presentTargetLabel: "正在质询证词：",
    evidenceEmpty: "尚未收录任何证物。",
    evidencePlaceholder: "选择左侧任意证物查看法医与勘验细节。",
    foundAtPrefix: "发现于 ",
    confirmPresentBtn: "出示「{name}」指证此句矛盾",
    logTitle: "卷宗回看",
    logEmpty: "暂无对话记录。",
    saveTitle: "存档与读档",
    autoSaveLabel: "自动存档",
    autoSaveEmpty: "暂无自动存档",
    manualSlotLabel: "卷宗槽位 #{n}",
    manualSlotEmpty: "空白卷宗",
    slotEvidenceCount: "证物 {n}/12",
    btnSaveSlot: "保存",
    btnLoadSlot: "读取",
    btnDelSlot: "清除",
    btnRecoverSlot: "安全修复",
    btnPurgeSlot: "清除损坏槽",
    saveIntegrityOk: "✓ 校验完整 · FNV1a-64 #{hash}",
    saveIntegrityLegacy: "旧版存档（重新保存可写入校验）",
    saveIntegrityCorrupt: "⚠ 校验失败 · 存档损坏",
    saveCorruptDetail: "该本地存档未通过完整性校验（{reason}）。可点击「安全修复」抢救有效进度，或清除损坏槽。",
    saveUnrecoverableDetail: "存档 JSON 结构已损坏（{reason}），请清除该槽位以恢复正常存档。",
    crossLinkTitle: "证物关联检视器（无剧透）",
    crossLinkOrigin: "获取出处",
    crossLinkTribunals: "关联法庭质询场次",
    crossLinkBranches: "关联调查与剧情节点",
    crossLinkContextOnly: "法医与叙事背景证物（请结合其他物证交叉比对）。",
    crossLinkCount: "关联 {n} 处",
    crossLinkNoDirect: "背景佐证",
    crossLinkBranchLabel: "{act} · {scene}",
    endingsTitle: "结局与成就陈列室",
    endingsSecTitle: "案卷结局 ({n}/4)",
    achievementsSecTitle: "侦探成就 ({n}/6)",
    endingUnlocked: "已达成",
    endingLocked: "未解锁",
    endingLockedName: "？？？",
    endingHintPrefix: "线索：",
    btnEndingReplay: "重新登车推理",
    btnEndingGallery: "查看结局陈列",
    btnEndingLoad: "读取节点存档",
    testimonyHistoryTag: "{name}（证词 {idx}/{total}）",
    pressHistorySpeaker: "周明澜（追问）",
    helpModalTitle: "快捷键与离线音效控制",
    helpShortcutsTitle: "键盘快捷键",
    helpAudioTitle: "100% 离线程序合成 WebAudio",
    helpAudioNote: "冬夜铁轨双响、暴风雪风噪、证物落印与法庭木槌均由浏览器实时合成，零外部音频外链。",
    helpVolLabel: "主音量",
    helpMuteBtnOn: "静音 (M)",
    helpMuteBtnOff: "取消静音 (M)",
    helpTestStamp: "试听：证物落印",
    helpTestGavel: "试听：法庭木槌",
    helpTestChime: "试听：线索提示音",
    helpShortcuts: [
      ["Space / Enter", "推进对话或跳过打字机动画"],
      ["1 – 9", "快捷选择当前分支选项"],
      ["← / →", "法庭质询时切换前后证词"],
      ["P", "对当前质询证词发起「追问」"],
      ["A", "开关自动播放对话模式"],
      ["E", "打开或关闭证物笔记抽屉"],
      ["L", "打开或关闭卷宗对话回看"],
      ["S", "打开或关闭本地存档管理"],
      ["M", "快速静音 / 恢复离线合成音效"],
      ["H", "打开或关闭本快捷键与音效面板"],
      ["Esc", "关闭当前打开的抽屉或弹窗"],
    ],
    achievements: {
      first_contradiction: {
        title: "第一道破绽",
        desc: "在沙龙法庭质询中成功出示证物戳穿谎言。",
      },
      forensic_sweep: {
        title: "全车厢勘验",
        desc: "单局集齐全部 12/12 件核心物证。",
      },
      lamp_decoder: {
        title: "灯火显影",
        desc: "在餐车酒精灯上烤出火漆密信中的柠檬汁绝笔。",
      },
      flawless_tribunal: {
        title: "无瑕检控官",
        desc: "保持 5/5 满额信誉达成真结局或隐藏结局。",
      },
      bilingual_sleuth: {
        title: "双语神探",
        desc: "在调查过程中无缝体验中文与英文双语剧本。",
      },
      master_archivist: {
        title: "零号全卷宗",
        desc: "在陈列室集齐全部 4/4 重命运结局。",
      },
    },
    endingHints: {
      true_ending: "收集完整物证链并在最终质询中指认顾长风移交宪兵。",
      hidden_ending: "获得林晚晴信任与船票、在餐车用酒精灯微烤火漆信显影，并集齐全部铁证。",
      partial_ending: "锁定顾长风但物证链尚有缺口，或选择审慎结案。",
      bad_ending: "质询信誉耗尽或错误指控无辜乘客。",
    },
    langToggleLabel: "中 / EN",
    langToggleTitle: "切换中英文 / Switch Language",
  };

  // =========================================================================
  // 1. Offline Procedural WebAudio Engine (v1.2: Volume + Rail Clack + Stamp)
  // =========================================================================
  class SoundEngine {
    constructor() {
      this.enabled = localStorage.getItem(STORAGE_KEYS.AUDIO) !== "off";
      const savedVol = Number(localStorage.getItem(STORAGE_KEYS.VOLUME));
      this.volume = Number.isFinite(savedVol) && savedVol >= 0 && savedVol <= 1 ? savedVol : 0.7;
      this.ctx = null;
      this.ambientRunning = false;
      this.ambientGain = null;
      this.railTimer = null;
      this.lastTypeAt = 0;
    }

    ensureContext() {
      if (!this.enabled || this.volume <= 0) return null;
      if (!this.ctx) {
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return null;
        this.ctx = new AudioCtx();
      }
      if (this.ctx.state === "suspended") {
        this.ctx.resume().catch(() => {});
      }
      return this.ctx;
    }

    setVolume(vol01) {
      const clamped = Math.max(0, Math.min(1, Number(vol01) || 0));
      this.volume = Math.round(clamped * 100) / 100;
      try {
        localStorage.setItem(STORAGE_KEYS.VOLUME, String(this.volume));
      } catch (_) {}
      if (this.ambientGain && this.ctx) {
        this.ambientGain.gain.setTargetAtTime(0.055 * this.volume, this.ctx.currentTime, 0.05);
      }
      if (this.volume > 0 && this.enabled && !this.ambientRunning && !dom.gameScreen.hidden) {
        this.startAmbient();
      }
      return this.volume;
    }

    toggle() {
      this.enabled = !this.enabled;
      localStorage.setItem(STORAGE_KEYS.AUDIO, this.enabled ? "on" : "off");
      if (!this.enabled) {
        this.stopAmbient();
      } else {
        if (this.volume === 0) this.setVolume(0.7);
        this.startAmbient();
        this.play("click");
      }
      return this.enabled;
    }

    startAmbient() {
      if (!this.enabled || this.volume <= 0 || this.ambientRunning) return;
      const ctx = this.ensureContext();
      if (!ctx) return;

      this.ambientRunning = true;
      const master = ctx.createGain();
      master.gain.value = 0.055 * this.volume;
      master.connect(ctx.destination);
      this.ambientGain = master;

      // Soft filtered winter blizzard wind with slow gust LFO
      const bufferSize = ctx.sampleRate * 2;
      const noiseBuf = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
      const out = noiseBuf.getChannelData(0);
      let last = 0;
      for (let i = 0; i < bufferSize; i++) {
        const white = Math.random() * 2 - 1;
        out[i] = (last + 0.028 * white) / 1.028;
        last = out[i];
      }
      const noise = ctx.createBufferSource();
      noise.buffer = noiseBuf;
      noise.loop = true;

      const filter = ctx.createBiquadFilter();
      filter.type = "bandpass";
      filter.frequency.value = 320;
      filter.Q.value = 1.7;

      const lfo = ctx.createOscillator();
      const lfoGain = ctx.createGain();
      lfo.frequency.value = 0.14;
      lfoGain.gain.value = 90;
      lfo.connect(lfoGain);
      lfoGain.connect(filter.frequency);
      lfo.start();
      this.windLfo = lfo;

      const windGain = ctx.createGain();
      windGain.gain.value = 0.52;

      noise.connect(filter);
      filter.connect(windGain);
      windGain.connect(master);
      noise.start();
      this.windSource = noise;

      // Authentic winter sleeper rail double-clack (ka-chunk ... ka-chunk)
      const railPulse = () => {
        if (!this.enabled || !this.ctx || !this.ambientGain || this.volume <= 0) return;
        const now = this.ctx.currentTime;
        const hits = [
          { off: 0.0, f0: 72, f1: 32, clickF: 1120, amp: 0.34 },
          { off: 0.17, f0: 58, f1: 28, clickF: 940, amp: 0.28 },
          { off: 0.72, f0: 66, f1: 30, clickF: 1040, amp: 0.26 },
          { off: 0.89, f0: 52, f1: 26, clickF: 880, amp: 0.22 },
        ];
        hits.forEach((h) => {
          const osc = this.ctx.createOscillator();
          const g = this.ctx.createGain();
          osc.type = "triangle";
          osc.frequency.setValueAtTime(h.f0, now + h.off);
          osc.frequency.exponentialRampToValueAtTime(h.f1, now + h.off + 0.085);
          g.gain.setValueAtTime(0.001, now + h.off);
          g.gain.linearRampToValueAtTime(h.amp, now + h.off + 0.012);
          g.gain.exponentialRampToValueAtTime(0.001, now + h.off + 0.105);
          osc.connect(g);
          g.connect(this.ambientGain);
          osc.start(now + h.off);
          osc.stop(now + h.off + 0.115);

          // Metallic wheel-joint tick
          const click = this.ctx.createOscillator();
          const cg = this.ctx.createGain();
          click.type = "square";
          click.frequency.setValueAtTime(h.clickF, now + h.off);
          click.frequency.exponentialRampToValueAtTime(240, now + h.off + 0.024);
          cg.gain.setValueAtTime(0.001, now + h.off);
          cg.gain.linearRampToValueAtTime(h.amp * 0.16, now + h.off + 0.004);
          cg.gain.exponentialRampToValueAtTime(0.001, now + h.off + 0.028);
          click.connect(cg);
          cg.connect(this.ambientGain);
          click.start(now + h.off);
          click.stop(now + h.off + 0.032);
        });
      };
      this.railTimer = window.setInterval(railPulse, 2600);
    }

    stopAmbient() {
      this.ambientRunning = false;
      if (this.railTimer) {
        clearInterval(this.railTimer);
        this.railTimer = null;
      }
      if (this.windSource) {
        try { this.windSource.stop(); } catch (_) {}
        this.windSource = null;
      }
      if (this.windLfo) {
        try { this.windLfo.stop(); } catch (_) {}
        this.windLfo = null;
      }
      if (this.ambientGain) {
        try { this.ambientGain.disconnect(); } catch (_) {}
        this.ambientGain = null;
      }
    }

    playTypeTick() {
      if (!this.enabled || this.volume <= 0) return;
      const nowMs = performance.now();
      if (nowMs - this.lastTypeAt < 48) return;
      this.lastTypeAt = nowMs;
      const ctx = this.ensureContext();
      if (!ctx) return;

      const t = ctx.currentTime;
      const osc = ctx.createOscillator();
      const g = ctx.createGain();
      osc.type = "sine";
      osc.frequency.setValueAtTime(520 + Math.random() * 90, t);
      osc.frequency.exponentialRampToValueAtTime(190, t + 0.025);
      g.gain.setValueAtTime(0.02 * this.volume, t);
      g.gain.exponentialRampToValueAtTime(0.0005, t + 0.026);
      osc.connect(g);
      g.connect(ctx.destination);
      osc.start(t);
      osc.stop(t + 0.03);
    }

    play(name) {
      if (!this.enabled || this.volume <= 0) return;
      const ctx = this.ensureContext();
      if (!ctx) return;
      const t = ctx.currentTime;
      const vScale = this.volume;

      const tone = (freq, dur, type = "sine", vol = 0.08, delay = 0, slideTo = null) => {
        const osc = ctx.createOscillator();
        const g = ctx.createGain();
        osc.type = type;
        osc.frequency.setValueAtTime(freq, t + delay);
        if (slideTo) {
          osc.frequency.exponentialRampToValueAtTime(slideTo, t + delay + dur);
        }
        g.gain.setValueAtTime(0.0008, t + delay);
        g.gain.linearRampToValueAtTime(Math.max(0.001, vol * vScale), t + delay + 0.012);
        g.gain.exponentialRampToValueAtTime(0.0008, t + delay + dur);
        osc.connect(g);
        g.connect(ctx.destination);
        osc.start(t + delay);
        osc.stop(t + delay + dur + 0.02);
      };

      switch (name) {
        case "click":
          tone(420, 0.05, "triangle", 0.045, 0, 260);
          break;
        case "evidence_stamp":
          // Crisp mahogany forensic stamp thud + brass lock chime
          tone(138, 0.09, "triangle", 0.13, 0, 52);
          tone(310, 0.04, "square", 0.035, 0.005, 110);
          tone(740, 0.24, "sine", 0.055, 0.055);
          tone(1108.73, 0.3, "triangle", 0.045, 0.11);
          break;
        case "clue_found":
          tone(140, 0.08, "triangle", 0.09, 0, 58);
          tone(587.33, 0.24, "sine", 0.075, 0.03);
          tone(880, 0.38, "triangle", 0.07, 0.12);
          break;
        case "wax_seal":
          tone(329.63, 0.38, "sine", 0.06, 0);
          tone(493.88, 0.45, "sine", 0.055, 0.11);
          tone(659.25, 0.55, "triangle", 0.045, 0.22);
          break;
        case "objection":
          tone(146.83, 0.42, "sawtooth", 0.09, 0, 98);
          tone(440, 0.26, "triangle", 0.085, 0.02);
          tone(587.33, 0.48, "triangle", 0.095, 0.09);
          break;
        case "gavel":
          tone(145, 0.11, "triangle", 0.12, 0, 58);
          tone(132, 0.14, "triangle", 0.11, 0.16, 54);
          break;
        case "knock":
          tone(125, 0.08, "triangle", 0.09, 0, 75);
          tone(122, 0.08, "triangle", 0.085, 0.15, 72);
          tone(120, 0.09, "triangle", 0.085, 0.31, 70);
          break;
        case "door_creak":
          tone(210, 0.45, "sawtooth", 0.028, 0, 148);
          break;
        case "train_whistle":
          tone(311.13, 0.95, "triangle", 0.055, 0, 293.66);
          tone(466.16, 0.95, "sine", 0.04, 0.03, 440);
          break;
        case "scene_shift":
          tone(261.63, 0.35, "sine", 0.045, 0);
          tone(329.63, 0.42, "sine", 0.04, 0.12);
          break;
        case "wrong":
          tone(185, 0.22, "sawtooth", 0.075, 0, 130);
          tone(155, 0.28, "sawtooth", 0.07, 0.14, 110);
          break;
        case "ending_clear":
          [392, 493.88, 587.33, 783.99].forEach((f, i) =>
            tone(f, 0.7, "triangle", 0.065, i * 0.14)
          );
          break;
        case "ending_melancholy":
          [392, 349.23, 329.63, 293.66].forEach((f, i) =>
            tone(f, 0.65, "sine", 0.06, i * 0.18)
          );
          break;
        case "ending_bad":
          [220, 207.65, 174.61, 146.83].forEach((f, i) =>
            tone(f, 0.55, "sawtooth", 0.05, i * 0.16)
          );
          break;
        default:
          tone(380, 0.06, "sine", 0.035);
      }
    }
  }

  // =========================================================================
  // 2. Bespoke Inline SVG Scenes (8 Nocturnal Winter-Express Environments)
  // =========================================================================
  function renderSceneSVG(sceneKey) {
    switch (sceneKey) {
      case "snow_exterior":
        return `
        <svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="skyStorm" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#070c14"/>
              <stop offset="55%" stop-color="#142235"/>
              <stop offset="100%" stop-color="#1c2c3f"/>
            </linearGradient>
            <radialGradient id="moonGlow" cx="76%" cy="22%" r="28%">
              <stop offset="0%" stop-color="#d7e4f2" stop-opacity="0.34"/>
              <stop offset="100%" stop-color="#142235" stop-opacity="0"/>
            </radialGradient>
            <linearGradient id="warmWin" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#ffcf7d"/>
              <stop offset="100%" stop-color="#c97d28"/>
            </linearGradient>
          </defs>
          <rect width="1200" height="600" fill="url(#skyStorm)"/>
          <rect width="1200" height="600" fill="url(#moonGlow)"/>
          <circle cx="910" cy="128" r="28" fill="#dfe8f2" opacity="0.62"/>
          <!-- Distant snowy mountain silhouettes -->
          <polygon points="0,420 170,250 360,360 540,210 770,350 990,235 1200,340 1200,600 0,600" fill="#0d1624"/>
          <polygon points="0,445 240,330 470,415 710,305 930,410 1200,355 1200,600 0,600" fill="#09101a"/>
          <!-- Frozen river valley -->
          <rect x="0" y="455" width="1200" height="145" fill="#101b29"/>
          <path d="M120 480 Q460 510 780 485 T1180 515" stroke="#5c7996" stroke-width="2" fill="none" opacity="0.4"/>
          <!-- Iron railway bridge -->
          <rect x="0" y="388" width="1200" height="14" fill="#06090f"/>
          <g stroke="#1c293a" stroke-width="5" fill="none">
            <path d="M0 392 L70 315 L140 392 L210 315 L280 392 L350 315 L420 392 L490 315 L560 392 L630 315 L700 392 L770 315 L840 392 L910 315 L980 392 L1050 315 L1120 392 L1200 315"/>
            <line x1="0" y1="315" x2="1200" y2="315" stroke-width="4"/>
          </g>
          <g fill="#070b12">
            <rect x="130" y="402" width="26" height="198"/>
            <rect x="550" y="402" width="28" height="198"/>
            <rect x="970" y="402" width="26" height="198"/>
          </g>
          <!-- Trans-Birch Express silhouette -->
          <g transform="translate(150, 326)">
            <!-- Steam plume -->
            <ellipse cx="95" cy="-28" rx="75" ry="22" fill="#8ca3ba" opacity="0.22"/>
            <ellipse cx="185" cy="-42" rx="95" ry="26" fill="#8ca3ba" opacity="0.16"/>
            <!-- Locomotive -->
            <rect x="30" y="16" width="150" height="44" rx="4" fill="#0c1018" stroke="#36465c" stroke-width="1.5"/>
            <rect x="52" y="2" width="18" height="20" fill="#0c1018"/>
            <polygon points="30,60 6,60 30,42" fill="#0c1018"/>
            <!-- Headlight beam -->
            <polygon points="30,28 -150,-25 -150,82" fill="#f7ca7b" opacity="0.16"/>
            <circle cx="30" cy="28" r="5" fill="#ffe2a4"/>
            <!-- Carriages -->
            <rect x="192" y="14" width="220" height="46" rx="3" fill="#10151f" stroke="#473c2e" stroke-width="1.5"/>
            <rect x="424" y="14" width="220" height="46" rx="3" fill="#10151f" stroke="#473c2e" stroke-width="1.5"/>
            <rect x="656" y="14" width="220" height="46" rx="3" fill="#10151f" stroke="#473c2e" stroke-width="1.5"/>
            <!-- Warm amber carriage windows -->
            <g fill="url(#warmWin)" opacity="0.9">
              <rect x="210" y="26" width="26" height="16" rx="2"/>
              <rect x="248" y="26" width="26" height="16" rx="2"/>
              <rect x="286" y="26" width="26" height="16" rx="2"/>
              <rect x="324" y="26" width="26" height="16" rx="2"/>
              <rect x="362" y="26" width="26" height="16" rx="2"/>
              <!-- Cabin 0 spotlighted -->
              <rect x="444" y="26" width="32" height="16" rx="2" fill="#ffd98a"/>
              <rect x="492" y="26" width="26" height="16" rx="2" opacity="0.35"/>
              <rect x="530" y="26" width="26" height="16" rx="2"/>
              <rect x="568" y="26" width="26" height="16" rx="2"/>
              <rect x="606" y="26" width="26" height="16" rx="2"/>
              <rect x="676" y="26" width="26" height="16" rx="2"/>
              <rect x="714" y="26" width="26" height="16" rx="2"/>
              <rect x="752" y="26" width="26" height="16" rx="2" opacity="0.4"/>
              <rect x="790" y="26" width="26" height="16" rx="2"/>
            </g>
          </g>
        </svg>`;

      case "cabin_zero":
        return `
        <svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="mahogany" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#1f1411"/>
              <stop offset="100%" stop-color="#120c0b"/>
            </linearGradient>
            <radialGradient id="lampCone" cx="68%" cy="46%" r="48%">
              <stop offset="0%" stop-color="#f5b858" stop-opacity="0.36"/>
              <stop offset="55%" stop-color="#b57024" stop-opacity="0.12"/>
              <stop offset="100%" stop-color="#120c0b" stop-opacity="0"/>
            </radialGradient>
            <linearGradient id="frostWin" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#17283e"/>
              <stop offset="100%" stop-color="#2c445f"/>
            </linearGradient>
          </defs>
          <rect width="1200" height="600" fill="url(#mahogany)"/>
          <!-- Wood wainscot panels -->
          <g stroke="#3d271c" stroke-width="2" fill="none" opacity="0.55">
            <rect x="36" y="40" width="210" height="500"/>
            <rect x="954" y="40" width="210" height="500"/>
            <line x1="0" y1="365" x2="1200" y2="365" stroke="#5c3c27" stroke-width="3"/>
          </g>
          <!-- Arched Frosted Compartment Window -->
          <rect x="320" y="62" width="560" height="270" rx="16" fill="url(#frostWin)" stroke="#8c6438" stroke-width="6"/>
          <line x1="600" y1="62" x2="600" y2="332" stroke="#5d4125" stroke-width="6"/>
          <line x1="320" y1="196" x2="880" y2="196" stroke="#5d4125" stroke-width="4"/>
          <!-- Window snow & frost corners -->
          <path d="M325 327 Q420 295 510 327 Z" fill="#b7cde3" opacity="0.28"/>
          <path d="M680 327 Q780 288 875 327 Z" fill="#b7cde3" opacity="0.3"/>
          <!-- Crimson velvet drapes -->
          <path d="M292 50 Q355 150 325 346 L282 346 Z" fill="#4f151d"/>
          <path d="M908 50 Q845 150 875 346 L918 346 Z" fill="#4f151d"/>
          <!-- Compartment Door & Brass Bolt on Left -->
          <rect x="64" y="88" width="160" height="440" fill="#281813" stroke="#7d5932" stroke-width="3"/>
          <rect x="176" y="294" width="38" height="12" rx="3" fill="#c99345"/>
          <circle cx="195" cy="300" r="3" fill="#f7d38c"/>
          <!-- Desk & Crime Scene Silhouette -->
          <rect x="260" y="420" width="680" height="180" fill="#1a110d" stroke="#5c3d24" stroke-width="3"/>
          <!-- Brass Lamp -->
          <ellipse cx="815" cy="422" rx="34" ry="8" fill="#8f6632"/>
          <rect x="811" y="346" width="8" height="74" fill="#b98640"/>
          <path d="M776 346 L854 346 L838 308 L792 308 Z" fill="#e6a64c" stroke="#f7d694" stroke-width="2"/>
          <!-- Tea cup, pocket watch, wax sealed letter -->
          <rect x="440" y="438" width="44" height="30" rx="6" fill="#d9d1c5"/>
          <circle cx="545" cy="458" r="16" fill="#d69a3d" stroke="#fce2a6" stroke-width="2"/>
          <rect x="620" y="446" width="84" height="48" rx="3" fill="#e8dcc6" transform="rotate(-6 660 470)"/>
          <circle cx="662" cy="470" r="9" fill="#9c222e"/>
          <rect width="1200" height="600" fill="url(#lampCone)"/>
        </svg>`;

      case "corridor":
        return `
        <svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="corrBg" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0%" stop-color="#140e0c"/>
              <stop offset="50%" stop-color="#1c1512"/>
              <stop offset="100%" stop-color="#0d141f"/>
            </linearGradient>
            <radialGradient id="sconce1" cx="27%" cy="32%" r="22%">
              <stop offset="0%" stop-color="#f2b757" stop-opacity="0.45"/>
              <stop offset="100%" stop-color="#f2b757" stop-opacity="0"/>
            </radialGradient>
            <radialGradient id="sconce2" cx="72%" cy="36%" r="20%">
              <stop offset="0%" stop-color="#f2b757" stop-opacity="0.38"/>
              <stop offset="100%" stop-color="#f2b757" stop-opacity="0"/>
            </radialGradient>
          </defs>
          <rect width="1200" height="600" fill="url(#corrBg)"/>
          <!-- Perspective corridor walls -->
          <polygon points="0,0 480,145 480,455 0,600" fill="#231612" stroke="#4d3422" stroke-width="2"/>
          <polygon points="1200,0 720,145 720,455 1200,600" fill="#131c29" stroke="#36475c" stroke-width="2"/>
          <rect x="480" y="145" width="240" height="310" fill="#0d1118" stroke="#5c422a" stroke-width="2"/>
          <!-- Carpet runner -->
          <polygon points="190,600 500,455 700,455 1010,600" fill="#47171f"/>
          <polygon points="245,600 515,455 685,455 955,600" fill="none" stroke="#c99345" stroke-width="2" opacity="0.5"/>
          <!-- Compartment Doors on left -->
          <polygon points="60,80 230,132 230,528 60,575" fill="#2c1b15" stroke="#855e36" stroke-width="3"/>
          <text x="145" y="240" fill="#e5b870" font-size="36" font-family="Georgia, serif" text-anchor="middle">0</text>
          <polygon points="285,148 415,182 415,472 285,508" fill="#241611" stroke="#6b4a2b" stroke-width="2"/>
          <text x="350" y="268" fill="#b88c4d" font-size="24" font-family="Georgia, serif" text-anchor="middle">1</text>
          <!-- Tall Frost Windows on right -->
          <polygon points="820,138 1130,62 1130,360 820,348" fill="#1b2f47" stroke="#63482d" stroke-width="5"/>
          <line x1="975" y1="100" x2="975" y2="354" stroke="#523b25" stroke-width="5"/>
          <!-- Brass wall sconces -->
          <circle cx="320" cy="195" r="10" fill="#ffd98c"/>
          <circle cx="865" cy="215" r="9" fill="#ffd98c"/>
          <rect width="1200" height="600" fill="url(#sconce1)"/>
          <rect width="1200" height="600" fill="url(#sconce2)"/>
        </svg>`;

      case "dining_car":
        return `
        <svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="dineBg" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#19110e"/>
              <stop offset="100%" stop-color="#0f0b0a"/>
            </linearGradient>
            <radialGradient id="hearthGlow" cx="50%" cy="62%" r="48%">
              <stop offset="0%" stop-color="#f08f3c" stop-opacity="0.45"/>
              <stop offset="60%" stop-color="#b3491b" stop-opacity="0.14"/>
              <stop offset="100%" stop-color="#0f0b0a" stop-opacity="0"/>
            </radialGradient>
          </defs>
          <rect width="1200" height="600" fill="url(#dineBg)"/>
          <!-- Side winter windows -->
          <rect x="70" y="75" width="280" height="220" rx="12" fill="#182a3e" stroke="#855f35" stroke-width="5"/>
          <rect x="850" y="75" width="280" height="220" rx="12" fill="#182a3e" stroke="#855f35" stroke-width="5"/>
          <!-- Central Copper Hearth / Stove -->
          <rect x="465" y="120" width="270" height="310" rx="18" fill="#2a1a15" stroke="#a66f38" stroke-width="4"/>
          <path d="M535 390 L535 280 Q600 225 665 280 L665 390 Z" fill="#140907" stroke="#c98944" stroke-width="3"/>
          <!-- Hearth Embers -->
          <ellipse cx="600" cy="368" rx="48" ry="18" fill="#e65f22" opacity="0.85"/>
          <path d="M578 365 Q595 315 605 352 Q616 322 628 365 Z" fill="#ffc46b" opacity="0.9"/>
          <!-- Foreground Linen Dining Table & Alcohol Lamp -->
          <polygon points="160,465 1040,465 1140,600 60,600" fill="#231c1a" stroke="#7d5932" stroke-width="3"/>
          <polygon points="240,465 960,465 1015,545 185,545" fill="#d9cebc" opacity="0.14"/>
          <!-- Brass Alcohol Lamp -->
          <rect x="655" y="458" width="38" height="24" rx="6" fill="#c79144"/>
          <path d="M674 456 Q682 436 674 426 Q666 436 674 456 Z" fill="#82c4ff" opacity="0.85"/>
          <path d="M674 452 Q678 440 674 434 Q670 440 674 452 Z" fill="#fff0ba"/>
          <rect width="1200" height="600" fill="url(#hearthGlow)"/>
        </svg>`;

      case "conductor_office":
        return `
        <svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <radialGradient id="greenLamp" cx="56%" cy="54%" r="42%">
              <stop offset="0%" stop-color="#58b88a" stop-opacity="0.32"/>
              <stop offset="55%" stop-color="#2e6b54" stop-opacity="0.12"/>
              <stop offset="100%" stop-color="#0d1318" stop-opacity="0"/>
            </radialGradient>
          </defs>
          <rect width="1200" height="600" fill="#121820"/>
          <!-- Dispatch board -->
          <rect x="110" y="65" width="420" height="260" fill="#19212c" stroke="#6c5234" stroke-width="4"/>
          <g stroke="#8c9fb5" stroke-width="2" opacity="0.35">
            <line x1="140" y1="115" x2="500" y2="115"/>
            <line x1="140" y1="155" x2="500" y2="155"/>
            <line x1="140" y1="195" x2="500" y2="195"/>
            <line x1="140" y1="235" x2="500" y2="235"/>
            <line x1="140" y1="275" x2="500" y2="275"/>
          </g>
          <!-- Brass Station Wall Clock -->
          <circle cx="885" cy="175" r="78" fill="#efe6d5" stroke="#b98640" stroke-width="10"/>
          <circle cx="885" cy="175" r="64" fill="none" stroke="#36281a" stroke-width="1.5"/>
          <line x1="885" y1="175" x2="885" y2="128" stroke="#1d1814" stroke-width="5" stroke-linecap="round"/>
          <line x1="885" y1="175" x2="925" y2="165" stroke="#8f202c" stroke-width="3" stroke-linecap="round"/>
          <!-- Desk, Logbook & Banker's Lamp -->
          <rect x="180" y="425" width="840" height="175" fill="#1e1510" stroke="#755330" stroke-width="3"/>
          <rect x="420" y="446" width="210" height="105" rx="4" fill="#d9ccb4" stroke="#6e4b2b" stroke-width="3"/>
          <line x1="525" y1="446" x2="525" y2="551" stroke="#6e4b2b" stroke-width="2"/>
          <!-- Green banker lamp -->
          <rect x="748" y="360" width="8" height="72" fill="#c79546"/>
          <ellipse cx="752" cy="432" rx="34" ry="8" fill="#8f6632"/>
          <path d="M708 360 Q752 320 796 360 Z" fill="#2c7d5c" stroke="#c99b52" stroke-width="2"/>
          <rect width="1200" height="600" fill="url(#greenLamp)"/>
        </svg>`;

      case "luggage_car":
        return `
        <svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="cargoBg" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#0b121c"/>
              <stop offset="100%" stop-color="#141e2b"/>
            </linearGradient>
            <linearGradient id="shaft" x1="0" y1="0" x2="0.4" y2="1">
              <stop offset="0%" stop-color="#9cc0e0" stop-opacity="0.24"/>
              <stop offset="100%" stop-color="#9cc0e0" stop-opacity="0"/>
            </linearGradient>
          </defs>
          <rect width="1200" height="600" fill="url(#cargoBg)"/>
          <!-- Steel roof ribs -->
          <g stroke="#243447" stroke-width="6">
            <line x1="160" y1="0" x2="160" y2="600"/>
            <line x1="480" y1="0" x2="480" y2="600"/>
            <line x1="800" y1="0" x2="800" y2="600"/>
            <line x1="1040" y1="0" x2="1040" y2="600"/>
          </g>
          <!-- High frosted freight window & cold moonbeam -->
          <rect x="740" y="52" width="220" height="66" fill="#2c4560" stroke="#4f6b87" stroke-width="4"/>
          <polygon points="740,118 960,118 690,600 320,600" fill="url(#shaft)"/>
          <!-- Stacked antique wooden crates & repair trunk -->
          <g fill="#221914" stroke="#5e432c" stroke-width="3">
            <rect x="85" y="290" width="240" height="230"/>
            <line x1="85" y1="290" x2="325" y2="520" stroke-opacity="0.4"/>
            <rect x="130" y="180" width="150" height="110"/>
            <rect x="860" y="310" width="250" height="210"/>
            <rect x="520" y="385" width="210" height="125" fill="#2b1e16" stroke="#a67943"/>
            <rect x="595" y="385" width="60" height="16" fill="#c99345"/>
          </g>
        </svg>`;

      case "salon_court":
        return `
        <svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="courtBg" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#171014"/>
              <stop offset="100%" stop-color="#0d0e16"/>
            </linearGradient>
            <radialGradient id="spotCenter" cx="50%" cy="32%" r="55%">
              <stop offset="0%" stop-color="#f2ba63" stop-opacity="0.34"/>
              <stop offset="60%" stop-color="#872430" stop-opacity="0.14"/>
              <stop offset="100%" stop-color="#0d0e16" stop-opacity="0"/>
            </radialGradient>
          </defs>
          <rect width="1200" height="600" fill="url(#courtBg)"/>
          <!-- Tall mahogany columns & crimson drapery -->
          <rect x="40" y="0" width="68" height="600" fill="#241514" stroke="#6b4a2b" stroke-width="2"/>
          <rect x="1092" y="0" width="68" height="600" fill="#241514" stroke="#6b4a2b" stroke-width="2"/>
          <rect x="170" y="70" width="860" height="275" rx="8" fill="#172436" stroke="#996d3a" stroke-width="5"/>
          <path d="M170 70 Q260 175 215 345 L170 345 Z" fill="#5e1620"/>
          <path d="M1030 70 Q940 175 985 345 L1030 345 Z" fill="#5e1620"/>
          <!-- Chandelier -->
          <line x1="600" y1="0" x2="600" y2="95" stroke="#c99345" stroke-width="4"/>
          <path d="M510 105 Q600 135 690 105" fill="none" stroke="#c99345" stroke-width="4"/>
          <circle cx="510" cy="96" r="10" fill="#ffe09c"/>
          <circle cx="600" cy="112" r="12" fill="#ffe09c"/>
          <circle cx="690" cy="96" r="10" fill="#ffe09c"/>
          <!-- Salon Conference Table -->
          <polygon points="150,455 1050,455 1130,600 70,600" fill="#241414" stroke="#9c6f3b" stroke-width="3"/>
          <polygon points="260,455 940,455 980,520 220,520" fill="#6b1a24" opacity="0.65"/>
          <rect width="1200" height="600" fill="url(#spotCenter)"/>
        </svg>`;

      case "dawn_station":
      default:
        return `
        <svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="dawnSky" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#192942"/>
              <stop offset="52%" stop-color="#5c5368"/>
              <stop offset="82%" stop-color="#c9885b"/>
              <stop offset="100%" stop-color="#f0c387"/>
            </linearGradient>
          </defs>
          <rect width="1200" height="600" fill="url(#dawnSky)"/>
          <circle cx="620" cy="365" r="76" fill="#ffe5b2" opacity="0.72"/>
          <polygon points="0,415 240,320 510,390 830,305 1200,375 1200,600 0,600" fill="#232c3d" opacity="0.82"/>
          <!-- Station canopy & iron arches -->
          <rect x="0" y="420" width="1200" height="180" fill="#181f2b"/>
          <path d="M0 130 Q300 40 600 130 T1200 130" fill="none" stroke="#1b2230" stroke-width="14"/>
          <rect x="190" y="100" width="18" height="360" fill="#141a24"/>
          <rect x="990" y="100" width="18" height="360" fill="#141a24"/>
          <circle cx="240" cy="185" r="14" fill="#ffe1a3"/>
          <circle cx="960" cy="185" r="14" fill="#ffe1a3"/>
        </svg>`;
    }
  }

  // =========================================================================
  // 3. Bespoke Multi-Expression Inline SVG Character Portraits (4 x 4 = 16)
  //    Layered ink-and-amber storybook shading + warm kerosene rim-light
  // =========================================================================
  function renderPortraitSVG(charId, expr = "calm") {
    const faceBase = (skin, shadow, rim = "#f5c57d") => `
      <defs>
        <radialGradient id="skin_${charId}" cx="44%" cy="38%" r="64%">
          <stop offset="0%" stop-color="${skin}"/>
          <stop offset="76%" stop-color="${skin}"/>
          <stop offset="100%" stop-color="${shadow}"/>
        </radialGradient>
        <linearGradient id="rim_${charId}" x1="0" y1="0" x2="1" y2="0.2">
          <stop offset="0%" stop-color="#7ca6cf" stop-opacity="0.32"/>
          <stop offset="55%" stop-color="#000" stop-opacity="0"/>
          <stop offset="100%" stop-color="${rim}" stop-opacity="0.46"/>
        </linearGradient>
      </defs>
      <!-- Subtle ears -->
      <ellipse cx="111" cy="152" rx="6" ry="11" fill="${shadow}"/>
      <ellipse cx="209" cy="152" rx="6" ry="11" fill="${skin}"/>
      <!-- Sculpted face with soft jawline shading -->
      <path d="M112 138 C112 102 132 88 160 88 C188 88 208 102 208 138 C208 176 188 206 160 208 C132 206 112 176 112 138 Z" fill="url(#skin_${charId})"/>
      <path d="M114 158 Q160 214 206 158 Q194 200 160 208 Q126 200 114 158 Z" fill="${shadow}" opacity="0.26"/>
      <path d="M112 138 C112 102 132 88 160 88 C188 88 208 102 208 138 C208 176 188 206 160 208 C132 206 112 176 112 138 Z" fill="url(#rim_${charId})"/>
    `;

    if (charId === "wanqing") {
      // 林晚晴: 1936 opera soprano, emerald velvet fur collar, pearl hairpin, crimson lips
      const brows = {
        calm: `<path d="M128 128 Q140 122 152 127 M168 127 Q180 122 192 128" stroke="#1f1418" stroke-width="2.5" fill="none" stroke-linecap="round"/>`,
        tense: `<path d="M128 125 L153 131 M167 131 L192 125" stroke="#1f1418" stroke-width="2.8" fill="none" stroke-linecap="round"/>`,
        shocked: `<path d="M127 121 Q140 114 152 122 M168 122 Q180 114 193 121" stroke="#1f1418" stroke-width="2.6" fill="none" stroke-linecap="round"/>`,
        soft: `<path d="M128 130 Q141 124 152 126 M168 126 Q179 124 192 130" stroke="#1f1418" stroke-width="2.3" fill="none" stroke-linecap="round"/>`,
      }[expr] || "";

      const eyes =
        expr === "shocked"
          ? `<ellipse cx="141" cy="142" rx="8.5" ry="6.8" fill="#fbf7f2" stroke="#1d1419" stroke-width="1.6"/>
             <circle cx="141" cy="142" r="4.3" fill="#21151b"/><circle cx="142.8" cy="140.2" r="1.4" fill="#fff"/>
             <ellipse cx="179" cy="142" rx="8.5" ry="6.8" fill="#fbf7f2" stroke="#1d1419" stroke-width="1.6"/>
             <circle cx="179" cy="142" r="4.3" fill="#21151b"/><circle cx="180.8" cy="140.2" r="1.4" fill="#fff"/>`
          : `<path d="M129 142 Q141 134 152 142 Q141 148 129 142 Z" fill="#fbf7f2"/>
             <path d="M128 142 Q141 133 153 141" stroke="#191016" stroke-width="2.4" fill="none" stroke-linecap="round"/>
             <circle cx="141" cy="142" r="4.6" fill="#21151b"/><circle cx="142.6" cy="140.4" r="1.5" fill="#fff"/>
             <path d="M168 142 Q179 134 191 142 Q179 148 168 142 Z" fill="#fbf7f2"/>
             <path d="M167 141 Q179 133 192 142" stroke="#191016" stroke-width="2.4" fill="none" stroke-linecap="round"/>
             <circle cx="179" cy="142" r="4.6" fill="#21151b"/><circle cx="180.6" cy="140.4" r="1.5" fill="#fff"/>`;

      const tear =
        expr === "soft"
          ? `<path d="M185 150 Q188 159 184 163 Q180 159 185 150 Z" fill="#c7e2f7" opacity="0.9"/>`
          : "";

      const mouth = {
        calm: `<path d="M147 175 Q154 171 160 173 Q166 171 173 175 Q160 182 147 175 Z" fill="#a82636"/>`,
        tense: `<path d="M148 176 Q160 173 172 176" stroke="#9e2030" stroke-width="3.2" fill="none" stroke-linecap="round"/>`,
        shocked: `<ellipse cx="160" cy="177" rx="7" ry="6" fill="#781722" stroke="#be3444" stroke-width="1.6"/>`,
        soft: `<path d="M146 173 Q160 184 174 173 Q160 179 146 173 Z" fill="#b82e3f"/>`,
      }[expr] || "";

      return `
      <svg viewBox="0 0 320 380" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="wqCoat" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#112b26"/>
            <stop offset="55%" stop-color="#1d4941"/>
            <stop offset="100%" stop-color="#285b4f"/>
          </linearGradient>
          <linearGradient id="wqFur" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0%" stop-color="#231a19"/>
            <stop offset="50%" stop-color="#423330"/>
            <stop offset="100%" stop-color="#5c463d"/>
          </linearGradient>
        </defs>
        <!-- Back Marcel-wave hair -->
        <path d="M94 142 C90 88 124 60 160 60 C196 60 230 88 226 142 C228 192 219 228 202 246 L118 246 C101 228 92 192 94 142 Z" fill="#161118"/>
        <!-- Emerald velvet coat with tailored seam & warm rim -->
        <path d="M44 380 L76 264 Q160 226 244 264 L276 380 Z" fill="url(#wqCoat)" stroke="#3e786a" stroke-width="1.8"/>
        <path d="M122 280 L132 380 M198 280 L188 380" stroke="#0d211d" stroke-width="2.5" opacity="0.65"/>
        <path d="M244 264 L274 380" stroke="#f0c078" stroke-width="2" stroke-opacity="0.32"/>
        <!-- Fur stole -->
        <path d="M78 264 Q160 302 242 264 Q226 232 160 238 Q94 232 78 264 Z" fill="url(#wqFur)" stroke="#6e574d" stroke-width="1.5"/>
        <!-- Neck & Pearl Necklace -->
        <rect x="145" y="196" width="30" height="44" rx="8" fill="#e8cbb9"/>
        <path d="M145 204 Q160 220 175 204" fill="#c79e89" opacity="0.45"/>
        <path d="M132 238 Q160 258 188 238" fill="none" stroke="#f7f1e6" stroke-width="4.2" stroke-dasharray="1 7" stroke-linecap="round"/>
        ${faceBase("#f5dfd2", "#c89c87")}
        <!-- Subtle cheek rouge -->
        <ellipse cx="131" cy="158" rx="9" ry="5" fill="#d9757e" opacity="0.18"/>
        <ellipse cx="189" cy="158" rx="9" ry="5" fill="#d9757e" opacity="0.18"/>
        <!-- Pearl drop earrings -->
        <circle cx="109" cy="166" r="4.8" fill="#fbf5e8" stroke="#c9b497" stroke-width="0.8"/>
        <circle cx="211" cy="166" r="4.8" fill="#fbf5e8" stroke="#c9b497" stroke-width="0.8"/>
        <!-- Marcel-wave front hair + camellia brass hairpin -->
        <path d="M106 136 C110 84 154 68 200 85 C215 96 220 124 212 144 C202 114 184 102 162 104 C136 106 120 124 106 136 Z" fill="#1d1621"/>
        <path d="M130 92 Q164 82 194 96" stroke="#4a3d52" stroke-width="2" fill="none" opacity="0.55"/>
        <circle cx="204" cy="108" r="7" fill="#d99b43" stroke="#f5d493" stroke-width="1"/>
        <circle cx="204" cy="108" r="3.2" fill="#fbf5e8"/>
        ${brows}
        ${eyes}
        ${tear}
        <path d="M160 147 L157 161 L162 162" stroke="#c49782" stroke-width="1.6" fill="none"/>
        ${mouth}
      </svg>`;
    }

    if (charId === "changfeng") {
      // 顾长风: antique restorer, round gold glasses, tweed coat & wool scarf
      const brows = {
        calm: `<path d="M130 128 Q142 124 153 128 M167 128 Q178 124 190 128" stroke="#201b19" stroke-width="2.6" fill="none"/>`,
        nervous: `<path d="M130 132 Q142 124 153 127 M167 127 Q178 124 190 132" stroke="#201b19" stroke-width="2.6" fill="none"/>`,
        cornered: `<path d="M129 122 L152 132 M168 132 L191 122" stroke="#181412" stroke-width="3.2" fill="none"/>`,
        cold: `<path d="M129 129 L153 126 M167 126 L191 129" stroke="#181412" stroke-width="3" fill="none"/>`,
      }[expr] || "";

      const glassesOpaque = expr === "cold" ? 0.84 : 0.22;
      const sweat =
        expr === "nervous" || expr === "cornered"
          ? `<path d="M198 120 Q204 131 198 137 Q192 131 198 120 Z" fill="#a8d2f0" opacity="0.9"/>`
          : "";

      const mouth = {
        calm: `<path d="M148 175 Q160 180 172 175" stroke="#7d5144" stroke-width="2.4" fill="none" stroke-linecap="round"/>`,
        nervous: `<path d="M149 178 Q160 174 171 178" stroke="#7d5144" stroke-width="2.4" fill="none" stroke-linecap="round"/>`,
        cornered: `<path d="M146 179 Q160 172 174 179 Q160 186 146 179 Z" fill="#592c29"/>`,
        cold: `<path d="M149 177 L174 172" stroke="#663d34" stroke-width="2.7" fill="none" stroke-linecap="round"/>`,
      }[expr] || "";

      return `
      <svg viewBox="0 0 320 380" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="cfCoat" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#1e2730"/>
            <stop offset="60%" stop-color="#2e3b47"/>
            <stop offset="100%" stop-color="#3c4c5c"/>
          </linearGradient>
        </defs>
        <!-- Tweed coat, shirt, tie & wool scarf -->
        <path d="M44 380 L72 256 Q160 226 248 256 L276 380 Z" fill="url(#cfCoat)" stroke="#55697d" stroke-width="1.8"/>
        <polygon points="160,248 126,380 194,380" fill="#dfd6c5"/>
        <polygon points="160,256 151,328 160,344 169,328" fill="#5c242b"/>
        <path d="M110 242 L134 380 M210 242 L186 380" stroke="#182028" stroke-width="2.5" opacity="0.65"/>
        <path d="M112 238 Q160 270 208 238 L218 270 Q160 298 102 270 Z" fill="#4d5e6e" stroke="#7d95ab" stroke-width="1.5"/>
        <rect x="144" y="198" width="32" height="42" rx="8" fill="#e5c9b5"/>
        ${faceBase("#efd7c5", "#b78f78")}
        <!-- Neat parted dark hair -->
        <path d="M107 145 C105 87 134 65 162 65 C192 65 217 89 213 145 C205 114 190 97 166 96 C152 104 134 111 107 145 Z" fill="#1a181f"/>
        <path d="M132 84 Q165 76 192 90" stroke="#454152" stroke-width="2" fill="none" opacity="0.5"/>
        ${brows}
        <circle cx="141" cy="143" r="4.3" fill="#1f1c1d"/>
        <circle cx="179" cy="143" r="4.3" fill="#1f1c1d"/>
        <!-- Round gold-rim glasses -->
        <circle cx="141" cy="143" r="14.5" fill="#d9ebfa" fill-opacity="${glassesOpaque}" stroke="#dfa952" stroke-width="2.4"/>
        <circle cx="179" cy="143" r="14.5" fill="#d9ebfa" fill-opacity="${glassesOpaque}" stroke="#dfa952" stroke-width="2.4"/>
        <line x1="155.5" y1="143" x2="164.5" y2="143" stroke="#dfa952" stroke-width="2.2"/>
        <line x1="133" y1="136" x2="142" y2="145" stroke="#fff" stroke-width="2" opacity="0.55"/>
        <line x1="171" y1="136" x2="180" y2="145" stroke="#fff" stroke-width="2" opacity="0.55"/>
        ${sweat}
        <path d="M160 148 L158 163 L163 163" stroke="#b58d76" stroke-width="1.6" fill="none"/>
        ${mouth}
      </svg>`;
    }

    if (charId === "boyong") {
      // 程伯庸: veteran railway conductor, peaked brass-badge cap, double-breasted coat, mustache
      const brows = {
        calm: `<path d="M127 130 L152 131 M168 131 L193 130" stroke="#363230" stroke-width="3.5" fill="none" stroke-linecap="round"/>`,
        stern: `<path d="M127 125 L153 134 M167 134 L193 125" stroke="#282422" stroke-width="3.9" fill="none" stroke-linecap="round"/>`,
        guarded: `<path d="M127 131 Q140 126 152 131 M168 130 L193 126" stroke="#363230" stroke-width="3.5" fill="none" stroke-linecap="round"/>`,
        relieved: `<path d="M127 132 Q140 126 152 129 M168 129 Q180 126 193 132" stroke="#363230" stroke-width="3.2" fill="none" stroke-linecap="round"/>`,
      }[expr] || "";

      const mouth = {
        calm: `<path d="M148 182 L172 182" stroke="#694538" stroke-width="2.5" fill="none"/>`,
        stern: `<path d="M147 185 Q160 179 173 185" stroke="#694538" stroke-width="2.8" fill="none"/>`,
        guarded: `<path d="M149 183 L170 181" stroke="#694538" stroke-width="2.5" fill="none"/>`,
        relieved: `<path d="M148 180 Q160 187 172 180" stroke="#694538" stroke-width="2.6" fill="none"/>`,
      }[expr] || "";

      return `
      <svg viewBox="0 0 320 380" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="byCoat" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#111a28"/>
            <stop offset="55%" stop-color="#1c2a3f"/>
            <stop offset="100%" stop-color="#283a54"/>
          </linearGradient>
        </defs>
        <!-- Double-breasted navy railway uniform -->
        <path d="M36 380 L66 250 Q160 222 254 250 L284 380 Z" fill="url(#byCoat)" stroke="#445c7a" stroke-width="1.8"/>
        <!-- Shoulder epaulets -->
        <path d="M70 250 L114 238 L116 250 L74 262 Z" fill="#131c2b" stroke="#c99546" stroke-width="1.5"/>
        <path d="M250 250 L206 238 L204 250 L246 262 Z" fill="#131c2b" stroke="#c99546" stroke-width="1.5"/>
        <path d="M124 242 L160 286 L196 242" fill="none" stroke="#d4a04e" stroke-width="3"/>
        <line x1="160" y1="286" x2="160" y2="380" stroke="#0f1722" stroke-width="2.5"/>
        <g fill="#e0ae58" stroke="#875f24" stroke-width="1">
          <circle cx="128" cy="300" r="5.2"/><circle cx="192" cy="300" r="5.2"/>
          <circle cx="128" cy="336" r="5.2"/><circle cx="192" cy="336" r="5.2"/>
        </g>
        <!-- Brass pocket watch chain -->
        <path d="M160 318 Q195 344 226 322" fill="none" stroke="#e0ae58" stroke-width="2.3"/>
        <rect x="142" y="198" width="36" height="44" rx="8" fill="#d7b397"/>
        ${faceBase("#e2c0a1", "#9e7658")}
        <!-- Silver temples & weathered lines -->
        <rect x="108" y="118" width="8" height="30" rx="4" fill="#9299a3"/>
        <rect x="204" y="118" width="8" height="30" rx="4" fill="#9299a3"/>
        <!-- Peaked Conductor Cap -->
        <path d="M97 112 C95 69 132 53 160 53 C188 53 225 69 223 112 Z" fill="url(#byCoat)" stroke="#d4a04e" stroke-width="2"/>
        <path d="M91 112 Q160 129 229 112 L218 125 Q160 139 102 125 Z" fill="#0b1017"/>
        <circle cx="160" cy="87" r="10.5" fill="#e0ae58"/>
        <circle cx="160" cy="87" r="5" fill="#182538"/>
        ${brows}
        <circle cx="141" cy="144" r="4.3" fill="#1d1814"/><circle cx="142.3" cy="142.6" r="1.1" fill="#fff"/>
        <circle cx="179" cy="144" r="4.3" fill="#1d1814"/><circle cx="180.3" cy="142.6" r="1.1" fill="#fff"/>
        <path d="M160 148 L158 164 L163 164" stroke="#9e7658" stroke-width="2" fill="none"/>
        <!-- Weathered mustache -->
        <path d="M137 175 Q149 165 160 172 Q171 165 183 175 Q170 179 160 175 Q150 179 137 175 Z" fill="#595450"/>
        ${mouth}
      </svg>`;
    }

    // 苏若微 (ruowei): investigative journalist, camel trench coat, cloche beret, camera strap
    const brows = {
      calm: `<path d="M131 129 Q142 125 152 128 M168 128 Q178 125 189 129" stroke="#241c18" stroke-width="2.5" fill="none"/>`,
      smirk: `<path d="M131 129 Q142 126 152 129 M168 126 Q180 120 190 127" stroke="#241c18" stroke-width="2.6" fill="none"/>`,
      serious: `<path d="M130 126 L153 132 M167 132 L190 126" stroke="#241c18" stroke-width="2.8" fill="none"/>`,
      worried: `<path d="M131 132 Q142 124 152 127 M168 127 Q178 124 189 132" stroke="#241c18" stroke-width="2.4" fill="none"/>`,
    }[expr] || "";

    const mouth = {
      calm: `<path d="M149 175 Q160 178 171 175" stroke="#9c4c48" stroke-width="2.4" fill="none" stroke-linecap="round"/>`,
      smirk: `<path d="M148 176 Q162 182 175 171" stroke="#9c4c48" stroke-width="2.7" fill="none" stroke-linecap="round"/>`,
      serious: `<path d="M150 177 L170 177" stroke="#8c423e" stroke-width="2.6" fill="none" stroke-linecap="round"/>`,
      worried: `<path d="M150 179 Q160 173 170 179" stroke="#8c423e" stroke-width="2.4" fill="none" stroke-linecap="round"/>`,
    }[expr] || "";

    return `
    <svg viewBox="0 0 320 380" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="rwCoat" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#6b5236"/>
          <stop offset="55%" stop-color="#8f704c"/>
          <stop offset="100%" stop-color="#ab885e"/>
        </linearGradient>
      </defs>
      <!-- Short bob back hair -->
      <path d="M101 136 C99 90 130 67 160 67 C190 67 221 90 219 136 C219 172 213 199 202 212 L118 212 C107 199 101 172 101 136 Z" fill="#211817"/>
      <!-- Camel trench coat & upturned lapel -->
      <path d="M46 380 L76 260 Q160 232 244 260 L274 380 Z" fill="url(#rwCoat)" stroke="#bfa078" stroke-width="1.8"/>
      <polygon points="100,256 160,314 220,256 200,242 160,282 120,242" fill="#63482d"/>
      <path d="M132 242 L152 380 M188 242 L168 380" stroke="#211813" stroke-width="5"/>
      <!-- Vintage Leica-style camera hanging at chest -->
      <rect x="135" y="326" width="50" height="34" rx="4" fill="#1b2028" stroke="#9aa6b5" stroke-width="2"/>
      <rect x="142" y="321" width="12" height="5" rx="1" fill="#c99b52"/>
      <circle cx="160" cy="343" r="10.5" fill="#0d1117" stroke="#d4a253" stroke-width="2"/>
      <circle cx="163" cy="340" r="2.2" fill="#8bb9db" opacity="0.7"/>
      <rect x="145" y="196" width="30" height="44" rx="8" fill="#ebd0be"/>
      ${faceBase("#f4ddcc", "#bf957e")}
      <!-- Front bangs & tilted journalist beret -->
      <path d="M108 132 C114 92 146 80 184 86 C206 94 214 118 210 138 C196 112 174 106 144 112 C126 116 116 124 108 132 Z" fill="#291e1d"/>
      <path d="M101 98 C108 61 160 49 219 76 C227 88 219 102 204 104 C172 96 132 96 101 98 Z" fill="#2a4c44" stroke="#649689" stroke-width="2"/>
      ${brows}
      <circle cx="141" cy="143" r="4.4" fill="#1f1815"/><circle cx="142.5" cy="141.5" r="1.4" fill="#fff"/>
      <circle cx="179" cy="143" r="4.4" fill="#1f1815"/><circle cx="180.5" cy="141.5" r="1.4" fill="#fff"/>
      <path d="M160 148 L158 162 L162 162" stroke="#bf957e" stroke-width="1.6" fill="none"/>
      ${mouth}
    </svg>`;
  }

  // =========================================================================
  // 4. Custom Evidence SVG Icons (12 Items)
  // =========================================================================
  function renderEvidenceIcon(iconKey) {
    const icons = {
      telegram: `<svg viewBox="0 0 36 36" fill="none"><rect x="4" y="7" width="28" height="22" rx="2" stroke="#e9be78" stroke-width="2"/><path d="M4 11 L18 20 L32 11" stroke="#e9be78" stroke-width="2"/><circle cx="26" cy="23" r="3" fill="#cf4452"/></svg>`,
      watch: `<svg viewBox="0 0 36 36" fill="none"><circle cx="18" cy="20" r="11" stroke="#e9be78" stroke-width="2"/><rect x="15" y="5" width="6" height="4" rx="1" fill="#e9be78"/><path d="M18 20 L18 13 M18 20 L23 22" stroke="#cf4452" stroke-width="2" stroke-linecap="round"/></svg>`,
      cup: `<svg viewBox="0 0 36 36" fill="none"><path d="M7 13 H24 V22 C24 26 20 29 15.5 29 C11 29 7 26 7 22 Z" stroke="#e9be78" stroke-width="2"/><path d="M24 15 H27 C29 15 30 16.5 30 18.5 C30 20.5 29 22 27 22 H24" stroke="#e9be78" stroke-width="2"/><path d="M12 8 Q14 5 12 3 M18 8 Q20 5 18 3" stroke="#9ec0de" stroke-width="1.6" stroke-linecap="round"/></svg>`,
      lock: `<svg viewBox="0 0 36 36" fill="none"><rect x="7" y="15" width="22" height="14" rx="2" stroke="#e9be78" stroke-width="2"/><path d="M12 15 V11 C12 7.5 14.5 5 18 5 C21.5 5 24 7.5 24 11 V15" stroke="#e9be78" stroke-width="2"/><path d="M6 22 L30 16" stroke="#cf4452" stroke-width="1.8" stroke-dasharray="3 2"/></svg>`,
      seal: `<svg viewBox="0 0 36 36" fill="none"><circle cx="18" cy="18" r="12" fill="#9c222e" stroke="#f0c896" stroke-width="1.8"/><path d="M11 18 C14 14.5 16.5 15 18 16.5 C19.5 15 22 14.5 25 18 C22.5 21 20 22 18 22 C16 22 13.5 21 11 18 Z" fill="#f7cfd3"/></svg>`,
      cloth: `<svg viewBox="0 0 36 36" fill="none"><path d="M7 9 L26 6 L29 27 L10 30 Z" stroke="#e9be78" stroke-width="2" fill="#232a36"/><circle cx="17" cy="21" r="4" fill="#7c9cb8" opacity="0.65"/><text x="20" y="16" fill="#e9be78" font-size="9" font-family="Georgia">G</text></svg>`,
      letter: `<svg viewBox="0 0 36 36" fill="none"><rect x="6" y="4" width="24" height="28" rx="2" stroke="#f0c896" stroke-width="2" fill="#291d17"/><path d="M11 11 H25 M11 16 H25 M11 21 H20" stroke="#f5b858" stroke-width="1.8" stroke-linecap="round"/><circle cx="23" cy="26" r="3" fill="#cf4452"/></svg>`,
      log: `<svg viewBox="0 0 36 36" fill="none"><path d="M6 7 H17 V29 H6 Z M19 7 H30 V29 H19 Z" stroke="#e9be78" stroke-width="2"/><path d="M9 13 H14 M22 13 H27 M22 18 H27" stroke="#cf4452" stroke-width="1.8"/></svg>`,
      key: `<svg viewBox="0 0 36 36" fill="none"><circle cx="12" cy="18" r="6" stroke="#e9be78" stroke-width="2"/><path d="M18 18 H31 M26 18 V23 M30 18 V22" stroke="#e9be78" stroke-width="2" stroke-linecap="round"/><circle cx="28" cy="23" r="2.2" fill="#6ca0c9"/></svg>`,
      scroll: `<svg viewBox="0 0 36 36" fill="none"><rect x="6" y="8" width="24" height="20" rx="2" stroke="#e9be78" stroke-width="2"/><path d="M9 22 L15 15 L20 20 L24 16 L27 22" stroke="#85b8a4" stroke-width="2" fill="none"/></svg>`,
      wire: `<svg viewBox="0 0 36 36" fill="none"><circle cx="18" cy="18" r="10" stroke="#e9be78" stroke-width="1.8"/><circle cx="18" cy="18" r="6.5" stroke="#d99b43" stroke-width="1.4"/><path d="M26 24 L32 30" stroke="#f0c896" stroke-width="2" stroke-linecap="round"/></svg>`,
      ticket: `<svg viewBox="0 0 36 36" fill="none"><path d="M5 11 H31 V16 C29 16 29 20 31 20 V25 H5 V20 C7 20 7 16 5 16 Z" stroke="#e9be78" stroke-width="2"/><line x1="22" y1="11" x2="22" y2="25" stroke="#cf4452" stroke-width="1.6" stroke-dasharray="2 2"/></svg>`,
    };
    return icons[iconKey] || icons.telegram;
  }

  // =========================================================================
  // 5. Core Visual Novel Engine
  // =========================================================================
  const sound = new SoundEngine();

  const dom = {
    titleScreen: document.getElementById("title-screen"),
    titleBackdrop: document.getElementById("title-backdrop"),
    titleKicker: document.getElementById("title-kicker"),
    titleMain: document.getElementById("title-main"),
    titleSub: document.getElementById("title-sub"),
    titleBlurb: document.getElementById("title-blurb"),
    titleMeta: document.getElementById("title-meta"),
    titleEndingsLabel: document.getElementById("title-endings-label"),
    gameScreen: document.getElementById("game-screen"),
    btnNewGame: document.getElementById("btn-new-game"),
    btnContinue: document.getElementById("btn-continue"),
    btnTitleLoad: document.getElementById("btn-title-load"),
    btnTitleEndings: document.getElementById("btn-title-endings"),
    btnTitleGraph: document.getElementById("btn-title-graph"),
    btnTitleHelp: document.getElementById("btn-title-help"),
    btnTitleAudio: document.getElementById("btn-title-audio"),
    btnTitleLang: document.getElementById("btn-title-lang"),
    titleEndingsCount: document.getElementById("title-endings-count"),
    titleEndingBadges: document.getElementById("title-ending-badges"),
    hudAct: document.getElementById("hud-act"),
    hudScene: document.getElementById("hud-scene"),
    hudCredibility: document.getElementById("hud-credibility"),
    credLabel: document.getElementById("cred-label"),
    credPips: document.getElementById("cred-pips"),
    btnEvidence: document.getElementById("btn-evidence"),
    hudEvidenceLabel: document.getElementById("hud-evidence-label"),
    evidenceCount: document.getElementById("evidence-count"),
    btnAuto: document.getElementById("btn-auto"),
    btnLog: document.getElementById("btn-log"),
    btnSave: document.getElementById("btn-save"),
    btnEndings: document.getElementById("btn-endings"),
    btnAudio: document.getElementById("btn-audio"),
    btnHelp: document.getElementById("btn-help"),
    btnLang: document.getElementById("btn-lang"),
    btnHome: document.getElementById("btn-home"),
    sceneBackdrop: document.getElementById("scene-backdrop"),
    stageSnow: document.getElementById("stage-snow"),
    portraitSlot: document.getElementById("portrait-slot"),
    dramaticBanner: document.getElementById("dramatic-banner"),
    clueToast: document.getElementById("clue-toast"),
    clueToastTag: document.getElementById("clue-toast-tag"),
    clueToastName: document.getElementById("clue-toast-name"),
    testimonyBar: document.getElementById("testimony-bar"),
    testimonyPill: document.getElementById("testimony-pill"),
    testimonyTitle: document.getElementById("testimony-title"),
    testimonySubtitle: document.getElementById("testimony-subtitle"),
    btnStmtPrev: document.getElementById("btn-stmt-prev"),
    btnStmtNext: document.getElementById("btn-stmt-next"),
    stmtDots: document.getElementById("stmt-dots"),
    stmtIndex: document.getElementById("stmt-index"),
    speakerPlate: document.getElementById("speaker-plate"),
    speakerName: document.getElementById("speaker-name"),
    speakerRole: document.getElementById("speaker-role"),
    pressBadge: document.getElementById("press-feedback-badge"),
    dialogueBox: document.getElementById("dialogue-box"),
    dialogueText: document.getElementById("dialogue-text"),
    advanceCaret: document.getElementById("advance-caret"),
    choiceList: document.getElementById("choice-list"),
    testimonyActions: document.getElementById("testimony-actions"),
    testimonyShortcuts: document.getElementById("testimony-shortcuts"),
    btnPress: document.getElementById("btn-press"),
    btnPressLabel: document.getElementById("btn-press-label"),
    btnPresentOpen: document.getElementById("btn-present-open"),
    dockFooter: document.getElementById("dock-footer"),
    endingPanel: document.getElementById("ending-panel"),
    endingCode: document.getElementById("ending-code"),
    endingTitle: document.getElementById("ending-title"),
    endingSubtitle: document.getElementById("ending-subtitle"),
    endingEpilogue: document.getElementById("ending-epilogue"),
    btnEndingReplay: document.getElementById("btn-ending-replay"),
    btnEndingGallery: document.getElementById("btn-ending-gallery"),
    btnEndingLoad: document.getElementById("btn-ending-load"),
    evidenceDrawer: document.getElementById("evidence-drawer"),
    evidenceDrawerKicker: document.getElementById("evidence-drawer-kicker"),
    evidenceDrawerTitle: document.getElementById("evidence-drawer-title"),
    presentModeBanner: document.getElementById("present-mode-banner"),
    presentTargetLabel: document.getElementById("present-target-label"),
    presentTargetQuote: document.getElementById("present-target-quote"),
    evidenceList: document.getElementById("evidence-list"),
    evidenceDetail: document.getElementById("evidence-detail"),
    logModal: document.getElementById("log-modal"),
    logModalTitle: document.getElementById("log-modal-title"),
    logEntries: document.getElementById("log-entries"),
    saveModal: document.getElementById("save-modal"),
    saveModalTitle: document.getElementById("save-modal-title"),
    saveSlots: document.getElementById("save-slots"),
    endingsModal: document.getElementById("endings-modal"),
    endingsModalTitle: document.getElementById("endings-modal-title"),
    endingsSecTitle: document.getElementById("endings-sec-title"),
    achievementsSecTitle: document.getElementById("achievements-sec-title"),
    endingsGrid: document.getElementById("endings-grid"),
    achievementsGrid: document.getElementById("achievements-grid"),
    helpModal: document.getElementById("help-modal"),
    helpModalTitle: document.getElementById("help-modal-title"),
    helpAudioTitle: document.getElementById("help-audio-title"),
    helpAudioNote: document.getElementById("help-audio-note"),
    helpVolLabel: document.getElementById("help-vol-label"),
    btnHelpMute: document.getElementById("btn-help-mute"),
    audioVolumeSlider: document.getElementById("audio-volume-slider"),
    audioVolumeVal: document.getElementById("audio-volume-val"),
    btnSfxStamp: document.getElementById("btn-sfx-stamp"),
    btnSfxGavel: document.getElementById("btn-sfx-gavel"),
    btnSfxChime: document.getElementById("btn-sfx-chime"),
    helpShortcutsTitle: document.getElementById("help-shortcuts-title"),
    helpShortcutsGrid: document.getElementById("help-shortcuts-grid"),
  };

  let STORY = null;
  let I18N_EN = null;
  let currentLang = "zh";
  let state = null;
  let currentSceneKey = null;
  let typewriterTimer = null;
  let autoReadTimer = null;
  let autoReadEnabled = false;
  let fullTextTarget = "";
  let typingActive = false;
  let presentMode = false;
  let selectedEvidenceId = null;
  let toastTimer = null;

  function resolveInitialLang() {
    try {
      const param = new URLSearchParams(window.location.search).get("lang");
      if (param === "en" || param === "zh") return param;
      const saved = localStorage.getItem(STORAGE_KEYS.LANG);
      if (saved === "en" || saved === "zh") return saved;
    } catch (_) {}
    return "zh";
  }

  function isEn() {
    return currentLang === "en" && !!I18N_EN;
  }

  function uiText(key) {
    if (isEn() && I18N_EN.ui && Object.prototype.hasOwnProperty.call(I18N_EN.ui, key)) {
      return I18N_EN.ui[key];
    }
    return ZH_UI[key];
  }

  function fmt(template, vars) {
    return String(template).replace(/\{(\w+)\}/g, (_, k) =>
      Object.prototype.hasOwnProperty.call(vars, k) ? vars[k] : ""
    );
  }

  function getChar(charId) {
    const base = STORY.characters[charId] || STORY.characters.narrator;
    if (isEn() && I18N_EN.characters && I18N_EN.characters[charId]) {
      return { ...base, ...I18N_EN.characters[charId] };
    }
    return base;
  }

  function getScene(sceneId) {
    const base = STORY.scenes[sceneId] || { actLabel: "", name: "" };
    if (isEn() && I18N_EN.scenes && I18N_EN.scenes[sceneId]) {
      return { ...base, ...I18N_EN.scenes[sceneId] };
    }
    return base;
  }

  function getEvidence(evId) {
    const base = STORY.evidence[evId];
    if (!base) return null;
    if (isEn() && I18N_EN.evidence && I18N_EN.evidence[evId]) {
      return { ...base, ...I18N_EN.evidence[evId] };
    }
    return base;
  }

  function getEnding(endingId) {
    const base = STORY.endings[endingId];
    if (!base) return null;
    if (isEn() && I18N_EN.endings && I18N_EN.endings[endingId]) {
      return { ...base, ...I18N_EN.endings[endingId] };
    }
    return base;
  }

  function getNodeEn(nodeId) {
    return isEn() && I18N_EN.nodes ? I18N_EN.nodes[nodeId] || null : null;
  }

  function getNodeText(node) {
    const en = getNodeEn(node.id);
    return en && en.text ? en.text : node.text || "";
  }

  function getNodeEpilogue(node) {
    const en = getNodeEn(node.id);
    return en && en.epilogue ? en.epilogue : node.epilogue || "";
  }

  function getChoiceView(nodeId, idx, ch) {
    const en = getNodeEn(nodeId);
    const enCh = en && en.choices && en.choices[idx] ? en.choices[idx] : null;
    return {
      text: enCh && enCh.text ? enCh.text : ch.text,
      tag: enCh && enCh.tag ? enCh.tag : ch.tag,
      lockReason: enCh && enCh.lockReason ? enCh.lockReason : ch.lockReason,
    };
  }

  function getTestimonyView(node) {
    const en = getNodeEn(node.id);
    return {
      title: en && en.title ? en.title : node.title,
      subtitle: en && en.subtitle ? en.subtitle : node.subtitle,
      wrongRebuttal: en && en.wrongRebuttal ? en.wrongRebuttal : node.wrongRebuttal,
      statements: node.statements.map((st, idx) => {
        const enSt = en && en.statements && en.statements[idx] ? en.statements[idx] : null;
        return {
          ...st,
          text: enSt && enSt.text ? enSt.text : st.text,
          press: enSt && enSt.press ? enSt.press : st.press,
        };
      }),
    };
  }

  function applyStaticI18n() {
    document.documentElement.lang = isEn() ? "en" : "zh-CN";
    document.title = uiText("pageTitle");

    dom.titleKicker.textContent = uiText("titleKicker");
    dom.titleMain.textContent = uiText("titleMain");
    dom.titleSub.textContent = uiText("titleSub");
    dom.titleBlurb.innerHTML = uiText("titleBlurbHtml");
    dom.btnNewGame.textContent = uiText("btnNewGame");
    dom.btnContinue.textContent = uiText("btnContinue");
    dom.btnTitleLoad.textContent = uiText("btnTitleLoad");
    dom.titleEndingsLabel.textContent = uiText("btnTitleEndings");
    if (dom.btnTitleGraph) dom.btnTitleGraph.textContent = uiText("btnTitleGraph");
    if (dom.btnTitleHelp) dom.btnTitleHelp.textContent = uiText("btnTitleHelp");
    dom.btnTitleLang.textContent = uiText("langToggleLabel");
    dom.btnTitleLang.title = uiText("langToggleTitle");

    const metaItems = uiText("titleMeta") || [];
    dom.titleMeta.innerHTML = metaItems.map((m) => `<span>${m}</span>`).join("<span>·</span>");

    dom.credLabel.textContent = uiText("credLabel");
    dom.hudCredibility.title = uiText("credTitle");
    dom.hudEvidenceLabel.textContent = uiText("hudEvidence");
    dom.btnEvidence.title = uiText("hudEvidenceTitle");
    dom.btnAuto.title = uiText("hudAutoTitle");
    dom.btnLog.textContent = uiText("hudLog");
    dom.btnLog.title = uiText("hudLogTitle");
    dom.btnSave.textContent = uiText("hudSave");
    dom.btnSave.title = uiText("hudSaveTitle");
    dom.btnEndings.textContent = uiText("hudEndings");
    dom.btnEndings.title = uiText("hudEndingsTitle");
    dom.btnAudio.title = uiText("hudAudioTitle");
    dom.btnHelp.textContent = uiText("hudHelp");
    dom.btnHelp.title = uiText("hudHelpTitle");
    dom.btnLang.textContent = uiText("langToggleLabel");
    dom.btnLang.title = uiText("langToggleTitle");
    dom.btnHome.textContent = uiText("hudHome");
    dom.btnHome.title = uiText("hudHomeTitle");

    dom.btnStmtPrev.title = uiText("stmtPrevTitle");
    dom.btnStmtNext.title = uiText("stmtNextTitle");

    dom.titleScreen.setAttribute("aria-label", uiText("titleScreenAria"));
    dom.dialogueBox.setAttribute("aria-label", uiText("dialogueBoxAria"));
    dom.dockFooter.setAttribute("aria-label", uiText("dockFooterAria"));
    dom.evidenceDrawer.setAttribute("aria-label", uiText("evidenceDrawerAria"));
    dom.logModal.setAttribute("aria-label", uiText("logModalAria"));
    dom.saveModal.setAttribute("aria-label", uiText("saveModalAria"));
    dom.endingsModal.setAttribute("aria-label", uiText("endingsModalAria"));
    dom.helpModal.setAttribute("aria-label", uiText("helpModalAria"));
    if (dom.titleEndingBadges) dom.titleEndingBadges.setAttribute("aria-label", uiText("titleBadgesLabel"));
    document.querySelectorAll(".icon-close").forEach((btn) => {
      btn.setAttribute("aria-label", uiText("closeAria"));
    });

    dom.helpModalTitle.textContent = uiText("helpModalTitle");
    dom.helpAudioTitle.textContent = uiText("helpAudioTitle");
    dom.helpAudioNote.textContent = uiText("helpAudioNote");
    dom.helpVolLabel.textContent = uiText("helpVolLabel");
    dom.btnSfxStamp.textContent = uiText("helpTestStamp");
    dom.btnSfxGavel.textContent = uiText("helpTestGavel");
    dom.btnSfxChime.textContent = uiText("helpTestChime");
    dom.helpShortcutsTitle.textContent = uiText("helpShortcutsTitle");
    renderHelpShortcuts();
    updateAutoReadUI();
    updateAudioLabels();

    dom.clueToastTag.textContent = uiText("clueToastTag");
    dom.testimonyPill.textContent = uiText("testimonyPill");
    dom.testimonyShortcuts.innerHTML = uiText("testimonyShortcutsHtml");
    dom.btnPressLabel.textContent = uiText("btnPress");
    dom.btnPresentOpen.textContent = uiText("btnPresentOpen");
    dom.dockFooter.innerHTML = uiText("dockFooterHtml");

    dom.btnEndingReplay.textContent = uiText("btnEndingReplay");
    dom.btnEndingGallery.textContent = uiText("btnEndingGallery");
    dom.btnEndingLoad.textContent = uiText("btnEndingLoad");

    dom.presentTargetLabel.textContent = uiText("presentTargetLabel");
    dom.logModalTitle.textContent = uiText("logTitle");
    dom.saveModalTitle.textContent = uiText("saveTitle");
    dom.endingsModalTitle.textContent = uiText("endingsTitle");

    updateAudioLabels();
  }

  function setLanguage(lang) {
    currentLang = lang === "en" && I18N_EN ? "en" : "zh";
    try {
      localStorage.setItem(STORAGE_KEYS.LANG, currentLang);
    } catch (_) {}
    applyStaticI18n();
    updateTitleMeta();

    if (state && !dom.gameScreen.hidden) {
      // Refresh active press/rebuttal overlay in new language if currently displayed
      const node = STORY.nodes[state.nodeId];
      if (node && node.type === "testimony" && state.testimonyOverlay) {
        const tv = getTestimonyView(node);
        const stmt = tv.statements[state.testimonyIndex];
        if (state.testimonyOverlay.mode === "press") {
          state.testimonyOverlay.text = stmt.press;
        } else if (state.testimonyOverlay.mode === "rebuttal") {
          const hintNote = stmt.contradiction
            ? uiText("hintContradiction")
            : uiText("hintWrongStmt");
          state.testimonyOverlay.text = `${tv.wrongRebuttal}${hintNote}`;
        }
      }
      renderCurrentNode(false);
    }

    if (!dom.evidenceDrawer.hidden) openEvidenceDrawer(presentMode);
    if (!dom.logModal.hidden) openLogModal();
    if (!dom.saveModal.hidden) renderSaveSlots();
    if (!dom.endingsModal.hidden) openEndingsModal();
    if (!dom.helpModal.hidden) openHelpModal();
  }

  function toggleLanguage() {
    sound.play("click");
    setLanguage(currentLang === "zh" ? "en" : "zh");
    unlockAchievement("bilingual_sleuth");
  }

  function createFreshState() {
    return {
      nodeId: STORY.meta.startNode,
      evidence: [],
      flags: [],
      credibility: STORY.meta.maxCredibility || 5,
      testimonyIndex: 0,
      testimonyOverlay: null, // { mode: 'press'|'rebuttal', text: string }
      history: [],
    };
  }

  function getUnlockedEndings() {
    try {
      const raw = localStorage.getItem(STORAGE_KEYS.ENDINGS);
      const arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr : [];
    } catch (_) {
      return [];
    }
  }

  function getUnlockedAchievements() {
    try {
      const raw = localStorage.getItem(STORAGE_KEYS.ACHIEVEMENTS);
      const arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr : [];
    } catch (_) {
      return [];
    }
  }

  function unlockAchievement(achId) {
    if (!ACHIEVEMENT_IDS.includes(achId)) return;
    const unlocked = getUnlockedAchievements();
    if (!unlocked.includes(achId)) {
      unlocked.push(achId);
      try {
        localStorage.setItem(STORAGE_KEYS.ACHIEVEMENTS, JSON.stringify(unlocked));
      } catch (_) {}
      const info = (uiText("achievements") || {})[achId];
      if (info && !dom.gameScreen.hidden) {
        dom.clueToastTag.textContent = uiText("achToastTag");
        dom.clueToastName.textContent = info.title;
        dom.clueToast.hidden = false;
        if (toastTimer) clearTimeout(toastTimer);
        toastTimer = setTimeout(() => {
          dom.clueToast.hidden = true;
          dom.clueToastTag.textContent = uiText("clueToastTag");
        }, 3200);
      }
      updateTitleMeta();
    }
  }

  function recordEndingUnlocked(endingId) {
    const unlocked = getUnlockedEndings();
    if (!unlocked.includes(endingId)) {
      unlocked.push(endingId);
      localStorage.setItem(STORAGE_KEYS.ENDINGS, JSON.stringify(unlocked));
    }
    if (
      (endingId === "true_ending" || endingId === "hidden_ending") &&
      state &&
      state.credibility >= (STORY.meta.maxCredibility || 5)
    ) {
      unlockAchievement("flawless_tribunal");
    }
    if (unlocked.length >= Object.keys(STORY.endings).length) {
      unlockAchievement("master_archivist");
    }
    updateTitleMeta();
  }

  function hasRequirements(reqEvidence, reqFlags, forbidFlags) {
    for (const e of reqEvidence || []) {
      if (!state.evidence.includes(e)) return false;
    }
    for (const f of reqFlags || []) {
      if (!state.flags.includes(f)) return false;
    }
    for (const f of forbidFlags || []) {
      if (state.flags.includes(f)) return false;
    }
    return true;
  }

  function pushHistory(speakerName, text) {
    if (!text) return;
    const last = state.history[state.history.length - 1];
    if (last && last.speaker === speakerName && last.text === text) return;
    state.history.push({ speaker: speakerName, text });
    if (state.history.length > 90) state.history.shift();
  }

  // Deterministic 64-bit dual FNV-1a integrity checksum (100% offline, works on file://)
  function fnv1a32(str, seed) {
    let h = seed >>> 0;
    for (let i = 0; i < str.length; i++) {
      h ^= str.charCodeAt(i);
      h = Math.imul(h, 0x01000193) >>> 0;
    }
    return h.toString(16).padStart(8, "0");
  }

  function canonicalStateString(st) {
    const clean = {
      nodeId: String(st?.nodeId || ""),
      evidence: Array.isArray(st?.evidence) ? st.evidence.map(String) : [],
      flags: Array.isArray(st?.flags) ? st.flags.map(String) : [],
      credibility: Number(st?.credibility ?? 0),
      testimonyIndex: Number(st?.testimonyIndex ?? 0),
      historyCount: Array.isArray(st?.history) ? st.history.length : 0,
    };
    return JSON.stringify(clean);
  }

  function computeSaveChecksum(st) {
    const body = canonicalStateString(st);
    const hi = fnv1a32(body, 0x811c9dc5);
    const lo = fnv1a32(`ztwe:${body}:v13`, 0x050c5d1f);
    return `fnv1a64:${hi}${lo}`;
  }

  function buildSignedSnapshot(st) {
    const copy = JSON.parse(JSON.stringify(st));
    copy.testimonyOverlay = null;
    const node = STORY.nodes[copy.nodeId] || STORY.nodes[STORY.meta.startNode];
    const scene = getScene(node.scene);
    return {
      schemaVersion: 2,
      savedAt: new Date().toLocaleString(isEn() ? "en-US" : "zh-CN", { hour12: false }),
      sceneId: node.scene,
      actLabel: scene ? scene.actLabel : "",
      sceneName: scene ? scene.name : "",
      evidenceCount: copy.evidence.length,
      checksum: computeSaveChecksum(copy),
      state: copy,
    };
  }

  function inspectSaveSlot(storageKey) {
    let raw = null;
    try {
      raw = localStorage.getItem(storageKey);
    } catch (_) {
      return { status: "empty", payload: null, reason: "" };
    }
    if (!raw) return { status: "empty", payload: null, reason: "" };

    let parsed = null;
    try {
      parsed = JSON.parse(raw);
    } catch (_) {
      return { status: "corrupt", recoverable: false, payload: null, reason: "JSON_SYNTAX" };
    }
    if (!parsed || typeof parsed !== "object" || !parsed.state || typeof parsed.state !== "object") {
      return { status: "corrupt", recoverable: false, payload: null, reason: "MISSING_STATE" };
    }

    const st = parsed.state;
    const validNode = typeof st.nodeId === "string" && !!STORY.nodes[st.nodeId];
    const validArrays = Array.isArray(st.evidence) && Array.isArray(st.flags);
    if (!validNode || !validArrays) {
      return {
        status: "corrupt",
        recoverable: true,
        payload: parsed,
        reason: !validNode ? "UNKNOWN_NODE" : "INVALID_FIELDS",
      };
    }

    if (typeof parsed.checksum === "string" && parsed.checksum.startsWith("fnv1a64:")) {
      const expected = computeSaveChecksum(st);
      if (parsed.checksum !== expected) {
        return {
          status: "corrupt",
          recoverable: true,
          payload: parsed,
          reason: "CHECKSUM_MISMATCH",
        };
      }
      return {
        status: "ok",
        payload: parsed,
        shortHash: parsed.checksum.slice("fnv1a64:".length, "fnv1a64:".length + 8),
      };
    }
    return { status: "legacy", payload: parsed, shortHash: "" };
  }

  function recoverSaveSlot(storageKey) {
    const info = inspectSaveSlot(storageKey);
    if (!info.payload || !info.payload.state) return false;
    const rawSt = info.payload.state;
    const maxCred = STORY.meta.maxCredibility || 5;
    const sanitized = {
      nodeId: STORY.nodes[rawSt.nodeId] ? rawSt.nodeId : STORY.meta.startNode,
      evidence: Array.isArray(rawSt.evidence)
        ? [...new Set(rawSt.evidence.filter((id) => !!STORY.evidence[id]))]
        : [],
      flags: Array.isArray(rawSt.flags)
        ? [...new Set(rawSt.flags.filter((f) => typeof f === "string"))]
        : [],
      credibility: Number.isFinite(Number(rawSt.credibility))
        ? Math.max(1, Math.min(maxCred, Math.round(Number(rawSt.credibility))))
        : maxCred,
      testimonyIndex: 0,
      testimonyOverlay: null,
      history: Array.isArray(rawSt.history) ? rawSt.history.slice(-90) : [],
    };
    const repaired = buildSignedSnapshot(sanitized);
    try {
      localStorage.setItem(storageKey, JSON.stringify(repaired));
    } catch (_) {}
    sound.play("evidence_stamp");
    loadSnapshot(repaired);
    return true;
  }

  function autoSave() {
    if (!state || !STORY) return;
    const payload = buildSignedSnapshot(state);
    try {
      localStorage.setItem(STORAGE_KEYS.AUTO, JSON.stringify(payload));
    } catch (_) {}
  }

  function saveToSlot(slotNum) {
    if (!state || !STORY) return;
    const payload = buildSignedSnapshot(state);
    localStorage.setItem(STORAGE_KEYS.SLOT_PREFIX + slotNum, JSON.stringify(payload));
    sound.play("evidence_stamp");
    renderSaveSlots();
  }

  function loadSnapshot(payload) {
    if (!payload || !payload.state || !STORY.nodes[payload.state.nodeId]) return;
    state = JSON.parse(JSON.stringify(payload.state));
    state.testimonyOverlay = null;
    closeAllOverlays();
    showGameScreen();
    renderCurrentNode(false);
  }

  function showClueToast(evId) {
    const ev = getEvidence(evId);
    if (!ev) return;
    dom.clueToastTag.textContent = uiText("clueToastTag");
    dom.clueToastName.textContent = ev.name;
    dom.clueToast.hidden = false;
    dom.btnEvidence.classList.remove("pulse");
    void dom.btnEvidence.offsetWidth;
    dom.btnEvidence.classList.add("pulse");
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      dom.clueToast.hidden = true;
    }, 3200);
  }

  function clearAutoReadTimer() {
    if (autoReadTimer) {
      clearTimeout(autoReadTimer);
      autoReadTimer = null;
    }
  }

  function anyOverlayOpen() {
    return (
      !dom.evidenceDrawer.hidden ||
      !dom.logModal.hidden ||
      !dom.saveModal.hidden ||
      !dom.endingsModal.hidden ||
      !dom.helpModal.hidden
    );
  }

  function scheduleAutoReadIfEligible() {
    clearAutoReadTimer();
    if (!autoReadEnabled || !state || !STORY || dom.gameScreen.hidden || anyOverlayOpen()) return;
    const node = STORY.nodes[state.nodeId];
    if (!node || node.type !== "dialogue" || !node.next) return;
    const delayMs = Math.min(4800, Math.max(1500, 1100 + fullTextTarget.length * 36));
    autoReadTimer = setTimeout(() => {
      autoReadTimer = null;
      if (!autoReadEnabled || dom.gameScreen.hidden || anyOverlayOpen() || typingActive) return;
      const cur = STORY.nodes[state.nodeId];
      if (cur && cur.type === "dialogue" && cur.next) {
        sound.play("click");
        enterNode(cur.next);
      }
    }, delayMs);
  }

  function updateAutoReadUI() {
    if (!dom.btnAuto) return;
    dom.btnAuto.classList.toggle("active-auto", autoReadEnabled);
    dom.btnAuto.textContent = autoReadEnabled ? uiText("hudAutoOn") : uiText("hudAutoOff");
    if (state && STORY && !dom.gameScreen.hidden && !typingActive) {
      updateAdvanceCaret();
    }
  }

  function toggleAutoRead() {
    autoReadEnabled = !autoReadEnabled;
    sound.play("click");
    updateAutoReadUI();
    if (autoReadEnabled) {
      scheduleAutoReadIfEligible();
    } else {
      clearAutoReadTimer();
    }
    return autoReadEnabled;
  }

  function showDramaticBanner(label) {
    dom.dramaticBanner.textContent = label;
    dom.dramaticBanner.hidden = false;
    setTimeout(() => {
      dom.dramaticBanner.hidden = true;
    }, 950);
  }

  function renderTypewriter(text, instant = false) {
    clearAutoReadTimer();
    if (typewriterTimer) {
      clearInterval(typewriterTimer);
      typewriterTimer = null;
    }
    fullTextTarget = text || "";
    if (instant || !fullTextTarget) {
      dom.dialogueText.textContent = fullTextTarget;
      typingActive = false;
      updateAdvanceCaret();
      scheduleAutoReadIfEligible();
      return;
    }

    dom.dialogueText.textContent = "";
    typingActive = true;
    dom.advanceCaret.hidden = true;
    let idx = 0;
    typewriterTimer = setInterval(() => {
      idx += 2;
      if (idx >= fullTextTarget.length) {
        dom.dialogueText.textContent = fullTextTarget;
        clearInterval(typewriterTimer);
        typewriterTimer = null;
        typingActive = false;
        updateAdvanceCaret();
        scheduleAutoReadIfEligible();
      } else {
        dom.dialogueText.textContent = fullTextTarget.slice(0, idx);
        sound.playTypeTick();
      }
    }, 24);
  }

  function finishTypewriter() {
    if (!typingActive) return false;
    clearInterval(typewriterTimer);
    typewriterTimer = null;
    dom.dialogueText.textContent = fullTextTarget;
    typingActive = false;
    updateAdvanceCaret();
    scheduleAutoReadIfEligible();
    return true;
  }

  function updateAdvanceCaret() {
    const node = STORY.nodes[state.nodeId];
    if (node.type === "dialogue") {
      dom.advanceCaret.textContent = autoReadEnabled
        ? uiText("advanceDialogueAuto")
        : uiText("advanceDialogue");
      dom.advanceCaret.hidden = false;
    } else if (node.type === "testimony" && state.testimonyOverlay) {
      dom.advanceCaret.textContent = uiText("advanceOverlay");
      dom.advanceCaret.hidden = false;
    } else {
      dom.advanceCaret.hidden = true;
    }
  }

  function updateHUD(node) {
    const scene = getScene(node.scene);
    dom.hudAct.textContent = scene.actLabel;
    dom.hudScene.textContent = scene.name;

    const totalEv = Object.keys(STORY.evidence).length;
    dom.evidenceCount.textContent = `${state.evidence.length}/${totalEv}`;

    // Credibility pips
    const maxCred = STORY.meta.maxCredibility || 5;
    dom.credPips.innerHTML = "";
    for (let i = 0; i < maxCred; i++) {
      const pip = document.createElement("span");
      pip.className = "cred-pip" + (i >= state.credibility ? " lost" : "");
      dom.credPips.appendChild(pip);
    }
    dom.hudCredibility.style.opacity = node.act >= 3 ? "1" : "0.62";

    // Backdrop & snow intensity
    if (currentSceneKey !== node.scene) {
      currentSceneKey = node.scene;
      dom.sceneBackdrop.innerHTML = renderSceneSVG(node.scene);
    }
    dom.stageSnow.classList.toggle(
      "heavy",
      node.scene === "snow_exterior" || node.scene === "dawn_station"
    );

    // Portrait
    if (node.portrait && node.portrait.char) {
      dom.portraitSlot.innerHTML = renderPortraitSVG(
        node.portrait.char,
        node.portrait.expr || "calm"
      );
      dom.portraitSlot.classList.remove("empty");
    } else {
      dom.portraitSlot.innerHTML = "";
      dom.portraitSlot.classList.add("empty");
    }

    // Speaker plate
    const sp = getChar(node.speaker);
    dom.speakerName.textContent = sp.name;
    dom.speakerRole.textContent = sp.role || "";
    dom.speakerPlate.style.borderLeftColor = sp.accent || "#d99b43";
  }

  function enterNode(nodeId) {
    state.nodeId = nodeId;
    state.testimonyIndex = 0;
    state.testimonyOverlay = null;
    const node = STORY.nodes[nodeId];

    // Apply gains & flags on node entry
    let newlyGained = [];
    for (const evId of node.gainEvidence || []) {
      if (!state.evidence.includes(evId)) {
        state.evidence.push(evId);
        newlyGained.push(evId);
      }
    }
    for (const flag of node.setFlags || []) {
      if (!state.flags.includes(flag)) {
        state.flags.push(flag);
      }
    }

    if (node.sfx) {
      sound.play(node.sfx);
    } else if (newlyGained.length > 0) {
      sound.play("evidence_stamp");
    }
    if (newlyGained.length > 0) {
      showClueToast(newlyGained[newlyGained.length - 1]);
    }
    if (state.evidence.length >= Object.keys(STORY.evidence).length) {
      unlockAchievement("forensic_sweep");
    }
    if (state.flags.includes("decoded_kiss_seal")) {
      unlockAchievement("lamp_decoder");
    }
    if (node.sfx === "objection") {
      showDramaticBanner(uiText("bannerObjection"));
    }
    if (node.type === "ending" && node.endingId) {
      recordEndingUnlocked(node.endingId);
    }

    autoSave();
    renderCurrentNode(true);
  }

  function renderCurrentNode(animateText = true) {
    const node = STORY.nodes[state.nodeId];
    updateHUD(node);

    // Reset mode containers
    dom.choiceList.hidden = true;
    dom.choiceList.innerHTML = "";
    dom.testimonyBar.hidden = true;
    dom.testimonyActions.hidden = true;
    dom.endingPanel.hidden = true;
    dom.pressBadge.hidden = true;
    dom.dialogueBox.classList.remove("testimony-mode");

    const sp = getChar(node.speaker);
    const bodyText = getNodeText(node);

    if (node.type === "dialogue") {
      pushHistory(sp.name, bodyText);
      renderTypewriter(bodyText, !animateText);
    } else if (node.type === "choice") {
      pushHistory(sp.name, bodyText);
      renderTypewriter(bodyText, !animateText);
      dom.choiceList.hidden = false;

      let hotkeyNum = 0;
      node.choices.forEach((ch, idx) => {
        const unlocked = hasRequirements(
          ch.requiresEvidence,
          ch.requiresFlags,
          ch.forbidsFlags
        );
        if (!unlocked && ch.hideIfLocked) return;
        if (!unlocked && ch.forbidsFlags && ch.forbidsFlags.some((f) => state.flags.includes(f))) {
          return;
        }

        const view = getChoiceView(node.id, idx, ch);
        const btn = document.createElement("button");
        btn.className =
          "choice-btn" +
          (ch.tag === "吻缄之约" || ch.tag === "密信显影" ? " choice-special" : "");
        btn.disabled = !unlocked;

        const left = document.createElement("div");
        left.className = "choice-left";

        if (unlocked && hotkeyNum < 9) {
          hotkeyNum += 1;
          btn.dataset.hotkey = String(hotkeyNum);
          const cap = document.createElement("span");
          cap.className = "choice-keycap";
          cap.textContent = String(hotkeyNum);
          left.appendChild(cap);
        }

        const textWrap = document.createElement("div");
        textWrap.textContent = view.text;
        if (!unlocked && view.lockReason) {
          const note = document.createElement("span");
          note.className = "choice-lock-note";
          note.textContent = `${uiText("lockPrefix")}${view.lockReason}`;
          textWrap.appendChild(note);
        }
        left.appendChild(textWrap);
        btn.appendChild(left);

        if (view.tag) {
          const tag = document.createElement("span");
          tag.className = "choice-tag";
          tag.textContent = view.tag;
          btn.appendChild(tag);
        }

        btn.addEventListener("click", () => {
          sound.play("click");
          for (const evId of ch.gainEvidence || []) {
            if (!state.evidence.includes(evId)) state.evidence.push(evId);
          }
          for (const f of ch.setFlags || []) {
            if (!state.flags.includes(f)) state.flags.push(f);
          }
          enterNode(ch.next);
        });
        dom.choiceList.appendChild(btn);
      });
    } else if (node.type === "testimony") {
      renderTestimonyView(node, animateText);
    } else if (node.type === "ending") {
      pushHistory(sp.name, bodyText);
      renderTypewriter(bodyText, !animateText);
      const endInfo = getEnding(node.endingId);
      dom.endingCode.textContent = endInfo.code;
      dom.endingTitle.textContent = endInfo.title;
      dom.endingSubtitle.textContent = endInfo.subtitle;
      dom.endingEpilogue.textContent = getNodeEpilogue(node);
      dom.endingPanel.classList.toggle("hidden-tier", endInfo.tier === "hidden");
      dom.endingPanel.hidden = false;
    }
  }

  function renderTestimonyView(node, animateText = true) {
    const tv = getTestimonyView(node);
    dom.testimonyBar.hidden = false;
    dom.testimonyActions.hidden = false;
    dom.dialogueBox.classList.add("testimony-mode");

    dom.testimonyTitle.textContent = tv.title;
    dom.testimonySubtitle.textContent = tv.subtitle;

    const total = tv.statements.length;
    const idx = Math.max(0, Math.min(state.testimonyIndex, total - 1));
    state.testimonyIndex = idx;
    dom.stmtIndex.textContent = `${idx + 1} / ${total}`;

    dom.stmtDots.innerHTML = "";
    tv.statements.forEach((_, i) => {
      const dot = document.createElement("button");
      dot.className = "stmt-dot" + (i === idx ? " active" : "");
      dot.title = isEn() ? `Statement ${i + 1}` : `第 ${i + 1} 句证词`;
      dot.addEventListener("click", () => {
        sound.play("click");
        state.testimonyIndex = i;
        state.testimonyOverlay = null;
        renderTestimonyView(node, true);
      });
      dom.stmtDots.appendChild(dot);
    });

    const stmt = tv.statements[idx];
    if (state.testimonyOverlay) {
      dom.pressBadge.hidden = false;
      dom.pressBadge.textContent =
        state.testimonyOverlay.mode === "press"
          ? uiText("pressOverlayBadge")
          : uiText("rebuttalOverlayBadge");
      renderTypewriter(state.testimonyOverlay.text, !animateText);
    } else {
      dom.pressBadge.hidden = true;
      const quoted = isEn() ? `“${stmt.text}”` : `「${stmt.text}」`;
      pushHistory(
        fmt(uiText("testimonyHistoryTag"), {
          name: getChar(node.speaker).name,
          idx: idx + 1,
          total,
        }),
        quoted
      );
      renderTypewriter(quoted, !animateText);
    }
  }

  function handleDialogueAdvance() {
    if (!state || !STORY) return;
    if (finishTypewriter()) return;

    const node = STORY.nodes[state.nodeId];
    if (node.type === "dialogue" && node.next) {
      sound.play("click");
      enterNode(node.next);
    } else if (node.type === "testimony" && state.testimonyOverlay) {
      sound.play("click");
      state.testimonyOverlay = null;
      renderTestimonyView(node, true);
    }
  }

  function cycleStatement(delta) {
    const node = STORY.nodes[state.nodeId];
    if (!node || node.type !== "testimony") return;
    sound.play("click");
    const len = node.statements.length;
    state.testimonyIndex = (state.testimonyIndex + delta + len) % len;
    state.testimonyOverlay = null;
    renderTestimonyView(node, true);
  }

  function handlePressStatement() {
    const node = STORY.nodes[state.nodeId];
    if (!node || node.type !== "testimony") return;
    sound.play("gavel");
    const tv = getTestimonyView(node);
    const stmt = tv.statements[state.testimonyIndex];
    state.testimonyOverlay = { mode: "press", text: stmt.press };
    pushHistory(uiText("pressHistorySpeaker"), stmt.press);
    renderTestimonyView(node, true);
  }

  function handlePresentEvidence(evId) {
    const node = STORY.nodes[state.nodeId];
    if (!node || node.type !== "testimony") return;
    const tv = getTestimonyView(node);
    const stmt = tv.statements[state.testimonyIndex];
    closeEvidenceDrawer();

    const contra = stmt.contradiction;
    if (contra && contra.acceptedEvidence.includes(evId)) {
      sound.play("evidence_stamp");
      unlockAchievement("first_contradiction");
      enterNode(contra.successNext);
      return;
    }

    // Wrong evidence or wrong statement
    sound.play("wrong");
    state.credibility = Math.max(0, state.credibility - 1);
    updateHUD(node);

    if (state.credibility <= 0) {
      showDramaticBanner(uiText("bannerCredFail"));
      enterNode(node.failNext);
      return;
    }

    const hintNote = contra ? uiText("hintContradiction") : uiText("hintWrongStmt");
    state.testimonyOverlay = {
      mode: "rebuttal",
      text: `${tv.wrongRebuttal}${hintNote}`,
    };
    autoSave();
    renderTestimonyView(node, true);
  }

  // =========================================================================
  // 6. Evidence Notebook Drawer & Modals
  // =========================================================================
  function openEvidenceDrawer(isPresentMode = false) {
    presentMode = isPresentMode;
    const node = state ? STORY.nodes[state.nodeId] : null;
    dom.evidenceDrawerKicker.textContent = isPresentMode
      ? "PRESENT EVIDENCE · CONTRADICTION"
      : "INVESTIGATION NOTEBOOK";
    dom.evidenceDrawerTitle.textContent = isPresentMode
      ? uiText("presentDrawerTitle")
      : `${uiText("evidenceDrawerTitle")} (${state.evidence.length}/${Object.keys(STORY.evidence).length})`;

    if (isPresentMode && node && node.type === "testimony") {
      const tv = getTestimonyView(node);
      dom.presentModeBanner.hidden = false;
      const line = tv.statements[state.testimonyIndex].text;
      dom.presentTargetQuote.textContent = isEn() ? `“${line}”` : `「${line}」`;
    } else {
      dom.presentModeBanner.hidden = true;
    }

    if (!selectedEvidenceId || !state.evidence.includes(selectedEvidenceId)) {
      selectedEvidenceId = state.evidence[0] || null;
    }

    renderEvidenceList();
    renderEvidenceDetail();
    dom.evidenceDrawer.hidden = false;
  }

  function closeEvidenceDrawer() {
    presentMode = false;
    dom.evidenceDrawer.hidden = true;
  }

  function getEvidenceCrossLinks(evId) {
    const originScenes = [];
    const tribunals = [];
    const branchGates = [];
    const seenTrib = new Set();
    const seenGate = new Set();

    Object.values(STORY.nodes).forEach((node) => {
      if ((node.gainEvidence || []).includes(evId)) {
        const sc = getScene(node.scene);
        const shortAct = (sc.actLabel || "").split("·")[0].trim();
        const label = fmt(uiText("crossLinkBranchLabel"), {
          act: shortAct || sc.actLabel,
          scene: sc.name,
        });
        if (!originScenes.includes(label)) originScenes.push(label);
      }
      if (node.type === "testimony" && !seenTrib.has(node.id)) {
        const matched = (node.statements || []).some(
          (st) =>
            st.contradiction &&
            Array.isArray(st.contradiction.acceptedEvidence) &&
            st.contradiction.acceptedEvidence.includes(evId)
        );
        if (matched) {
          seenTrib.add(node.id);
          const tv = getTestimonyView(node);
          tribunals.push({ id: node.id, title: tv.title });
        }
      } else if (node.type === "choice") {
        const gatesClue = (node.choices || []).some(
          (ch) => Array.isArray(ch.requiresEvidence) && ch.requiresEvidence.includes(evId)
        );
        if (gatesClue) {
          const sc = getScene(node.scene);
          const shortAct = (sc.actLabel || "").split("·")[0].trim();
          const key = `${node.scene}:${shortAct}`;
          if (!seenGate.has(key)) {
            seenGate.add(key);
            branchGates.push({
              label: fmt(uiText("crossLinkBranchLabel"), {
                act: shortAct || sc.actLabel,
                scene: sc.name,
              }),
            });
          }
        }
      }
    });

    return {
      originScenes,
      tribunals,
      branchGates,
      totalLinks: tribunals.length + branchGates.length,
    };
  }

  function renderEvidenceList() {
    dom.evidenceList.innerHTML = "";
    if (!state.evidence.length) {
      dom.evidenceList.innerHTML = `<p class="muted-placeholder">${uiText("evidenceEmpty")}</p>`;
      return;
    }
    state.evidence.forEach((evId) => {
      const ev = getEvidence(evId);
      if (!ev) return;
      const links = getEvidenceCrossLinks(evId);
      const linkBadge =
        links.totalLinks > 0
          ? fmt(uiText("crossLinkCount"), { n: links.totalLinks })
          : uiText("crossLinkNoDirect");
      const btn = document.createElement("button");
      btn.className = "evidence-item" + (selectedEvidenceId === evId ? " selected" : "");
      btn.innerHTML = `
        <span class="evidence-icon-wrap">${renderEvidenceIcon(ev.icon)}</span>
        <span>
          <span class="evidence-item-name">${ev.name}</span>
          <span class="evidence-item-cat">${ev.category} · ${ev.location}</span>
          <span class="evidence-item-links">${linkBadge}</span>
        </span>
      `;
      btn.addEventListener("click", () => {
        sound.play("click");
        selectedEvidenceId = evId;
        renderEvidenceList();
        renderEvidenceDetail();
      });
      dom.evidenceList.appendChild(btn);
    });
  }

  function renderEvidenceDetail() {
    if (!selectedEvidenceId || !STORY.evidence[selectedEvidenceId]) {
      dom.evidenceDetail.innerHTML = `<p class="muted-placeholder">${uiText("evidencePlaceholder")}</p>`;
      return;
    }
    const ev = getEvidence(selectedEvidenceId);
    const links = getEvidenceCrossLinks(selectedEvidenceId);
    const originHtml = links.originScenes.length
      ? `<div>
           <div class="crosslink-group-label">${uiText("crossLinkOrigin")}</div>
           <div class="crosslink-pills">${links.originScenes.map((o) => `<span class="crosslink-pill crosslink-pill-origin">${o}</span>`).join("")}</div>
         </div>`
      : "";
    const tribHtml = links.tribunals.length
      ? `<div>
           <div class="crosslink-group-label">${uiText("crossLinkTribunals")}</div>
           <div class="crosslink-pills">${links.tribunals.map((tr) => `<span class="crosslink-pill">${tr.title}</span>`).join("")}</div>
         </div>`
      : "";
    const branchHtml = links.branchGates.length
      ? `<div>
           <div class="crosslink-group-label">${uiText("crossLinkBranches")}</div>
           <div class="crosslink-pills">${links.branchGates.map((b) => `<span class="crosslink-pill crosslink-pill-branch">${b.label}</span>`).join("")}</div>
         </div>`
      : "";
    const fallbackNote =
      !links.tribunals.length && !links.branchGates.length
        ? `<p class="crosslink-note">${uiText("crossLinkContextOnly")}</p>`
        : "";

    dom.evidenceDetail.innerHTML = `
      <div class="detail-card-head">
        <div class="detail-icon-lg">${renderEvidenceIcon(ev.icon)}</div>
        <div>
          <div class="detail-meta">${ev.category} · ${uiText("foundAtPrefix")}${ev.location}</div>
          <h3 class="detail-title">${ev.name}</h3>
        </div>
      </div>
      <div class="detail-summary">${ev.summary}</div>
      <p class="detail-body">${ev.detail}</p>
      <div class="crosslink-box" id="evidence-crosslinks">
        <div class="crosslink-head">${uiText("crossLinkTitle")}</div>
        ${originHtml}
        ${tribHtml}
        ${branchHtml}
        ${fallbackNote}
      </div>
      ${
        presentMode
          ? `<div class="detail-present-wrap">
               <button id="btn-confirm-present" class="btn btn-crimson">${fmt(uiText("confirmPresentBtn"), { name: ev.name })}</button>
             </div>`
          : ""
      }
    `;
    const confirmBtn = document.getElementById("btn-confirm-present");
    if (confirmBtn) {
      confirmBtn.addEventListener("click", () => handlePresentEvidence(ev.id));
    }
  }

  function openLogModal() {
    dom.logEntries.innerHTML = "";
    if (!state.history.length) {
      dom.logEntries.innerHTML = `<p class="muted-placeholder">${uiText("logEmpty")}</p>`;
    } else {
      state.history.forEach((entry) => {
        const div = document.createElement("div");
        div.className = "log-row";
        div.innerHTML = `
          <div class="log-speaker">${entry.speaker}</div>
          <div class="log-text">${entry.text}</div>
        `;
        dom.logEntries.appendChild(div);
      });
    }
    dom.logModal.hidden = false;
    dom.logEntries.scrollTop = dom.logEntries.scrollHeight;
  }

  function openSaveModal() {
    renderSaveSlots();
    dom.saveModal.hidden = false;
  }

  function formatSlotSummary(data) {
    const sc = data.sceneId ? getScene(data.sceneId) : { actLabel: data.actLabel, name: data.sceneName };
    const clues = fmt(uiText("slotEvidenceCount"), { n: data.evidenceCount });
    return `${sc.actLabel} · ${sc.name} · ${clues} · ${data.savedAt}`;
  }

  function renderSaveSlots() {
    dom.saveSlots.innerHTML = "";
    const inGame = !dom.gameScreen.hidden && !!state;

    const buildSlotCard = (title, storageKey, isManual, slotNum = null) => {
      const info = inspectSaveSlot(storageKey);
      const card = document.createElement("div");
      card.className = "slot-card" + (info.status === "corrupt" ? " corrupt" : "");
      card.dataset.slotStatus = info.status;

      let badgeHtml = "";
      let summaryText = isManual ? uiText("manualSlotEmpty") : uiText("autoSaveEmpty");

      if (info.status === "ok") {
        badgeHtml = `<span class="slot-integrity ok">${fmt(uiText("saveIntegrityOk"), { hash: info.shortHash })}</span>`;
        summaryText = formatSlotSummary(info.payload);
      } else if (info.status === "legacy") {
        badgeHtml = `<span class="slot-integrity legacy">${uiText("saveIntegrityLegacy")}</span>`;
        summaryText = formatSlotSummary(info.payload);
      } else if (info.status === "corrupt") {
        badgeHtml = `<span class="slot-integrity corrupt">${uiText("saveIntegrityCorrupt")}</span>`;
        summaryText = fmt(
          info.recoverable ? uiText("saveCorruptDetail") : uiText("saveUnrecoverableDetail"),
          { reason: info.reason }
        );
      }

      const actions = [];
      if (isManual && inGame) {
        actions.push(`<button class="btn btn-primary" data-save-slot="${slotNum}">${uiText("btnSaveSlot")}</button>`);
      }
      if (info.status === "ok" || info.status === "legacy") {
        actions.push(`<button class="btn btn-secondary" data-load-key="${storageKey}">${uiText("btnLoadSlot")}</button>`);
      }
      if (info.status === "corrupt" && info.recoverable) {
        actions.push(`<button class="btn btn-secondary" data-recover-key="${storageKey}">${uiText("btnRecoverSlot")}</button>`);
      }
      if (info.status === "corrupt") {
        actions.push(`<button class="btn btn-crimson" data-purge-key="${storageKey}">${uiText("btnPurgeSlot")}</button>`);
      } else if (isManual && info.status !== "empty") {
        actions.push(`<button class="btn btn-ghost" data-del-key="${storageKey}">${uiText("btnDelSlot")}</button>`);
      }

      card.innerHTML = `
        <div class="slot-info">
          <div class="slot-title-row">
            <strong>${title}</strong>
            ${badgeHtml}
          </div>
          <span>${summaryText}</span>
        </div>
        <div class="slot-actions">${actions.join("")}</div>
      `;

      const sBtn = card.querySelector("[data-save-slot]");
      const lBtn = card.querySelector("[data-load-key]");
      const rBtn = card.querySelector("[data-recover-key]");
      const pBtn = card.querySelector("[data-purge-key]");
      const dBtn = card.querySelector("[data-del-key]");

      if (sBtn) sBtn.addEventListener("click", () => saveToSlot(slotNum));
      if (lBtn) lBtn.addEventListener("click", () => loadSnapshot(info.payload));
      if (rBtn) rBtn.addEventListener("click", () => recoverSaveSlot(storageKey));
      if (pBtn) {
        pBtn.addEventListener("click", () => {
          localStorage.removeItem(storageKey);
          sound.play("click");
          updateTitleMeta();
          renderSaveSlots();
        });
      }
      if (dBtn) {
        dBtn.addEventListener("click", () => {
          localStorage.removeItem(storageKey);
          sound.play("click");
          renderSaveSlots();
        });
      }
      return card;
    };

    dom.saveSlots.appendChild(buildSlotCard(uiText("autoSaveLabel"), STORAGE_KEYS.AUTO, false));
    for (let i = 1; i <= 3; i++) {
      dom.saveSlots.appendChild(
        buildSlotCard(
          fmt(uiText("manualSlotLabel"), { n: i }),
          STORAGE_KEYS.SLOT_PREFIX + i,
          true,
          i
        )
      );
    }
  }

  function openEndingsModal() {
    clearAutoReadTimer();
    const unlocked = getUnlockedEndings();
    const achUnlocked = getUnlockedAchievements();
    const hints = uiText("endingHints") || {};
    const achDefs = uiText("achievements") || {};

    dom.endingsSecTitle.textContent = fmt(uiText("endingsSecTitle"), {
      n: unlocked.length,
    });
    dom.achievementsSecTitle.textContent = fmt(uiText("achievementsSecTitle"), {
      n: achUnlocked.length,
    });

    dom.endingsGrid.innerHTML = "";
    Object.keys(STORY.endings).forEach((eid) => {
      const ed = getEnding(eid);
      const isOpen = unlocked.includes(ed.id);
      const card = document.createElement("div");
      card.className =
        "ending-card" +
        (isOpen ? " unlocked" : "") +
        (ed.tier === "hidden" ? " hidden-tier" : "");
      card.innerHTML = `
        <div class="ending-card-code">${ed.code} · ${isOpen ? uiText("endingUnlocked") : uiText("endingLocked")}</div>
        <h3>${isOpen ? ed.title : uiText("endingLockedName")}</h3>
        <p>${isOpen ? ed.subtitle : `${uiText("endingHintPrefix")}${hints[ed.id] || ""}`}</p>
      `;
      dom.endingsGrid.appendChild(card);
    });

    dom.achievementsGrid.innerHTML = "";
    ACHIEVEMENT_IDS.forEach((aid) => {
      const info = achDefs[aid] || { title: aid, desc: "" };
      const isOpen = achUnlocked.includes(aid);
      const card = document.createElement("div");
      card.className = "ach-card" + (isOpen ? " unlocked" : "");
      card.innerHTML = `
        <div class="ach-card-status">${isOpen ? "★ " + uiText("endingUnlocked") : "☆ " + uiText("endingLocked")}</div>
        <h4>${info.title}</h4>
        <p>${info.desc}</p>
      `;
      dom.achievementsGrid.appendChild(card);
    });
    dom.endingsModal.hidden = false;
  }

  function renderHelpShortcuts() {
    if (!dom.helpShortcutsGrid) return;
    const rows = uiText("helpShortcuts") || [];
    dom.helpShortcutsGrid.innerHTML = rows
      .map(
        ([keys, desc]) =>
          `<div class="help-row"><span>${desc}</span><kbd>${keys}</kbd></div>`
      )
      .join("");
  }

  function openHelpModal() {
    clearAutoReadTimer();
    renderHelpShortcuts();
    updateAudioLabels();
    dom.helpModal.hidden = false;
  }

  function closeAllOverlays() {
    closeEvidenceDrawer();
    dom.logModal.hidden = true;
    dom.saveModal.hidden = true;
    dom.endingsModal.hidden = true;
    dom.helpModal.hidden = true;
    scheduleAutoReadIfEligible();
  }

  // =========================================================================
  // 7. Screen Switching & Boot
  // =========================================================================
  function updateAudioLabels() {
    const on = sound.enabled && sound.volume > 0;
    const pct = Math.round(sound.volume * 100);
    dom.btnTitleAudio.textContent = on
      ? fmt(uiText("btnAudioTitleOn"), { vol: pct })
      : uiText("btnAudioTitleOff");
    dom.btnAudio.textContent = on
      ? fmt(uiText("btnAudioHudOn"), { vol: pct })
      : uiText("btnAudioHudOff");
    if (dom.btnHelpMute) {
      dom.btnHelpMute.textContent = on ? uiText("helpMuteBtnOn") : uiText("helpMuteBtnOff");
    }
    if (dom.audioVolumeSlider) {
      dom.audioVolumeSlider.value = String(pct);
    }
    if (dom.audioVolumeVal) {
      dom.audioVolumeVal.textContent = `${pct}%`;
    }
  }

  function updateTitleMeta() {
    const unlocked = getUnlockedEndings();
    const achUnlocked = getUnlockedAchievements();
    const total = STORY ? Object.keys(STORY.endings).length : 4;
    dom.titleEndingsCount.textContent = `${unlocked.length}/${total}`;
    const autoInfo = STORY ? inspectSaveSlot(STORAGE_KEYS.AUTO) : { status: "empty" };
    dom.btnContinue.hidden = !(autoInfo.status === "ok" || autoInfo.status === "legacy");

    if (dom.titleEndingBadges && STORY) {
      const chips = Object.keys(STORY.endings).map((eid) => {
        const ed = getEnding(eid);
        const isOpen = unlocked.includes(eid);
        const cls =
          "ending-badge-pip" +
          (isOpen ? " unlocked" : "") +
          (ed.tier === "hidden" ? " hidden-tier" : "");
        const titleTip = isOpen ? `${ed.code} · ${ed.title}` : `${ed.code} · ${uiText("endingLocked")}`;
        return `<span class="${cls}" title="${titleTip}">${isOpen ? "★" : "○"} ${ed.code}${isOpen ? " " + ed.title : ""}</span>`;
      });
      chips.push(
        `<span class="ach-badge-pill">${uiText("titleAchLabel")} ${achUnlocked.length}/${ACHIEVEMENT_IDS.length}</span>`
      );
      dom.titleEndingBadges.innerHTML = chips.join("");
    }
  }

  function showTitleScreen() {
    clearAutoReadTimer();
    autoReadEnabled = false;
    updateAutoReadUI();
    closeAllOverlays();
    dom.gameScreen.hidden = true;
    dom.titleScreen.hidden = false;
    updateTitleMeta();
  }

  function showGameScreen() {
    dom.titleScreen.hidden = true;
    dom.gameScreen.hidden = false;
    sound.startAmbient();
  }

  function startNewGame() {
    sound.play("click");
    state = createFreshState();
    currentSceneKey = null;
    showGameScreen();
    enterNode(STORY.meta.startNode);
  }

  function bindEvents() {
    dom.btnNewGame.addEventListener("click", startNewGame);
    dom.btnContinue.addEventListener("click", () => {
      const autoInfo = inspectSaveSlot(STORAGE_KEYS.AUTO);
      if ((autoInfo.status === "ok" || autoInfo.status === "legacy") && autoInfo.payload) {
        loadSnapshot(autoInfo.payload);
      } else {
        openSaveModal();
      }
    });
    dom.btnTitleLoad.addEventListener("click", openSaveModal);
    dom.btnTitleEndings.addEventListener("click", openEndingsModal);
    dom.btnTitleHelp.addEventListener("click", openHelpModal);
    dom.btnTitleAudio.addEventListener("click", () => {
      sound.toggle();
      updateAudioLabels();
    });
    dom.btnTitleLang.addEventListener("click", toggleLanguage);

    dom.btnEvidence.addEventListener("click", () => openEvidenceDrawer(false));
    dom.btnAuto.addEventListener("click", toggleAutoRead);
    dom.btnLog.addEventListener("click", openLogModal);
    dom.btnSave.addEventListener("click", openSaveModal);
    dom.btnEndings.addEventListener("click", openEndingsModal);
    dom.btnAudio.addEventListener("click", () => {
      sound.toggle();
      updateAudioLabels();
    });
    dom.btnHelp.addEventListener("click", openHelpModal);
    dom.btnLang.addEventListener("click", toggleLanguage);
    dom.btnHome.addEventListener("click", showTitleScreen);

    dom.btnHelpMute.addEventListener("click", () => {
      sound.toggle();
      updateAudioLabels();
    });
    dom.audioVolumeSlider.addEventListener("input", (e) => {
      const val = Number(e.target.value) / 100;
      if (val > 0 && !sound.enabled) {
        sound.enabled = true;
        localStorage.setItem(STORAGE_KEYS.AUDIO, "on");
      }
      sound.setVolume(val);
      updateAudioLabels();
    });
    dom.btnSfxStamp.addEventListener("click", () => sound.play("evidence_stamp"));
    dom.btnSfxGavel.addEventListener("click", () => sound.play("gavel"));
    dom.btnSfxChime.addEventListener("click", () => sound.play("clue_found"));

    dom.dialogueBox.addEventListener("click", handleDialogueAdvance);
    dom.btnStmtPrev.addEventListener("click", () => cycleStatement(-1));
    dom.btnStmtNext.addEventListener("click", () => cycleStatement(1));
    dom.btnPress.addEventListener("click", handlePressStatement);
    dom.btnPresentOpen.addEventListener("click", () => openEvidenceDrawer(true));

    dom.btnEndingReplay.addEventListener("click", startNewGame);
    dom.btnEndingGallery.addEventListener("click", openEndingsModal);
    dom.btnEndingLoad.addEventListener("click", openSaveModal);

    document.querySelectorAll("[data-close]").forEach((el) => {
      el.addEventListener("click", closeAllOverlays);
    });

    document.addEventListener("keydown", (e) => {
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      if (e.target && (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA")) return;

      if (e.key === "Escape") {
        closeAllOverlays();
        return;
      }

      // Global shortcuts available on both Title Screen & In-Game: H (Help) and M (Mute)
      if (e.key === "h" || e.key === "H" || e.key === "?") {
        e.preventDefault();
        if (!dom.helpModal.hidden) {
          dom.helpModal.hidden = true;
          scheduleAutoReadIfEligible();
        } else {
          closeAllOverlays();
          openHelpModal();
        }
        return;
      }
      if (e.key === "m" || e.key === "M") {
        e.preventDefault();
        sound.toggle();
        updateAudioLabels();
        return;
      }

      if (dom.gameScreen.hidden) return;

      // Toggle shortcuts even when that drawer/modal is open
      if (e.key === "e" || e.key === "E") {
        e.preventDefault();
        if (!dom.evidenceDrawer.hidden) {
          closeEvidenceDrawer();
          scheduleAutoReadIfEligible();
        } else {
          closeAllOverlays();
          openEvidenceDrawer(false);
        }
        return;
      }
      if (e.key === "l" || e.key === "L") {
        e.preventDefault();
        if (!dom.logModal.hidden) {
          dom.logModal.hidden = true;
          scheduleAutoReadIfEligible();
        } else {
          closeAllOverlays();
          openLogModal();
        }
        return;
      }
      if (e.key === "s" || e.key === "S") {
        e.preventDefault();
        if (!dom.saveModal.hidden) {
          dom.saveModal.hidden = true;
          scheduleAutoReadIfEligible();
        } else {
          closeAllOverlays();
          openSaveModal();
        }
        return;
      }

      if (anyOverlayOpen()) return;

      if (e.key === "a" || e.key === "A") {
        e.preventDefault();
        toggleAutoRead();
      } else if (e.key === " " || e.key === "Enter") {
        const activeTag = document.activeElement?.tagName;
        if (activeTag === "BUTTON") return;
        e.preventDefault();
        handleDialogueAdvance();
      } else if (e.key === "ArrowLeft") {
        cycleStatement(-1);
      } else if (e.key === "ArrowRight") {
        cycleStatement(1);
      } else if (e.key === "p" || e.key === "P") {
        const node = STORY.nodes[state.nodeId];
        if (node && node.type === "testimony") {
          e.preventDefault();
          handlePressStatement();
        }
      } else if (/^[1-9]$/.test(e.key)) {
        const btn = dom.choiceList.querySelector(
          `button.choice-btn[data-hotkey="${e.key}"]:not(:disabled)`
        );
        if (btn && !dom.choiceList.hidden) {
          e.preventDefault();
          btn.click();
        }
      }
    });
  }

  async function loadStoryData() {
    if (window.location.protocol !== "file:") {
      try {
        const res = await fetch("./data/story.json", { cache: "no-store" });
        if (res.ok) return await res.json();
      } catch (_) {}
    }
    if (window.__STORY_DATA__) {
      return window.__STORY_DATA__;
    }
    throw new Error("Unable to load data/story.json or offline story-bundle.js");
  }

  async function loadI18nEnData() {
    if (window.location.protocol !== "file:") {
      try {
        const res = await fetch("./data/i18n_en.json", { cache: "no-store" });
        if (res.ok) return await res.json();
      } catch (_) {}
    }
    if (window.__I18N_EN__) {
      return window.__I18N_EN__;
    }
    return null;
  }

  async function init() {
    STORY = await loadStoryData();
    I18N_EN = await loadI18nEnData();
    currentLang = resolveInitialLang();
    if (currentLang === "en" && !I18N_EN) currentLang = "zh";

    dom.titleBackdrop.innerHTML = renderSceneSVG("snow_exterior");
    applyStaticI18n();
    updateTitleMeta();
    bindEvents();

    // Expose read-only inspection helper for automated test harness
    window.__GAME_ENGINE__ = {
      getStoryMeta: () => STORY.meta,
      getState: () => state,
      getLang: () => currentLang,
      getAchievements: getUnlockedAchievements,
      getEndings: getUnlockedEndings,
      getAudioState: () => ({ enabled: sound.enabled, volume: sound.volume }),
      setVolume: (v) => {
        sound.setVolume(v);
        updateAudioLabels();
      },
      toggleAutoRead,
      openHelpModal,
      inspectSaveSlot,
      recoverSaveSlot,
      getEvidenceCrossLinks,
      setLanguage,
      startNewGame,
      enterNode,
    };
  }

  init().catch((err) => {
    console.error(err);
    document.body.innerHTML = `<div style="padding:32px;color:#f5cf93;font-family:sans-serif">Failed to load story data / 加载故事数据失败：${err.message}</div>`;
  });
})();
