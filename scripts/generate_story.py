#!/usr/bin/env python3
"""
Deterministic story compiler for 《零号证词：冬夜列车》.
Emits canonical data/story.json and offline file:// fallback data/story-bundle.js.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def build_story():
    meta = {
        "id": "zero-testimony-winter-express",
        "title": "零号证词：冬夜列车",
        "subtitle": "Testimony Zero · The Winter Express",
        "version": "1.0.0",
        "jam": "itch.io AI Game Jam 2027 & Sealed With A Kiss Jam",
        "startNode": "pro_01",
        "maxCredibility": 5,
    }

    characters = {
        "narrator": {
            "name": "旁白",
            "role": "",
            "accent": "#c8b99e",
            "portrait": None,
        },
        "zhou": {
            "name": "周明澜",
            "role": "古籍保险调查员 · 前法医档案员",
            "accent": "#d99b43",
            "portrait": None,
        },
        "wanqing": {
            "name": "林晚晴",
            "role": "歌剧女高音 · 沈砚白前未婚妻",
            "accent": "#c8525d",
            "portrait": "wanqing",
        },
        "changfeng": {
            "name": "顾长风",
            "role": "古籍修复助手 · 沈砚白门生",
            "accent": "#7b9eb5",
            "portrait": "changfeng",
        },
        "boyong": {
            "name": "程伯庸",
            "role": "「白桦号」资深列车长",
            "accent": "#b88a56",
            "portrait": "boyong",
        },
        "ruowei": {
            "name": "苏若微",
            "role": "随车专栏记者 · 秘密线人",
            "accent": "#6aa38d",
            "portrait": "ruowei",
        },
    }

    scenes = {
        "snow_exterior": {
            "name": "霜河铁桥 · 暴风雪外景",
            "actLabel": "序幕 · 霜河停驶",
            "mood": "storm",
        },
        "cabin_zero": {
            "name": "0号特等包厢 · 冻土密室",
            "actLabel": "第一幕 · 冻土密室",
            "mood": "cabin",
        },
        "corridor": {
            "name": "头等卧铺走廊 · 煤油壁灯",
            "actLabel": "第一幕 · 冻土密室",
            "mood": "corridor",
        },
        "dining_car": {
            "name": "餐车 · 炭火壁炉旁",
            "actLabel": "第二幕 · 暗流车厢",
            "mood": "hearth",
        },
        "conductor_office": {
            "name": "车长值班室 · 铜钥与日志",
            "actLabel": "第二幕 · 暗流车厢",
            "mood": "office",
        },
        "luggage_car": {
            "name": "行李车厢 · 寒冷货舱暗格",
            "actLabel": "第二幕 · 暗流车厢",
            "mood": "cargo",
        },
        "salon_court": {
            "name": "头等沙龙车厢 · 霜河对质",
            "actLabel": "第三幕 · 零号证词",
            "mood": "court",
        },
        "dawn_station": {
            "name": "霜河晨站 · 雪霁天明",
            "actLabel": "终幕 · 晨光落款",
            "mood": "dawn",
        },
    }

    evidence = {
        "telegram_zero": {
            "id": "telegram_zero",
            "name": "零号加密电报",
            "short": "沈砚白临行前的急电",
            "category": "文书",
            "icon": "telegram",
            "location": "周明澜大衣内袋",
            "summary": "沈砚白登车前六小时发来的电报，落款编号「0」。",
            "detail": "电文简短急促：「明澜速登白桦号。《永乐霜河图》已被调包，内鬼就在修复室。若我今夜沉默，请看火漆之下。」纸角被电报局印章压出一道折痕。",
        },
        "broken_watch": {
            "id": "broken_watch",
            "name": "停摆的琥珀怀表",
            "short": "表针停在 00:12 的怀表",
            "category": "物证",
            "icon": "watch",
            "location": "0号包厢红木书桌",
            "summary": "沈砚白随身佩戴的琥珀壳怀表，玻璃碎裂，指针定格在 00:12。",
            "detail": "用放大镜细看表盘，内壁凝着一圈微弱的热胀水雾，且拨针表冠的铜齿上有极新鲜的金属刮痕。它并非案发瞬间摔碎，而是被人刻意调快至 00:12 后重击伪造的「死亡时间」。",
        },
        "tea_cup": {
            "id": "tea_cup",
            "name": "苦杏仁味红茶杯",
            "short": "残留白色防蠹晶粉的骨瓷杯",
            "category": "毒理",
            "icon": "cup",
            "location": "0号包厢茶几",
            "summary": "残余半杯冷却的锡兰红茶，杯口散发淡淡苦杏仁气味。",
            "detail": "杯底沉淀着几粒未完全溶化的半透明白色微晶——并非市面常见的液态毒药，而是古籍修复室专用的「氰盐松烟升华防蠹片」碾碎后的颗粒，入口迅速致死。",
        },
        "lock_scratch": {
            "id": "lock_scratch",
            "name": "门栓细铜丝痕",
            "short": "反锁插销上的新鲜刮痕",
            "category": "痕迹",
            "icon": "lock",
            "location": "0号包厢内侧门框",
            "summary": "0号包厢从内部挂着铜质插销，门框却留有可疑擦痕。",
            "detail": "内侧黄铜插销的凹槽与门缝上沿红木漆面，各有一道呈45度角的极细划痕，卡着半毫米金属反光碎屑。只要用极细韧性金属丝套住插销，便可从门外拉动完成「伪密室」。",
        },
        "wax_letter": {
            "id": "wax_letter",
            "name": "唇印火漆信（零号证词）",
            "short": "封口压有唇印与山茶花的信封",
            "category": "核心",
            "icon": "seal",
            "location": "沈砚白左手紧握处",
            "summary": "厚重的象牙纹信封，暗红火漆上印着一记清晰的唇印与半朵山茶花。",
            "detail": "火漆尚未破损，内页却只有两行平淡的古籍清点清单，留白极大。信纸带有淡淡柑橘酸味——若以温和热源烘烤，空白处或许藏着不可见墨水写下的真正遗言。",
        },
        "cuff_stain": {
            "id": "cuff_stain",
            "name": "染有松烟胶的袖扣手帕",
            "short": "绣有「G」暗纹的亚麻手帕",
            "category": "物证",
            "icon": "cloth",
            "location": "餐车暖气片后方缝隙",
            "summary": "一条被仓促塞进暖气片后的白亚麻手帕，角落绣着花体「G」。",
            "detail": "手帕折痕里沾着干涸的松烟修复胶、一层灰白防蠹晶粉，以及擦拭红茶杯时留下的褐色茶渍。化学气味与0号包厢茶杯底部的微晶完全一致。",
        },
        "invisible_postscript": {
            "id": "invisible_postscript",
            "name": "显影后的零号遗书",
            "short": "柠檬汁显影的火漆密信",
            "category": "隐秘",
            "icon": "letter",
            "location": "餐车酒精灯旁显影",
            "summary": "经酒精灯微烤后，火漆信空白处浮现出沈砚白仓促却坚定的手迹。",
            "detail": "「晚晴，若此夜难逃，请把唇印封缄交予明澜。长风已受买办收买欲携真迹出关，我已提前将真卷暗托伯庸转藏。我欠你十年的船票已备好，愿你带山河故影平安南下。——砚白绝笔」",
        },
        "duty_log": {
            "id": "duty_log",
            "name": "被涂改的值班日志",
            "short": "停电时间被刮改的列车记录",
            "category": "文书",
            "icon": "log",
            "location": "车长值班室桌面",
            "summary": "「白桦号」今夜行车与电路检修值班簿，字迹工整却有一处异常。",
            "detail": "侧光细看，「全车电路检修停电：00:05—00:15」这一行下方有刀片轻刮痕迹，底层蓝黑墨水原本写着「23:45—23:55」。有人故意把停电窗口往后挪了二十分钟。",
        },
        "master_key_wax": {
            "id": "master_key_wax",
            "name": "备用铜钥上的蜂蜡印",
            "short": "齿槽残存蓝灰拓模蜡的铜钥匙",
            "category": "痕迹",
            "icon": "key",
            "location": "程伯庸腰间钥匙串",
            "summary": "全车唯一能开启0号特等包厢的黄铜备用钥匙。",
            "detail": "钥匙齿槽深处卡着一丝微不可察的蓝灰色软蜂蜡——正是古籍装帧与金石拓模常用的印泥蜡。晚宴时曾有人故意撞翻红酒贴近程伯庸腰际，借机拓走了钥匙齿型。",
        },
        "smuggled_scroll": {
            "id": "smuggled_scroll",
            "name": "真假《霜河图》夹层照",
            "short": "行李箱暗格拍下的调包铁证",
            "category": "影像",
            "icon": "scroll",
            "location": "行李车厢苏若微底片",
            "summary": "苏若微在行李车暗格抢拍的黑白底片冲印件。",
            "detail": "照片清晰拍出：送检木匣中的《永乐霜河图》题跋墨色浮躁，实为临摹赝品；而在顾长风随身便携修复箱的夹层木板下，藏着盖有横滨洋行暗记的提货单与半卷古画托纸。",
        },
        "piano_wire": {
            "id": "piano_wire",
            "name": "0.2mm黄铜细琴弦",
            "short": "断口吻合门框划痕的细铜丝",
            "category": "物证",
            "icon": "wire",
            "location": "顾长风便携修复箱暗格",
            "summary": "一卷缠绕在竹轴上的极细高韧性黄铜丝，通常用于绷紧画轴或古琴弦。",
            "detail": "末端约四十厘米处有新鲜剪断痕迹与弯曲勒痕，表面沾着微弱的红木漆粉，与0号包厢内侧门框上的划痕材质、直径完全吻合——这就是制造「伪密室」的机关道具。",
        },
        "ticket_stub": {
            "id": "ticket_stub",
            "name": "大沽口头等舱船票",
            "short": "购票人为沈砚白的南下船票",
            "category": "文书",
            "icon": "ticket",
            "location": "连接走廊 · 林晚晴大衣袋",
            "summary": "明日清晨由大沽口启航前往南洋的轮船船票，夹着半片干枯山茶花。",
            "detail": "乘客栏写着「林晚晴」，购票签署人却是「沈砚白」，日期是发车前三天。林晚晴登车根本不是为旧怨寻仇，而是来赴沈砚白十年前未尽的送别之约。",
        },
    }

    endings = {
        "true_ending": {
            "id": "true_ending",
            "code": "END I",
            "tier": "true",
            "title": "霜河破晓",
            "subtitle": "真结局 · 铁证落槌",
        },
        "hidden_ending": {
            "id": "hidden_ending",
            "code": "END S",
            "tier": "hidden",
            "title": "吻缄之约",
            "subtitle": "隐藏结局 · Sealed With A Kiss",
        },
        "partial_ending": {
            "id": "partial_ending",
            "code": "END II",
            "tier": "partial",
            "title": "沉默的证人",
            "subtitle": "残缺真相 · 留白案卷",
        },
        "bad_ending": {
            "id": "bad_ending",
            "code": "END III",
            "tier": "bad",
            "title": "永冻之列车",
            "subtitle": "错判结局 · 真凶脱逃",
        },
    }

    nodes = {}

    def add(node_id, **kwargs):
        assert node_id not in nodes, f"Duplicate node id: {node_id}"
        node = {"id": node_id}
        node.update(kwargs)
        nodes[node_id] = node

    # =========================================================================
    # PROLOGUE (5 nodes): pro_01 .. pro_05
    # =========================================================================
    add(
        "pro_01",
        type="dialogue",
        act=0,
        scene="snow_exterior",
        speaker="narrator",
        portrait=None,
        sfx="train_whistle",
        text="一九三六年腊月廿三，暴风雪吞没了霜河铁桥。通体漆黑的国际卧铺快车「白桦号」在刺耳的汽笛声中缓停于冰封河谷之上，铁轨前方已被积雪彻底截断。",
        next="pro_02",
    )
    add(
        "pro_02",
        type="dialogue",
        act=0,
        scene="snow_exterior",
        speaker="zhou",
        portrait=None,
        gainEvidence=["telegram_zero"],
        setFlags=["prologue_started"],
        text="我摸出大衣内袋那张泛黄的「零号电报」。六小时前，古籍鉴赏大家沈砚白用最后一句暗语催我登车——『《永乐霜河图》已被调包，内鬼就在修复室；若我沉默，请看火漆之下。』",
        next="pro_03",
    )
    add(
        "pro_03",
        type="dialogue",
        act=0,
        scene="corridor",
        speaker="boyong",
        portrait={"char": "boyong", "expr": "stern"},
        sfx="knock",
        text="午夜零点二十分，急促的敲门声惊醒了整节头等车厢。列车长程伯庸脸色铁青地拦住我的去路：「周先生，沈先生出事了。0号特等包厢从里面插着门栓，我们撞开门时，人已经没气了。」",
        next="pro_04",
    )
    add(
        "pro_04",
        type="dialogue",
        act=0,
        scene="corridor",
        speaker="zhou",
        portrait={"char": "boyong", "expr": "guarded"},
        text="「暴风雪封路，铁道宪兵最快也要清晨六点才能赶到。」我接过他递来的煤油提灯，「在此之前，这节车厢里谁都下不去。把所有见过沈先生的人留在走廊，我先看现场。」",
        next="pro_05",
    )
    add(
        "pro_05",
        type="dialogue",
        act=1,
        scene="cabin_zero",
        speaker="narrator",
        portrait=None,
        sfx="door_creak",
        text="推开0号包厢沉重的柚木门，一股极淡的苦杏仁香气混着陈旧纸墨味扑面而来。沈砚白安详地伏在书桌前，胸口并无外伤；窗外风雪拍打双层玻璃，室内宛如一座凝固时间的琥珀匣。",
        next="act1_hub",
    )

    # =========================================================================
    # ACT 1: 冻土密室 (19 nodes)
    # =========================================================================
    add(
        "act1_hub",
        type="choice",
        act=1,
        scene="cabin_zero",
        speaker="zhou",
        portrait=None,
        text="清晨六点前必须锁定真相。我先检查0号包厢内的四个关键位置，再与门外三位目击者谈话。",
        choices=[
            {
                "text": "检查红木书桌与碎裂的琥珀怀表",
                "tag": "物证",
                "next": "act1_desk_01",
                "forbidsFlags": ["insp_desk"],
            },
            {
                "text": "查验茶几上半杯冷却的红茶",
                "tag": "毒理",
                "next": "act1_tea_01",
                "forbidsFlags": ["insp_tea"],
            },
            {
                "text": "俯身检查被撞开的黄铜门栓与门框",
                "tag": "密室",
                "next": "act1_door_01",
                "forbidsFlags": ["insp_door"],
            },
            {
                "text": "取下沈砚白左手紧握的火漆信封",
                "tag": "核心",
                "next": "act1_letter_01",
                "forbidsFlags": ["insp_letter"],
            },
            {
                "text": "走出走廊，询问歌剧名伶林晚晴",
                "tag": "谈话",
                "next": "act1_wanqing_01",
                "forbidsFlags": ["talked_wanqing_1"],
            },
            {
                "text": "走出走廊，询问修复助手顾长风",
                "tag": "谈话",
                "next": "act1_changfeng_01",
                "forbidsFlags": ["talked_changfeng_1"],
            },
            {
                "text": "走出走廊，向列车长程伯庸核实值班经过",
                "tag": "谈话",
                "next": "act1_boyong_01",
                "forbidsFlags": ["talked_boyong_1"],
            },
            {
                "text": "现场线索已齐备，展开全车厢搜查（进入第二幕）",
                "tag": "推进",
                "next": "act1_to_act2",
                "requiresFlags": ["insp_desk", "insp_tea", "insp_door", "insp_letter"],
                "hideIfLocked": False,
                "lockReason": "需先查验包厢内全部四处物证",
            },
        ],
    )

    # Desk branch
    add(
        "act1_desk_01",
        type="dialogue",
        act=1,
        scene="cabin_zero",
        speaker="zhou",
        portrait=None,
        sfx="clue_found",
        gainEvidence=["broken_watch"],
        setFlags=["insp_desk"],
        text="红木桌角躺着一只摔裂表蒙的琥珀怀表，指针死死停在「00:12」。表面看，这像是沈砚白倒下时碰落在地造成的停摆。",
        next="act1_desk_02",
    )
    add(
        "act1_desk_02",
        type="dialogue",
        act=1,
        scene="cabin_zero",
        speaker="zhou",
        portrait=None,
        text="但我把怀表凑近灯火——表镜内侧有一圈细密冷凝水雾，拨针表冠的铜齿上还留着新鲜划痕。怀表曾离开过温暖的包厢，又被人刻意拨快指针后再砸碎！",
        next="act1_hub",
    )

    # Tea branch
    add(
        "act1_tea_01",
        type="dialogue",
        act=1,
        scene="cabin_zero",
        speaker="zhou",
        portrait=None,
        sfx="clue_found",
        gainEvidence=["tea_cup"],
        setFlags=["insp_tea"],
        text="骨瓷茶杯里还剩半杯锡兰红茶，已经彻底凉透。凑近一嗅，红茶香气之下压着一丝锐利的苦杏仁味——典型的氰化物中毒征象。",
        next="act1_tea_02",
    )
    add(
        "act1_tea_02",
        type="dialogue",
        act=1,
        scene="cabin_zero",
        speaker="zhou",
        portrait=None,
        text="奇怪的是，杯底沉着几粒半透明白色微晶。以前在法医档案室我见过这种配方：古籍修复室用来熏蒸虫蛀的「氰盐松烟防蠹片」，碾成粉溶进热茶，三十秒就能夺命。",
        next="act1_hub",
    )

    # Door branch
    add(
        "act1_door_01",
        type="dialogue",
        act=1,
        scene="cabin_zero",
        speaker="zhou",
        portrait=None,
        sfx="clue_found",
        gainEvidence=["lock_scratch"],
        setFlags=["insp_door"],
        text="包厢窗户被冻雪死死封住，唯一的出入口就是这道厚柚木门。撞门时，内侧的黄铜插销硬生生弯成弧形，证明案发后门确实是从里面反锁的。",
        next="act1_door_02",
    )
    add(
        "act1_door_02",
        type="dialogue",
        act=1,
        scene="cabin_zero",
        speaker="zhou",
        portrait=None,
        text="等等……门框上沿和插销凹槽里，有一道极细的新鲜漆面擦痕，闪着一丝极微弱的黄铜反光。如果用细琴弦从门缝上方兜住插销，完全可以在门外把门反锁！",
        next="act1_hub",
    )

    # Wax letter branch
    add(
        "act1_letter_01",
        type="dialogue",
        act=1,
        scene="cabin_zero",
        speaker="zhou",
        portrait=None,
        sfx="wax_seal",
        gainEvidence=["wax_letter"],
        setFlags=["insp_letter"],
        text="沈砚白僵冷的左手死死护着一枚厚信封。暗红色火漆封口保存完好，上面竟压着一枚清晰的梅子色唇印，与半朵山茶花暗纹叠在一起。",
        next="act1_letter_02",
    )
    add(
        "act1_letter_02",
        type="dialogue",
        act=1,
        scene="cabin_zero",
        speaker="zhou",
        portrait=None,
        text="信封背面写着四个字：『零号证词』。我顺着未粘死的折角窥见信纸——墨迹寥寥两行，空白大得反常，却散发出淡淡的柑橘酸香。如果靠近温热灯火……或许能显出藏字。",
        next="act1_hub",
    )

    # Act 1 Interrogation: Wanqing
    add(
        "act1_wanqing_01",
        type="dialogue",
        act=1,
        scene="corridor",
        speaker="wanqing",
        portrait={"char": "wanqing", "expr": "calm"},
        text="走廊尽头的壁灯下，林晚晴披着墨绿丝绒大衣，指尖攥着一条绣花丝帕。她声音极轻，却带着歌剧演员特有的冷冽穿透力：「周先生，你也是来审问我那枚唇印的吗？」",
        next="act1_wanqing_choice",
    )
    add(
        "act1_wanqing_choice",
        type="choice",
        act=1,
        scene="corridor",
        speaker="zhou",
        portrait={"char": "wanqing", "expr": "tense"},
        text="她的眼尾微红，却强撑着不肯露出一丝软弱。我该如何开口？",
        choices=[
            {
                "text": "「沈先生生前给我发过电报，我知道他一直在等一个能托付的人。」",
                "tag": "温和试探",
                "next": "act1_wanqing_trust",
                "setFlags": ["talked_wanqing_1", "trust_wanqing"],
            },
            {
                "text": "「零点十分有人见过你走过0号包厢，火漆唇印与你的口红一模一样。」",
                "tag": "直接施压",
                "next": "act1_wanqing_press",
                "setFlags": ["talked_wanqing_1", "pressed_wanqing"],
            },
        ],
    )
    add(
        "act1_wanqing_trust",
        type="dialogue",
        act=1,
        scene="corridor",
        speaker="wanqing",
        portrait={"char": "wanqing", "expr": "soft"},
        text="她怔了一瞬，紧绷的肩线微微松开：「……原来你就是明澜。十年前我们退婚后，我曾送他一枚山茶花蜡章，戏称唯有唇印封缄才是真心话。今晚十一点半我把信交给他就回了包厢，绝未下毒。」",
        next="act1_hub",
    )
    add(
        "act1_wanqing_press",
        type="dialogue",
        act=1,
        scene="corridor",
        speaker="wanqing",
        portrait={"char": "wanqing", "expr": "shocked"},
        text="林晚晴冷笑一声，抬眸直视我：「若我要杀他，何必把自己的唇印堂而皇之留在凶案现场？十一点半送完信我就回房了。你若只肯看表面栽赃，那和外头的糊涂宪兵并无分别。」",
        next="act1_hub",
    )

    # Act 1 Interrogation: Changfeng
    add(
        "act1_changfeng_01",
        type="dialogue",
        act=1,
        scene="corridor",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "nervous"},
        setFlags=["talked_changfeng_1"],
        text="顾长风戴着一副圆框金丝眼镜，手背还在轻微发抖：「周先生，沈老师待我恩重如山……我实在不敢相信。十一点半以后我一直在餐车整理护送清单，连走廊都没踏进过一步！」",
        next="act1_changfeng_02",
    )
    add(
        "act1_changfeng_02",
        type="dialogue",
        act=1,
        scene="corridor",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "calm"},
        text="他推了推眼镜，语气忽然压低：「不过，零点十分我去餐车倒水时，隔着玻璃似乎看见林小姐从0号包厢方向匆匆回来……而且老师桌上那封信，封口可是女人的唇印啊。」",
        next="act1_hub",
    )

    # Act 1 Interrogation: Boyong
    add(
        "act1_boyong_01",
        type="dialogue",
        act=1,
        scene="corridor",
        speaker="boyong",
        portrait={"char": "boyong", "expr": "calm"},
        setFlags=["talked_boyong_1"],
        text="程伯庸背着手立在包厢门侧，像一尊风雨不动的铁塔：「我在这趟线上跑了十八年。0号包厢的备用钥匙只有我腰间这一把，今晚从未离身。」",
        next="act1_boyong_02",
    )
    add(
        "act1_boyong_02",
        type="dialogue",
        act=1,
        scene="corridor",
        speaker="boyong",
        portrait={"char": "boyong", "expr": "guarded"},
        text="「至于停电？」他略顿了半拍才接话，「暴风雪刮断了蓄电接点，零点零五分到十五分全车黑了十分钟。其余时间走廊一直亮着灯，绝没人能神不知鬼不觉溜进0号包厢。」",
        next="act1_hub",
    )

    # Transition Act 1 -> Act 2
    add(
        "act1_to_act2",
        type="dialogue",
        act=2,
        scene="corridor",
        speaker="zhou",
        portrait=None,
        sfx="scene_shift",
        text="0号包厢里的四件证物都在低声反驳同一件事——这绝不是零点十二分的自杀或情杀，而是一场精密计时的密室投毒。暴风雪越刮越紧，我决定分头搜查餐车、车长室与行李车厢。",
        next="act2_hub",
    )

    # =========================================================================
    # ACT 2: 暗流车厢 (24 nodes)
    # =========================================================================
    add(
        "act2_hub",
        type="choice",
        act=2,
        scene="corridor",
        speaker="zhou",
        portrait=None,
        text="距离宪兵抵达只剩三小时。列车在风雪中发出低沉的铁骨呻吟，下一节该去哪里取证？",
        choices=[
            {
                "text": "前往餐车：探查顾长风的不在场证明与壁炉热源",
                "tag": "餐车",
                "next": "act2_dining_01",
                "forbidsFlags": ["done_dining"],
            },
            {
                "text": "返回餐车壁炉：用酒精灯微烤火漆信显影",
                "tag": "显影",
                "next": "act2_decode_01",
                "requiresFlags": ["done_dining"],
                "forbidsFlags": ["decoded_kiss_seal"],
                "requiresEvidence": ["wax_letter"],
            },
            {
                "text": "前往车长值班室：查核程伯庸的日志与备用铜钥",
                "tag": "车长室",
                "next": "act2_office_01",
                "forbidsFlags": ["done_office"],
            },
            {
                "text": "前往行李车厢：寻找秘密线人苏若微与《霜河图》",
                "tag": "行李车",
                "next": "act2_cargo_01",
                "forbidsFlags": ["done_cargo"],
            },
            {
                "text": "召开沙龙车厢公开质询，揭开零号证词（进入第三幕）",
                "tag": "对质",
                "next": "act2_to_act3",
                "requiresFlags": ["done_office"],
                "hideIfLocked": False,
                "lockReason": "至少需先查核车长室值班日志",
            },
        ],
    )

    # Act 2A: Dining Car (6 nodes)
    add(
        "act2_dining_01",
        type="dialogue",
        act=2,
        scene="dining_car",
        speaker="narrator",
        portrait=None,
        text="餐车里炭火将熄，红铜壁炉散着最后一缕余温。顾长风独自坐在靠窗卡座，面前摊着几页护送清单，桌上燃着一盏小小的黄铜酒精温茶灯。",
        next="act2_dining_02",
    )
    add(
        "act2_dining_02",
        type="dialogue",
        act=2,
        scene="dining_car",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "calm"},
        text="见我进来，顾长风迅速合上账册：「周先生，我真的一整晚都坐在这里。您可以问侍者，十一点半前我还叫了一壶热咖啡提神。」",
        next="act2_dining_03",
    )
    add(
        "act2_dining_03",
        type="dialogue",
        act=2,
        scene="dining_car",
        speaker="zhou",
        portrait={"char": "changfeng", "expr": "nervous"},
        text="「十一点半到零点之间，侍者早回后厨打盹了吧？」我绕过餐桌，目光落在他脚边那排铸铁暖气片后的阴影里——一角白亚麻布正露在缝隙外。",
        next="act2_dining_04",
    )
    add(
        "act2_dining_04",
        type="dialogue",
        act=2,
        scene="dining_car",
        speaker="zhou",
        portrait={"char": "changfeng", "expr": "cornered"},
        sfx="clue_found",
        gainEvidence=["cuff_stain"],
        setFlags=["done_dining"],
        text="我用钢笔挑出那条手帕。角落绣着花体字母「G」，折痕间沾着松烟胶、红茶渍和一撮白色防蠹晶粉！顾长风脸色刷地白了一寸：「那是……那是白天修补画轴时弄脏丢掉的！」",
        next="act2_dining_choice",
    )
    add(
        "act2_dining_choice",
        type="choice",
        act=2,
        scene="dining_car",
        speaker="zhou",
        portrait=None,
        text="顾长风借口去取干净眼镜，仓皇离开餐车。桌上的黄铜酒精灯仍吐着温润火苗，我忽然想起沈砚白火漆信纸上那股淡淡的柑橘酸味。",
        choices=[
            {
                "text": "趁四下无人，将火漆信隔焰微烤，试探有无隐形字迹",
                "tag": "密信显影",
                "next": "act2_decode_01",
                "requiresEvidence": ["wax_letter"],
            },
            {
                "text": "不要冒险损坏物证，收好手帕立即离开餐车",
                "tag": "保留原貌",
                "next": "act2_hub",
            },
        ],
    )
    add(
        "act2_decode_01",
        type="dialogue",
        act=2,
        scene="dining_car",
        speaker="narrator",
        portrait=None,
        sfx="wax_seal",
        gainEvidence=["invisible_postscript"],
        setFlags=["decoded_kiss_seal"],
        text="我将信纸边缘悬在酒精灯上方三寸缓缓烘烤。火漆上的红唇印毫发无损，空白纸面却一点点沁出焦茶色的瘦金体字迹——沈砚白果然用柠檬汁留下了真正的「零号证词」！",
        next="act2_decode_02",
    )
    add(
        "act2_decode_02",
        type="dialogue",
        act=2,
        scene="dining_car",
        speaker="zhou",
        portrait=None,
        text="『长风已受买办收买欲携真迹出关，我已提前将真卷暗托伯庸转藏。我欠你十年的船票已备好，愿你带山河故影平安南下。』……原来如此，所有人的沉默竟都在守护同一份约定！",
        next="act2_hub",
    )

    # Act 2B: Conductor's Office (6 nodes)
    add(
        "act2_office_01",
        type="dialogue",
        act=2,
        scene="conductor_office",
        speaker="narrator",
        portrait=None,
        text="狭小的车长室贴满行车时刻表与旧铜钟。程伯庸正背对着我烧水，摊开的牛皮面值班日志就压在铜镇纸下面。",
        next="act2_office_02",
    )
    add(
        "act2_office_02",
        type="dialogue",
        act=2,
        scene="conductor_office",
        speaker="zhou",
        portrait={"char": "boyong", "expr": "guarded"},
        sfx="clue_found",
        gainEvidence=["duty_log"],
        text="我侧过台灯一照，值班日志纸面立刻露出一片起毛的刀刮痕——「00:05—00:15停电」的墨迹之下，原本清清楚楚写着「23:45—23:55」！",
        next="act2_office_choice",
    )
    add(
        "act2_office_choice",
        type="choice",
        act=2,
        scene="conductor_office",
        speaker="zhou",
        portrait={"char": "boyong", "expr": "stern"},
        text="程伯庸端着铁壶转过身，目光如鹰隼般锁住我的手。我该如何追击？",
        choices=[
            {
                "text": "先不点破日志，借递茶之机细看他腰间的备用铜钥匙",
                "tag": "察微",
                "next": "act2_office_key",
                "setFlags": ["done_office"],
            },
            {
                "text": "当面质问他为何擅自涂改停电时间，逼他说出隐情",
                "tag": "直逼",
                "next": "act2_office_press",
                "setFlags": ["done_office", "cheng_confided"],
            },
        ],
    )
    add(
        "act2_office_key",
        type="dialogue",
        act=2,
        scene="conductor_office",
        speaker="zhou",
        portrait={"char": "boyong", "expr": "relieved"},
        sfx="clue_found",
        gainEvidence=["master_key_wax"],
        text="我顺手替他扶正打滑的钥匙环，指腹立刻蹭到齿槽里一粒微温的蓝灰拓模蜂蜡！「车长，晚宴时是不是有人撞翻酒杯、贴近过你的腰侧？」",
        next="act2_office_key_02",
    )
    add(
        "act2_office_key_02",
        type="dialogue",
        act=2,
        scene="conductor_office",
        speaker="boyong",
        portrait={"char": "boyong", "expr": "stern"},
        text="程伯庸浑身一震，喃喃道：「是顾先生……他说端红酒滑了一跤，扶了我一把……难怪！」他把日志扣上，沉声道，「周先生，真到对质台上，老朽绝不再替恶贼遮掩。」",
        next="act2_hub",
    )
    add(
        "act2_office_press",
        type="dialogue",
        act=2,
        scene="conductor_office",
        speaker="boyong",
        portrait={"char": "boyong", "expr": "guarded"},
        sfx="clue_found",
        gainEvidence=["master_key_wax"],
        text="程伯庸长叹一声，卸下防备：「我不敢提十一点四十五分停电，是因为那时我正替沈先生把一只秘密画匣转藏进车头暗箱！还有这把备用钥匙——晚宴时顾长风撞翻红酒碰过我腰间，齿缝里竟粘了块蓝灰蜂蜡！」",
        next="act2_hub",
    )

    # Act 2C: Luggage Car (9 nodes)
    add(
        "act2_cargo_01",
        type="dialogue",
        act=2,
        scene="luggage_car",
        speaker="narrator",
        portrait=None,
        text="推开沉重的铁滑门，行李车厢冷得像冰窖。木箱阴影间闪过一道极微弱的镁光灯蓝焰——一位裹着驼色风衣的年轻女子正敏捷地收起徕卡相机。",
        next="act2_cargo_02",
    )
    add(
        "act2_cargo_02",
        type="dialogue",
        act=2,
        scene="luggage_car",
        speaker="ruowei",
        portrait={"char": "ruowei", "expr": "smirk"},
        text="「别动，调查员先生。我是《晨钟报》的苏若微。」她吹散镜头上的白雾，嘴角一扬，「沈老先生邀我暗访国宝走私线，可惜我刚拍到暗格，就听见前面出命案了。」",
        next="act2_cargo_choice",
    )
    add(
        "act2_cargo_choice",
        type="choice",
        act=2,
        scene="luggage_car",
        speaker="zhou",
        portrait={"char": "ruowei", "expr": "serious"},
        text="苏若微手里握着《永乐霜河图》的关键底片，但她显然在掂量我的分量。",
        choices=[
            {
                "text": "亮出「零号加密电报」，与苏若微彻底交换情报并搜查修复箱",
                "tag": "深度结盟",
                "next": "act2_cargo_ally_01",
                "requiresEvidence": ["telegram_zero"],
                "setFlags": ["trust_ruowei", "done_cargo"],
            },
            {
                "text": "保持谨慎，仅向她索取调包照片，不贸然撬动乘客私人物品",
                "tag": "克制取证",
                "next": "act2_cargo_cautious",
                "setFlags": ["done_cargo"],
            },
        ],
    )
    add(
        "act2_cargo_ally_01",
        type="dialogue",
        act=2,
        scene="luggage_car",
        speaker="ruowei",
        portrait={"char": "ruowei", "expr": "smirk"},
        sfx="clue_found",
        gainEvidence=["smuggled_scroll"],
        text="看完电报编号，苏若微干脆地递来刚洗出的湿润底片：「爽快！送检木匣里的《霜河图》是临摹赝品，而顾长风便携修复箱的双层底板下，藏着横滨洋行的接货凭单。」",
        next="act2_cargo_ally_02",
    )
    add(
        "act2_cargo_ally_02",
        type="dialogue",
        act=2,
        scene="luggage_car",
        speaker="zhou",
        portrait={"char": "ruowei", "expr": "worried"},
        sfx="clue_found",
        gainEvidence=["piano_wire"],
        text="我顺势掀开顾长风的修复箱暗格——除了托纸与胶瓶，赫然躺着一卷 0.2 毫米黄铜细琴弦！断口处的弯折弧度与红木漆屑，和0号包厢门框上的划痕严丝合缝。",
        next="act2_cargo_ally_03",
    )
    add(
        "act2_cargo_ally_03",
        type="dialogue",
        act=2,
        scene="luggage_car",
        speaker="ruowei",
        portrait={"char": "ruowei", "expr": "serious"},
        text="苏若微压低声音补充：「还有一件事。刚才林晚晴经过连接走廊时，大衣袋里滑出一张东西，她慌忙捡回去，我认出那是大沽口明晨发船的头等舱船票。你去问问她吧。」",
        next="act2_wanqing_ticket_01",
    )
    add(
        "act2_wanqing_ticket_01",
        type="dialogue",
        act=2,
        scene="corridor",
        speaker="wanqing",
        portrait={"char": "wanqing", "expr": "tense"},
        sfx="clue_found",
        gainEvidence=["ticket_stub"],
        text="在结霜的车厢连接处，林晚晴终于缓缓摊开掌心——那张头等舱船票的购票人署名竟是「沈砚白」，夹着半瓣早已干枯的山茶花。",
        next="act2_wanqing_ticket_02",
    )
    add(
        "act2_wanqing_ticket_02",
        type="dialogue",
        act=2,
        scene="corridor",
        speaker="wanqing",
        portrait={"char": "wanqing", "expr": "soft"},
        text="「他说自己身陷漩涡，让我明日清晨登船南下。」她轻触船票折角，眼底浮起水光，「我原以为他只是又一次推开我……周先生，求你查清他真正想说的话。」",
        next="act2_hub",
    )
    add(
        "act2_cargo_cautious",
        type="dialogue",
        act=2,
        scene="luggage_car",
        speaker="ruowei",
        portrait={"char": "ruowei", "expr": "worried"},
        sfx="clue_found",
        gainEvidence=["smuggled_scroll"],
        text="苏若微挑了挑眉，只把那张《霜河图》调包照片拍进我手里：「行吧，按规矩办事的调查员。但提醒你一句——没有拿到机关实物，光凭照片可钉不死老谋深算的修复师。」",
        next="act2_hub",
    )

    # Transition Act 2 -> Act 3
    add(
        "act2_to_act3",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="narrator",
        portrait=None,
        sfx="gavel",
        text="凌晨四点半，头等沙龙车厢点亮了所有煤油吊灯。林晚晴、顾长风、程伯庸与苏若微围坐于绒面长桌四周，窗外暴风雪渐歇，霜河冰面泛起青灰微光。",
        next="act3_intro_02",
    )
    add(
        "act3_intro_02",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="zhou",
        portrait=None,
        text="「各位，距离铁道宪兵登车还有九十分钟。」我将零号证词轻放于桌面正中，「现在，让我们把每一句证词摆在灯光下——只要出现矛盾，我便出示证物当场戳穿。」",
        next="cx1_testimony",
    )

    # =========================================================================
    # ACT 3: 霜河对质 · Cross-Examination Climax (4 Testimony Rounds + Breaks + Verdict)
    # =========================================================================
    # ROUND 1: Cheng Boyong's blackout alibi
    add(
        "cx1_testimony",
        type="testimony",
        act=3,
        scene="salon_court",
        title="第一轮质询 · 车长的停电时间",
        subtitle="翻阅程伯庸的四句证词，在存在矛盾的陈述处点击「出示证物」",
        speaker="boyong",
        portrait={"char": "boyong", "expr": "stern"},
        statements=[
            {
                "text": "今晚暴风雪刮松了车厢外部电线，全车照明确实中断过整整十分钟。",
                "press": "「是蓄电池故障还是人为拉闸？」程伯庸沉声道：「检修箱有铅封，确是风雪所致。」",
            },
            {
                "text": "值班记录写得明明白白：停电是在零点零五分到零点十五分之间。",
                "press": "「车长，你敢保证十一点四十五分走廊里真的亮着灯吗？」他的喉结微微滚动，却硬着头皮点了头。",
                "contradiction": {
                    "acceptedEvidence": ["duty_log"],
                    "successNext": "cx1_break_01",
                    "hint": "检查车长室值班日志上被刮改的时间墨迹。",
                },
            },
            {
                "text": "除了那十分钟，头等走廊一直亮着煤油灯和顶灯，视野一览无余。",
                "press": "「也就是说，只要走廊停电，凶手就有十分钟的绝对黑夜可以行动。」程伯庸没有反驳。",
            },
            {
                "text": "零点二十分我们发现异常撞开包厢时，沈先生已经停止呼吸了。",
                "press": "「撞门时门栓是从内侧插死的，这一点林小姐和顾先生也都亲眼看见了。」",
            },
        ],
        wrongRebuttal="程伯庸皱起眉头：「周先生，这件证物和停电时间扯不上关系。若拿不出实证，请勿污蔑老朽渎职！」",
        failNext="act3_credibility_fail",
    )
    add(
        "cx1_break_01",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="zhou",
        portrait={"char": "boyong", "expr": "guarded"},
        sfx="objection",
        text="「且慢！你把值班日志上的『23:45—23:55』刮改成了『00:05—00:15』！」我将日志摊在吊灯下，底层蓝墨水的刮痕一览无余。",
        next="cx1_break_02",
    )
    add(
        "cx1_break_02",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="boyong",
        portrait={"char": "boyong", "expr": "relieved"},
        text="程伯庸沉默片刻，终究缓缓摘下车长帽：「……是我改的。十一点四十五分停电时，我替沈先生去车头暗箱转藏一只密匣。我怕惹祸上身才推后了时间，但我绝没有害他！」",
        next="cx1_break_03",
    )
    add(
        "cx1_break_03",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "calm"},
        text="顾长风立刻站起身，镜片后闪过一丝冷意：「既然停电提前到了十一点四十五分，那就更说明与我无关！周先生，请听听我的证词——死亡时间可是清清楚楚摆在桌上的！」",
        next="cx2_testimony",
    )

    # ROUND 2: Gu Changfeng's watch & framing Wanqing
    add(
        "cx2_testimony",
        type="testimony",
        act=3,
        scene="salon_court",
        title="第二轮质询 · 零点十二分的伪证",
        subtitle="顾长风试图把死亡时间钉死在 00:12 并嫁祸林晚晴，找出破绽",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "calm"},
        statements=[
            {
                "text": "十一点半之后我都在餐车核对古籍清单，没理由趁停电跑回卧铺车厢。",
                "press": "「十一点四十五分停电时，餐车里谁能为你作证？」他推了推眼镜：「黑灯瞎火的，大家各自坐着，难道你怀疑我摸黑行凶？」",
            },
            {
                "text": "更关键的是，老师书桌上的琥珀怀表摔碎停在了零点十二分——那才是他遇害的准确时刻！",
                "press": "「你凭什么断定怀表一定是遇害瞬间摔碎的？」顾长风冷笑：「指针停在00:12，还能自己长腿走不成？」",
                "contradiction": {
                    "acceptedEvidence": ["broken_watch"],
                    "successNext": "cx2_break_01",
                    "hint": "仔细回看琥珀怀表内壁的水雾与表冠调节齿刮痕。",
                },
            },
            {
                "text": "零点十分我正去餐车倒水，亲眼看见林晚晴小姐匆匆离开0号包厢走廊。",
                "press": "林晚晴冷声打断：「我只是去盥洗室取热水袋，连包厢门都没碰！」",
            },
            {
                "text": "桌上还留着她的唇印火漆信，谁有动机、谁有时间，难道还不够明白吗？",
                "press": "「一封未拆封的信，就能定一个人的死罪？」苏若微嗤笑了一声。",
            },
        ],
        wrongRebuttal="顾长风轻蔑一笑：「周先生，这可推翻不了零点十二分的铁证。你该不会是在替林小姐开脱吧？」",
        failNext="act3_credibility_fail",
    )
    add(
        "cx2_break_01",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="zhou",
        portrait={"char": "changfeng", "expr": "nervous"},
        sfx="objection",
        text="「怀表确实不会自己走，但凶手可以亲手拨快它！」我举起琥珀怀表，「表冠调节齿有新鲜划痕，表蒙内壁还凝着温差水雾——有人故意把表拨到 00:12 再砸碎，就是为了掩盖真正作案的 23:45 停电十分钟！」",
        next="cx2_break_02",
    )
    add(
        "cx2_break_02",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="wanqing",
        portrait={"char": "wanqing", "expr": "tense"},
        text="林晚晴眸光骤亮：「所以你刻意在零点十分记下我经过走廊，不过是顺水推舟，想拿一块伪造时间的怀表把我推上断头台！」",
        next="cx2_break_03",
    )
    add(
        "cx2_break_03",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "cornered"},
        text="顾长风额角渗出冷汗，却猛地拍案反扑：「一派胡言！就算作案时间在十一点四十五分又如何？0号包厢是从里面插死门栓的绝壁密室，凶手怎么可能进得了门，又在离开后从外面反锁？」",
        next="cx3_testimony",
    )

    # ROUND 3: The Locked Room Trick
    add(
        "cx3_testimony",
        type="testimony",
        act=3,
        scene="salon_court",
        title="第三轮质询 · 冻土密室的手法",
        subtitle="击破顾长风关于「门栓反锁无法从门外作案」的最后防线",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "cornered"},
        statements=[
            {
                "text": "0号包厢的窗户被冻雪封死，连一条缝隙都推不开，根本不可能从窗外逃离。",
                "press": "「确实，凶手走的从来不是窗户，而是正门。」",
            },
            {
                "text": "撞开包厢时，黄铜插销硬生生弯在门框里，证明人死时门是从内部锁死的。",
                "press": "「插销确实扣上了——可谁说扣上插销的手，一定留在房间里面？」顾长风脸色一僵。",
            },
            {
                "text": "既没人能穿过木门，也没任何工具能从走廊外面把内侧插销拉上——这就是密室！",
                "press": "「没有任何工具？」我盯着他微微蜷缩的手指，「修复古画的人，身上最不缺的就是细而坚韧的线材。」",
                "contradiction": {
                    "acceptedEvidence": ["piano_wire", "lock_scratch"],
                    "successNext": "cx3_break_01",
                    "hint": "出示能证明「门外拉动插销」的痕迹或细铜丝机关物证。",
                },
            },
            {
                "text": "既然连密室手法都解释不通，你们凭什么怀疑一直在餐车的我？",
                "press": "「别急，密室解开之后，下一个要解释的就是你手上的毒粉。」",
            },
        ],
        wrongRebuttal="顾长风冷汗未消却强硬反驳：「这东西能解开内侧插销的密室吗？周先生，推理不是凭空编故事！」",
        failNext="act3_credibility_fail",
    )
    add(
        "cx3_break_01",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="zhou",
        portrait={"char": "changfeng", "expr": "cold"},
        sfx="objection",
        text="「门框上沿和黄铜插销槽里，留着一道45度的新鲜金属细划痕！只要用一根 0.2 毫米的黄铜细琴弦兜住插销，从门缝上方轻轻一拉，就能在门外制造出天衣无缝的伪密室！」",
        next="cx3_break_02",
    )
    add(
        "cx3_break_02",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="boyong",
        portrait={"char": "boyong", "expr": "stern"},
        text="程伯庸霍然起身，将腰间钥匙拍在桌上：「而且晚宴时有人借撞翻红酒贴近我腰际，在我备用钥匙的齿缝里留下了蓝灰拓模蜂蜡——趁停电十分钟配匙进门、下毒、拔走铜丝，行云流水！」",
        next="cx3_break_03",
    )
    add(
        "cx3_break_03",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "cold"},
        text="顾长风彻底收起温润假面，声音冷得像车窗外的冰凌：「好一套精彩绝伦的猜想！可惜，你们没有任何东西能证明——下毒的人是我，更没理由说我动过老师的任何东西！」",
        next="cx4_testimony",
    )

    # ROUND 4: The Decisive Blow (Poison / Theft Motive)
    add(
        "cx4_testimony",
        type="testimony",
        act=3,
        scene="salon_court",
        title="最终质询 · 致命毒粉与杀意",
        subtitle="出示直指真凶的铁证，彻底击溃顾长风的心理防线",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "cold"},
        statements=[
            {
                "text": "老师是古籍大家，修复室里谁都接触过防蠹药片，凭苦杏仁味能怪到我头上？",
                "press": "「但在这趟白桦号上，除了沈先生，只有他的随行修复助手随身带着松烟胶与防蠹片。」",
            },
            {
                "text": "我在餐车里连一杯红茶都没端过，身上干干净净，绝不可能留下任何毒粉或茶渍！",
                "press": "「真的干干净净吗？」我缓缓伸手探入风衣口袋，「暖气片后面，可是藏不住东西的。」",
                "contradiction": {
                    "acceptedEvidence": ["cuff_stain", "smuggled_scroll", "tea_cup"],
                    "successNext": "cx4_break_01",
                    "hint": "出示将毒粉茶渍或调包阴谋与顾长风直接绑定的关键物证。",
                },
            },
            {
                "text": "我追随沈老师七年，替他护送《永乐霜河图》赴津，我有什么理由害他？",
                "press": "苏若微冷冷开口：「如果护送木匣里装的早就是赝品呢？」",
            },
            {
                "text": "没有亲手触碰的铁证，明天宪兵上车，我也只是个清白的门生。",
                "press": "「清白与否，交给这件证物来说话。」",
            },
        ],
        wrongRebuttal="顾长风嘴角勾起一丝冰冷笑意：「就凭这个？周先生，没有直指我的致命实证，你的推理到此为止了。」",
        failNext="act3_credibility_fail",
    )
    add(
        "cx4_break_01",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="zhou",
        portrait={"char": "changfeng", "expr": "cornered"},
        sfx="objection",
        text="「到此为止的是你的谎言！」我将关键证物重重拍在沙龙长桌上——松烟胶、氰盐防蠹晶粉、红茶渍与调包阴谋在雪白灯光下无所遁形，整节车厢瞬间鸦雀无声。",
        next="act3_accuse_choice",
    )

    # Final Accusation & Ending Router
    add(
        "act3_accuse_choice",
        type="choice",
        act=3,
        scene="salon_court",
        speaker="zhou",
        portrait=None,
        text="所有证词都已撕裂，霜河天际透出第一线鱼肚白。作为本案调查员，我必须正式指认杀害沈砚白的真凶，并作出最终决断。",
        choices=[
            {
                "text": "指认顾长风为真凶——证据确凿，将全部铁证移交宪兵",
                "tag": "铁证裁决",
                "next": "act3_verdict_gu_full",
                "requiresEvidence": ["cuff_stain", "smuggled_scroll", "piano_wire"],
                "hideIfLocked": True,
            },
            {
                "text": "指认顾长风为真凶——在宪兵登车前，先将显影的零号证词亲手交予林晚晴",
                "tag": "吻缄之约",
                "next": "act3_verdict_hidden",
                "requiresEvidence": [
                    "cuff_stain",
                    "smuggled_scroll",
                    "piano_wire",
                    "invisible_postscript",
                    "ticket_stub",
                ],
                "requiresFlags": ["decoded_kiss_seal", "trust_wanqing"],
                "hideIfLocked": True,
            },
            {
                "text": "指认顾长风嫌疑最大——但物证链仍有缺口，暂以走私疑犯移交宪兵",
                "tag": "审慎结案",
                "next": "act3_verdict_partial",
            },
            {
                "text": "指认林晚晴——唇印封缄与走廊目击仍是解不开的疑点",
                "tag": "转向指控",
                "next": "act3_wrong_wanqing",
            },
            {
                "text": "指认程伯庸——只有他握有备用铜钥并篡改了行车日志",
                "tag": "转向指控",
                "next": "act3_wrong_boyong",
            },
        ],
    )

    # =========================================================================
    # ENDING PATH 1: TRUE ENDING (3 nodes)
    # =========================================================================
    add(
        "act3_verdict_gu_full",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "cornered"},
        sfx="gavel",
        text="面对绣着「G」的染毒手帕、0.2毫米黄铜琴弦与《霜河图》夹层底片，顾长风终于颓然跌坐回扶手椅，金丝眼镜滑落在地摔得粉碎：「……老师太固执了！只要把画交出去，我们师徒后半辈子都衣食无忧……他为什么非要把真迹藏起来！」",
        next="act3_verdict_gu_full_02",
    )
    add(
        "act3_verdict_gu_full_02",
        type="dialogue",
        act=3,
        scene="dawn_station",
        speaker="narrator",
        portrait={"char": "ruowei", "expr": "serious"},
        text="清晨六点，暴风雪彻底停歇。铁道宪兵踏着齐膝积雪登上「白桦号」，将戴上手铐的顾长风押下车厢；程伯庸默默取出藏在车头暗箱里的《永乐霜河图》真迹，连同完整物证一并封存登记。",
        next="end_true",
    )
    add(
        "end_true",
        type="ending",
        act=3,
        scene="dawn_station",
        endingId="true_ending",
        speaker="zhou",
        portrait=None,
        sfx="ending_clear",
        text="朝阳刺破霜河上空的铅云，把白桦号漆黑的车身镀上一层琥珀金光。真凶伏法，国宝安然无恙，唯独那封未曾拆破的火漆信随卷宗封入了铁箱——有些未说出口的旧日情意，或许仍沉睡在蜡印之下，等待另一双懂得灯火的眼睛。",
        epilogue="【真结局 · 霜河破晓】\n你凭借严密的物证链与逻辑质询，完美破解了冬夜列车的伪密室投毒案，保住了《永乐霜河图》真迹。\n提示：若在餐车微烤火漆信显影、并取得林晚晴的信任与船票，可解锁隐藏结局《吻缄之约》。",
    )

    # =========================================================================
    # ENDING PATH 2: HIDDEN ENDING - SEALED WITH A KISS (4 nodes)
    # =========================================================================
    add(
        "act3_verdict_hidden",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "cornered"},
        sfx="gavel",
        text="染毒手帕、黄铜细琴弦、调包底片与钥匙蜂蜡——四道铁证如四颗铜钉，将顾长风彻底钉死在长桌前。他嘶哑着认罪伏法，被程伯庸与列车乘警当场反剪看押。",
        next="act3_verdict_hidden_02",
    )
    add(
        "act3_verdict_hidden_02",
        type="dialogue",
        act=3,
        scene="dawn_station",
        speaker="zhou",
        portrait={"char": "wanqing", "expr": "soft"},
        text="距离宪兵登车还有最后十分钟。霜河月台飘着细碎晴雪，我在寂静的车门阶前叫住了林晚晴，将那封已经显影的「零号证词」与完好无损的山茶唇印火漆轻轻放进她掌心。",
        next="act3_verdict_hidden_03",
    )
    add(
        "act3_verdict_hidden_03",
        type="dialogue",
        act=3,
        scene="dawn_station",
        speaker="wanqing",
        portrait={"char": "wanqing", "expr": "soft"},
        sfx="wax_seal",
        text="林晚晴看着信纸上浮现的瘦金体绝笔，一滴滚烫的泪落在大沽口船票边缘。她俯身将那枚暗红山茶火漆轻抵唇畔，低声道：「砚白，这一次，我不会再迟到了。山河故影，我替你带去春光里。」",
        next="end_hidden",
    )
    add(
        "end_hidden",
        type="ending",
        act=3,
        scene="dawn_station",
        endingId="hidden_ending",
        speaker="narrator",
        portrait=None,
        sfx="ending_clear",
        text="清晨六点零五分，南下的转乘汽笛在霜河谷口悠然拉响。真凶落网，真迹在苏若微与程伯庸的护送下稳妥归藏；月台尽头，一袭墨绿大衣的身影手握唇印封缄，迎着初升朝阳步入漫天金雪。",
        epilogue="【隐藏结局 · 吻缄之约（Sealed With A Kiss）】\n你不仅破解了完美密室与国宝调包案，更在灯火微温下读懂了沈砚白藏于唇印火漆之下的最后深情。\n所有十二件证物与四位角色的命运，在雪霁晨光中尽数圆融。",
    )

    # =========================================================================
    # ENDING PATH 3: PARTIAL TRUTH ENDING (3 nodes)
    # =========================================================================
    add(
        "act3_verdict_partial",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "cold"},
        text="「哈……果然如此。」顾长风整理好微乱的领带，眼神阴冷而笃定，「你们拿不出齐备的机关实物与毒证闭环，顶多以古画调包疑云请我去宪兵队喝杯茶——至于谋杀，法庭只认铁证。」",
        next="act3_verdict_partial_02",
    )
    add(
        "act3_verdict_partial_02",
        type="dialogue",
        act=3,
        scene="dawn_station",
        speaker="ruowei",
        portrait={"char": "ruowei", "expr": "worried"},
        text="宪兵最终以「涉嫌走私古物」暂扣了顾长风，却因密室与毒理证物链存在缺口，将沈砚白之死暂列为「悬案待查」。苏若微在月台上轻叹：「我们离彻底击穿他，只差最后一块拼图。」",
        next="end_partial",
    )
    add(
        "end_partial",
        type="ending",
        act=3,
        scene="dawn_station",
        endingId="partial_ending",
        speaker="zhou",
        portrait=None,
        sfx="ending_melancholy",
        text="列车在灰白的雪雾中缓缓驶离霜河铁桥。真凶虽未逍遥法外，却在卷宗留白处保留了翻案的缝隙。我攥紧手里的零号电报，深知这场冬夜博弈并未真正画上句点。",
        epilogue="【残缺真相 · 沉默的证人】\n你锁定了真正的幕后黑手，但未能凑齐「染毒手帕 + 调包底片 + 黄铜琴弦」三项决定性铁证，或选择了保守结案。\n提示：在第二幕彻底搜查餐车与行李车厢并选择深度结盟，即可打出铁证如山的真结局。",
    )

    # =========================================================================
    # ENDING PATH 4: MISDIRECTION BAD ENDING (4 nodes)
    # =========================================================================
    add(
        "act3_wrong_wanqing",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="wanqing",
        portrait={"char": "wanqing", "expr": "shocked"},
        sfx="ending_bad",
        text="林晚晴难以置信地退后半步，随即闭上双眼露出一抹凄冷笑意：「……原来连沈砚白最信任的周明澜，也宁愿相信一枚用来栽赃的唇印。」角落里，顾长风悄悄松开了紧攥的拳头。",
        next="act3_bad_epilogue",
    )
    add(
        "act3_wrong_boyong",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="boyong",
        portrait={"char": "boyong", "expr": "stern"},
        sfx="ending_bad",
        text="程伯庸苦笑一声，默默交出腰间铜钥匙：「老朽改日志确有私心，可若把我也当成真凶锁起来，今晚这节车厢里最该笑的人，怕是就要带着真画下车了。」",
        next="act3_bad_epilogue",
    )
    add(
        "act3_credibility_fail",
        type="dialogue",
        act=3,
        scene="salon_court",
        speaker="changfeng",
        portrait={"char": "changfeng", "expr": "cold"},
        sfx="ending_bad",
        text="「够了！」顾长风猛然起身打断了混乱的质询，「周先生接连出示毫不相干的物品，早已失去公信力！程车长，请封锁沙龙，等宪兵上车直接按『00:12 密室情杀』移交林晚晴吧！」",
        next="act3_bad_epilogue",
    )
    add(
        "act3_bad_epilogue",
        type="dialogue",
        act=3,
        scene="snow_exterior",
        speaker="narrator",
        portrait=None,
        text="凌晨五点半，就在众人忙着押解无辜者时，行李车厢后门悄然滑开。一道消瘦的身影拎着便携修复箱跃入雪幕，沿着霜河冰岸消失在黎明前最深的暗夜里。",
        next="end_bad",
    )
    add(
        "end_bad",
        type="ending",
        act=3,
        scene="snow_exterior",
        endingId="bad_ending",
        speaker="zhou",
        portrait=None,
        sfx="ending_bad",
        text="当我终于察觉餐车暖气片后的异样时，站台只剩下一串被风雪迅速填平的脚印。桌上的琥珀怀表静静停在 00:12，仿佛在无声嘲讽这场被彻底误导的冬夜审判。",
        epilogue="【错判结局 · 永冻之列车】\n推理失误或错指无辜者，让真凶趁乱携走线索脱逃。\n提示：善用「追问」功能锁定每轮证词的破绽，并对照证物笔记里的细节再行出示。",
    )

    story = {
        "meta": meta,
        "characters": characters,
        "scenes": scenes,
        "evidence": evidence,
        "endings": endings,
        "nodes": nodes,
    }
    return story


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    story = build_story()
    json_path = DATA_DIR / "story.json"
    bundle_path = DATA_DIR / "story-bundle.js"

    json_text = json.dumps(story, ensure_ascii=False, indent=2)
    json_path.write_text(json_text + "\n", encoding="utf-8")

    bundle_text = (
        "// Auto-generated offline fallback bundle from data/story.json\n"
        "window.__STORY_DATA__ = "
        + json.dumps(story, ensure_ascii=False)
        + ";\n"
    )
    bundle_path.write_text(bundle_text, encoding="utf-8")

    print(
        f"Built {json_path.name}: {len(story['nodes'])} nodes, "
        f"{len(story['evidence'])} evidence items, "
        f"{len(story['characters'])} cast entries, "
        f"{len(story['endings'])} endings."
    )


if __name__ == "__main__":
    main()
