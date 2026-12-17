#!/usr/bin/env python3
"""Build the 15-page full-viewport exhibition site 《滴水有兽》 (deck edition).

Run from the project root:  python build_site.py
Every page is a horizontal deck of 1-2 full-screen plates; no page relies on vertical page scrolling.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent

PAGES = [
    dict(n=0, slug="home", file="index.html", chapter="序章", chapter_en="PROLOGUE", nav="序厅 · 滴水有兽", nav_en="PROLOGUE", title="滴水有兽", en="GUARDIANS OF THE EAVES", theme="dark", screens=2, desc="《滴水有兽》是一场关于闽南古厝滴水兽的数字展览：15 个页面、切页式展陈，从缘起、形谱、匠心到回响，重新认识屋檐上的守望者。"),
    dict(n=1, slug="yuanqi", file="pages/yuanqi.html", chapter="第一章 · 缘起", chapter_en="ORIGIN", nav="一滴水的远行", nav_en="A DROP’S JOURNEY", title="一滴水的远行", en="A DROP’S JOURNEY", theme="dark", screens=2, desc="从排水护檐的实用之需，到下南洋带来的西式构造，再到闽南吉祥想象，认识滴水兽如何在红砖古厝与番仔楼上落地生根。"),
    dict(n=2, slug="jiguan", file="pages/jiguan.html", chapter="第二章 · 形谱", chapter_en="ATLAS", nav="屋檐上的机关", nav_en="THE WATER LOGIC", title="屋檐上的机关", en="THE WATER LOGIC", theme="light", screens=2, desc="以剖面示意拆解滴水兽的排水原理：承接瓦面雨水、经兽身导流、从兽口吐水，让水远离墙面与檐下木构。"),
    dict(n=3, slug="tupu", file="pages/tupu.html", chapter="第二章 · 形谱", chapter_en="ATLAS", nav="百兽图谱", nav_en="SIX KEEPERS", title="百兽图谱", en="SIX KEEPERS", theme="dark", screens=1, desc="金鱼、醒狮、麒麟、猛虎、瑞象、石榴——六种常见的滴水兽造型与吉祥寓意，点击任一兽形可展开纹样细节。"),
    dict(n=4, slug="jinyu", file="pages/jinyu.html", chapter="第二章 · 形谱", chapter_en="ATLAS", nav="金鱼 · 年年有余", nav_en="GOLDFISH", title="金鱼", en="GOLDFISH", theme="red", screens=2, desc="鱼形是闽南滴水兽中最常见的身影。从圆眼、漏斗口到扇形尾，读懂金鱼滴水兽如何把“年年有余”藏进雨水里。"),
    dict(n=5, slug="xingshi", file="pages/xingshi.html", chapter="第二章 · 形谱", chapter_en="ATLAS", nav="醒狮 · 迎福纳祥", nav_en="LION", title="醒狮", en="LION", theme="light", screens=2, desc="醒狮滴水兽以卷云般的鬃毛、张开的阔口与前探的爪子守在檐角，寄托着迎福纳祥、镇宅守护的心愿。"),
    dict(n=6, slug="qilin", file="pages/qilin.html", chapter="第二章 · 形谱", chapter_en="ATLAS", nav="麒麟 · 麒麟送子", nav_en="QILIN", title="麒麟", en="QILIN", theme="dark", screens=2, desc="龙头、鳞身、蹄足与火焰状鬣毛合成一只麒麟滴水兽，承载驱邪纳祥与麒麟送子的祝愿。"),
    dict(n=7, slug="huxiang", file="pages/huxiang.html", chapter="第二章 · 形谱", chapter_en="ATLAS", nav="虎与象 · 一勇一新", nav_en="TIGER & ELEPHANT", title="一勇，一新", en="COURAGE & RENEWAL", theme="light", screens=2, desc="虎守当下，象迎将来。虎形滴水兽寓意勇敢无畏，象形滴水兽寄托万象更新的祝愿。"),
    dict(n=8, slug="caomu", file="pages/caomu.html", chapter="第二章 · 形谱", chapter_en="ATLAS", nav="草木入兽 · 多籽多福", nav_en="BOTANICAL", title="草木入兽", en="FRUIT, FLOWER, BEAST", theme="light", screens=2, desc="屋檐不只收留动物，石榴、寿桃、佛手与菊花也能成为滴水兽的主角，把多籽多福、延年益寿的愿望刻在檐角。"),
    dict(n=9, slug="shouyi", file="pages/shouyi.html", chapter="第三章 · 匠心", chapter_en="CRAFT", nav="由泥成兽 · 手作四步", nav_en="MADE BY HAND", title="由泥成兽", en="MADE BY HAND", theme="dark", screens=2, desc="从起稿、塑形、赋色到上檐，了解灰塑、剪瓷、琉璃与水泥等不同材质如何塑造一只滴水兽。"),
    dict(n=10, slug="sewen", file="pages/sewen.html", chapter="第三章 · 匠心", chapter_en="CRAFT", nav="色与纹 · 古厝语法", nav_en="COLOUR & PATTERN", title="色与纹", en="A LOCAL GRAMMAR", theme="light", screens=2, desc="老墙红、檐炭、石灰白、冷铁灰与雨青灰，以及鱼鳞、水波、卷云、回纹、莲瓣五种再设计纹样，构成滴水兽的视觉语法。"),
    dict(n=11, slug="zhongxi", file="pages/zhongxi.html", chapter="第三章 · 匠心", chapter_en="CRAFT", nav="中西之间 · 南洋归来", nav_en="CROSSROADS", title="中西之间", en="FROM NANYANG, HOME", theme="dark", screens=2, desc="西式滴水嘴兽的构造思路，与闽南瑞兽信仰、红砖白石审美在番仔楼上相遇，长成滴水兽的独特面孔。"),
    dict(n=12, slug="huixiang", file="pages/huixiang.html", chapter="第四章 · 回响", chapter_en="AFTERLIFE", nav="今日守望 · 继续吐水", nav_en="STILL ON THE EAVES", title="今日守望", en="STILL ON THE EAVES", theme="light", screens=2, desc="当现代排水系统隐入墙内，滴水兽为何仍留在檐上？从修复、再设计到持续记录，看传统如何在今日继续吐水。"),
    dict(n=13, slug="ditu", file="pages/ditu.html", chapter="第四章 · 回响", chapter_en="AFTERLIFE", nav="寻兽地图 · 抬头方法", nav_en="FIELD NOTES", title="寻兽地图", en="HOW TO LOOK UP", theme="dark", screens=2, desc="三条闽南寻兽线索：泉州中山路骑楼、晋江梧林传统村落与石狮古厝群落，并附看兽四式，学会在檐角发现滴水兽。"),
    dict(n=14, slug="weiting", file="pages/weiting.html", chapter="第四章 · 回响", chapter_en="AFTERLIFE", nav="尾厅 · 与兽同檐", nav_en="EPILOGUE", title="与兽同檐", en="UNDER THE SAME EAVES", theme="red", screens=2, desc="《滴水有兽》尾厅：下次路过古厝，记得抬头。附内容参考、图像说明与再遇六兽的入口。"),
]

NAV_GROUPS = [
    ("序章 · 序厅", "PROLOGUE", [0]),
    ("第一章 · 缘起", "I / ORIGIN", [1]),
    ("第二章 · 形谱", "II / ATLAS", [2, 3, 4, 5, 6, 7, 8]),
    ("第三章 · 匠心", "III / CRAFT", [9, 10, 11]),
    ("第四章 · 回响", "IV / AFTERLIFE", [12, 13, 14]),
]

WATERMARKS = {0: "檐", 1: "雨", 2: "水", 3: "兽", 4: "余", 5: "守", 6: "麟", 7: "勇", 8: "榴", 9: "泥", 10: "纹", 11: "合", 12: "修", 13: "寻", 14: "檐"}


def esc(text: str) -> str:
    return str(text).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def nav_path(idx: int, prefix: str) -> str:
    return f"{prefix}index.html" if idx == 0 else f"{prefix}{PAGES[idx]['file']}"


def source_note(text: str) -> str:
    return f'<p class="source-note"><span aria-hidden="true"></span>{text}</p>'


def seal(text: str, cls: str = "") -> str:
    extra = f" {cls}" if cls else ""
    return f'<span class="seal-stamp{extra}" aria-hidden="true">{text}</span>'


def tape(text: str, cls: str = "") -> str:
    extra = f" {cls}" if cls else ""
    return f'<span class="tape{extra}" aria-hidden="true">{text}</span>'


def motif_svg(kind: str, cls: str = "") -> str:
    """Linear motif vectors used in the pattern library, detail plates and modal."""
    extra = f' class="{cls}"' if cls else ""
    open_tag = f'<svg{extra} viewBox="0 0 120 120" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round">'
    close = "</g></svg>"
    if kind == "scale":
        arcs = ""
        for row in range(5):
            for col in range(-1, 6):
                x = col * 26 + (13 if row % 2 else 0)
                y = 8 + row * 22
                arcs += f'<path d="M{x} {y} q13 23 26 0"/>'
        return open_tag + arcs + close
    if kind == "wave":
        return open_tag + (
            '<path d="M4 28c12-18 24-18 36 0s24 18 36 0 24-18 36 0"/>'
            '<path d="M8 54c12-18 24-18 36 0s24 18 36 0 24-18 32 0"/>'
            '<path d="M4 80c12-18 24-18 36 0s24 18 36 0 24-18 36 0"/>'
            '<path d="M24 103c20-12 48-12 74 0"/><path d="M44 112c12-6 28-6 40 0"/>'
        ) + close
    if kind == "cloud":
        return open_tag + (
            '<path d="M23 86c-18-4-16-28 2-30 0-18 25-24 36-10 12-12 33-2 31 15 16 2 18 24 3 29"/>'
            '<path d="M42 62c0-11 15-13 18-3 2 7-6 12-11 7"/>'
            '<path d="M77 69c9-4 15 4 11 10"/>'
            '<path d="M20 100h78"/><path d="M36 110h46"/>'
        ) + close
    if kind == "fret":
        return open_tag + (
            '<path d="M10 108V14h100v82H28V32h64v46H46V50h28v10"/>'
            '<path d="M10 108h100"/>'
        ) + close
    if kind == "lotus":
        return open_tag + (
            '<path d="M60 100C48 82 46 56 60 28c14 28 12 54 0 72Z"/>'
            '<path d="M58 100C40 88 26 68 26 48c22 10 34 28 34 52Z"/>'
            '<path d="M62 100c18-12 32-32 32-52-22 10-34 28-34 52Z"/>'
            '<path d="M60 102C36 98 18 86 8 72c24-2 42 8 52 30Z"/>'
            '<path d="M60 102c24-4 42-16 52-30-24-2-42 8-52 30Z"/>'
            '<path d="M28 106h64"/><path d="M8 112h104"/>'
        ) + close
    if kind == "flame":
        return open_tag + (
            '<path d="M60 108C42 106 32 92 36 76c3-11 14-15 17-28 13 10 20 23 17 37 6-6 7-15 6-23 15 12 17 34 3 45"/>'
            '<path d="M60 100c-6-9-2-18 5-26 1 11 8 17 4 26"/>'
        ) + close
    if kind == "horn":
        return open_tag + (
            '<path d="M18 94c5-27 22-45 44-56-6 17-6 33 3 46-13-7-25-5-35 6"/>'
            '<path d="M76 98c-5-25-21-43-43-55 6 17 6 33-2 46 13-7 25-5 34 6"/>'
            '<path d="M28 105h64"/>'
        ) + close
    if kind in ("eye", "mouth", "tail", "paw"):
        art = {
            "eye": '<circle cx="50" cy="52" r="28"/><circle cx="50" cy="52" r="15"/><circle cx="50" cy="52" r="4.5" fill="currentColor" stroke="none"/><path d="M20 30c16-12 42-14 62-2"/><path d="M26 82c14 8 34 8 48 0"/>',
            "mouth": '<path d="M12 44h62c12 0 18 10 14 22-4 12-18 16-30 12L26 66C16 62 10 54 12 44Z"/><path d="M14 44c18 8 38 8 58 0"/><path d="M40 66c12 2 24 0 34-6"/><path d="M22 82c6 6 14 10 22 10"/>',
            "tail": '<path d="M50 88C40 68 28 48 18 26c18 2 30 14 34 34 4-20 16-32 32-34-2 20-10 40-20 54"/><path d="M50 88V56"/><path d="M36 44c4 14 8 26 14 38"/><path d="M64 44c-4 14-8 26-14 38"/>',
            "paw": '<path d="M24 58c-2-13 8-23 22-23 16 0 28 11 30 26 2 12-8 20-22 20H42c-10 0-17-8-18-23Z"/><path d="M28 34c0-8 12-8 12 0 0 6-12 6-12 0Z"/><path d="M44 24c0-8 12-8 12 0 0 6-12 6-12 0Z"/><path d="M61 30c1-8 13-6 11 2-1 6-12 4-11-2Z"/><path d="M38 66c8 4 18 4 26 0"/>',
        }[kind]
        return (
            f'<svg{extra} viewBox="0 0 120 120" aria-hidden="true" focusable="false">'
            '<g transform="scale(1.2)" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">'
            + art + close
        )
    return open_tag + close


def icon_svg(kind: str) -> str:
    """Illustrative icons for the botanical page."""
    open_tag = '<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
    close = "</g></svg>"
    if kind == "pomegranate":
        return open_tag + (
            '<path d="M50 28c-19-1-31 14-31 31 0 17 12 27 31 27s31-10 31-27c0-17-12-32-31-31Z"/>'
            '<path d="M41 28l-3-11 8 6 4-9 4 9 8-6-3 11"/>'
            '<path d="M37 59c8 12 18 12 26 0"/><circle cx="43" cy="68" r="4"/><circle cx="55" cy="68" r="4"/><circle cx="49" cy="78" r="4"/>'
        ) + close
    if kind == "peach":
        return open_tag + (
            '<path d="M50 87C27 77 17 59 22 42c5-16 21-21 28-10 7-11 23-6 28 10 5 17-5 35-28 45Z"/>'
            '<path d="M50 32c0-11 7-18 19-20-1 11-7 18-19 20Z"/>'
            '<path d="M50 38c-8 15-8 31 0 44"/>'
        ) + close
    if kind == "citron":
        return open_tag + (
            '<path d="M51 88C35 86 28 72 30 54c1-13 4-27 8-35 3-5 9-3 9 4v18c0-16 2-28 6-32 5-4 10 1 9 8l-2 24c2-14 6-24 10-25 5-2 8 4 6 11l-6 26c5-9 10-14 14-14 5 1 5 7 2 13-8 16-19 32-35 36Z"/>'
            '<path d="M41 62c5 8 12 11 22 9M37 75c8 6 19 7 32 1"/>'
        ) + close
    if kind == "chrysanthemum":
        petals = "".join(
            f'<ellipse cx="50" cy="29" rx="8" ry="19" transform="rotate({a} 50 50)"/>'
            for a in (0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330)
        )
        return open_tag + petals + (
            '<circle cx="50" cy="50" r="11"/><circle cx="50" cy="50" r="4"/>'
            '<path d="M50 72v21M50 86c8-3 13-8 15-15M50 90c-8-3-13-7-15-13"/>'
        ) + close
    return open_tag + close


def head(page: dict, prefix: str) -> str:
    is_home = page["n"] == 0
    title = "滴水有兽 — 闽南古厝滴水兽数字展" if is_home else f'{page["title"]} · 滴水有兽'
    favicon = (
        "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
        "%3Crect width='64' height='64' fill='%237a2e27'/%3E"
        "%3Ctext x='32' y='45' font-size='36' text-anchor='middle' fill='%23e8e2d5' font-family='serif'%3E滴%3C/text%3E%3C/svg%3E"
    )
    n = page["n"]
    total = len(PAGES)
    next_idx = (n + 1) % total
    prev_href = "" if n == 0 else nav_path(n - 1, prefix)
    prev_label = "" if n == 0 else PAGES[n - 1]["nav"]
    next_href = nav_path(next_idx, prefix)
    next_label = "序厅 · 滴水有兽" if next_idx == 0 else PAGES[next_idx]["nav"]
    next_kind = "home" if next_idx == 0 else "page"
    return f'''<!DOCTYPE html>
<html lang="zh-CN" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{esc(page["desc"])}">
  <meta name="theme-color" content="#141312">
  <link rel="icon" href="{favicon}">
  <script>document.documentElement.classList.replace('no-js', 'js');</script>
  <link rel="stylesheet" href="{prefix}css/style.css">
</head>
<body class="theme--{page["theme"]} page--{page["slug"]} deck veil-enter" data-page="{n}" data-slug="{page["slug"]}" data-root="{prefix}" data-prev-href="{prev_href}" data-prev-label="{esc(prev_label)}" data-next-href="{next_href}" data-next-label="{esc(next_label)}" data-next-kind="{next_kind}" data-screens="{page["screens"]}">
  <a class="skip-link" href="#main">跳到主要内容</a>

  <div class="page-veil" aria-hidden="true">
    <div class="veil__panel veil__panel--ink"></div>
    <div class="veil__panel veil__panel--red"></div>
    <div class="veil__mark">
      <strong>滴水有兽</strong>
      <i></i>
      <small data-veil-label>{page["chapter"]} · {page["nav"]}</small>
    </div>
  </div>

  <div class="ambient" aria-hidden="true">
    <div class="ambient__bg"></div>
    <span class="ambient__char">{WATERMARKS[n]}</span>
    <img class="ambient__eave" src="{prefix}assets/deco-eave.png" alt="">
    <img class="ambient__tiles" src="{prefix}assets/deco-tile-row.png" alt="">
    <img class="ambient__cloud" src="{prefix}assets/deco-cloud-band.png" alt="">
    <div class="ambient__rain">{'<i></i>' * 8}</div>
    <div class="ambient__vignette"></div>
  </div>

  <div id="page-shell">
'''


def topbar(page: dict, prefix: str) -> str:
    home = nav_path(0, prefix)
    return f'''    <header class="topbar">
      <button class="menu-toggle" type="button" aria-controls="site-drawer" aria-expanded="false" aria-label="打开目录">
        <span></span><span></span><span></span>
      </button>
      <a class="brand" href="{home}" aria-label="滴水有兽 · 返回序厅" data-veil-label="序厅 · 滴水有兽">
        <span class="brand__seal" aria-hidden="true">滴</span>
        <span class="brand__text"><strong>滴水有兽</strong><small>GUARDIANS OF THE EAVES</small></span>
      </a>
      <div class="topbar__meta"><span>闽南古厝滴水兽数字展</span><i></i><span>{page["chapter"]}</span></div>
      <div class="topbar__count" aria-label="第 {page["n"] + 1:02d} 页，共 15 页"><span>{page["n"] + 1:02d}</span><small>/ 15</small></div>
    </header>
'''


def deck_bar(page: dict, prefix: str) -> str:
    count = page["screens"]
    dots = "".join(
        f'<button class="deck-dot{" is-active" if i == 0 else ""}" type="button" data-deck-to="{i}" aria-label="第 {i + 1} 屏"{" aria-current=\"true\"" if i == 0 else ""}></button>'
        for i in range(count)
    )
    dots_cls = "deck-dots deck-dots--single" if count == 1 else "deck-dots"
    return f'''    <footer class="deck-bar" aria-label="切页导航">
      <div class="deck-bar__inner">
        <span class="deck-bar__hint"><b>← →</b> 或滚轮切页</span>
        <div class="{dots_cls}" role="group" aria-label="本页屏数">{dots}</div>
        <div class="deck-count" aria-live="polite"><strong data-deck-current>01</strong><span>/</span><span data-deck-total>{count:02d}</span></div>
        <div class="deck-actions">
          <button class="deck-btn deck-btn--prev" type="button" data-deck-prev><b aria-hidden="true">←</b><span data-deck-prev-text>上一页</span></button>
          <button class="deck-btn deck-btn--next" type="button" data-deck-next><span data-deck-next-text>下一屏</span><b aria-hidden="true">→</b></button>
        </div>
      </div>
    </footer>
    <aside class="page-rail" aria-hidden="true"><span>{page["chapter_en"]}</span><i></i><span>{page["n"] + 1:02d} / 15</span></aside>
  </div>
'''


def drawer(page: dict, prefix: str) -> str:
    groups_html = []
    for label, en, ids in NAV_GROUPS:
        items = []
        for idx in ids:
            p = PAGES[idx]
            href = nav_path(idx, prefix)
            current = ' aria-current="page"' if p["n"] == page["n"] else ""
            items.append(
                f'<li><a class="drawer__link" href="{href}" data-veil-label="{esc(p["title"])}"{current}>'
                f'<span class="drawer__num">{p["n"] + 1:02d}</span>'
                f'<span class="drawer__item"><span class="drawer__item-title">{p["nav"]}</span><span class="drawer__en">{p["nav_en"]}</span></span>'
                f'<span class="drawer__arrow" aria-hidden="true">→</span></a></li>'
            )
        groups_html.append(
            f'<div class="drawer__group"><p class="drawer__group-label"><i></i>{label}<span lang="en">{en}</span></p>'
            f'<ul class="drawer__list">{"".join(items)}</ul></div>'
        )
    return f'''  <div class="drawer-overlay" data-drawer-close></div>
  <aside class="drawer" id="site-drawer" aria-hidden="true" aria-label="展览目录">
    <div class="drawer__head">
      <div class="drawer__title">
        <small>EXHIBITION INDEX · 15 ROOMS</small>
        <h2>展览目录</h2>
      </div>
      <button class="drawer__close" type="button" aria-label="关闭目录"></button>
    </div>
    <nav class="drawer__nav" aria-label="展览章节">
      {"".join(groups_html)}
    </nav>
    <div class="drawer__foot">
      <img class="drawer__cloud" src="{prefix}assets/deco-cloud-band.png" alt="" aria-hidden="true">
      <div class="drawer__foot-row"><strong>雨落百年，兽守一方。</strong><span>15 ROOMS · 01 RAIN</span></div>
    </div>
  </aside>
'''


def modal_and_tail(prefix: str) -> str:
    return f'''  <div class="pattern-modal" id="pattern-modal" aria-hidden="true">
    <div class="pattern-modal__backdrop" data-modal-close></div>
    <section class="pattern-modal__dialog" role="dialog" aria-modal="true" aria-labelledby="modal-title">
      <button class="modal-close" type="button" data-modal-close aria-label="关闭纹样弹窗"></button>
      <div class="modal__art">
        <span class="modal__index" id="modal-index">01 / 07</span>
        <div class="modal__ring" aria-hidden="true"></div>
        <img id="modal-img" src="{prefix}assets/beast-goldfish.png" alt="金鱼造型滴水兽插画" width="900" height="900">
        <span class="modal__art-hint">纹样观察 · 再设计提炼</span>
      </div>
      <div class="modal__content">
        <img class="modal__cloud" src="{prefix}assets/deco-cloud-band.png" alt="" aria-hidden="true">
        <p class="eyebrow" id="modal-en">GOLDFISH · THE SURPLUS KEEPER</p>
        <div class="modal__title-row">
          <h2 id="modal-title">金鱼</h2>
          <span class="modal__seal" id="modal-seal" aria-hidden="true">余</span>
        </div>
        <p class="modal__alias" id="modal-alias">年年有余</p>
        <p class="modal__desc" id="modal-desc"></p>
        <div class="modal__divider"><span></span><i>纹样拆解</i><span></span></div>
        <div class="modal__motifs" id="modal-motifs"></div>
        <div class="modal__note"><span>观察提示</span><p id="modal-tip"></p></div>
        <div class="modal__foot">
          <button class="modal-nav" id="modal-prev" type="button" aria-label="上一只滴水兽">← 上一兽</button>
          <div class="modal__palette" id="modal-palette" aria-label="用色"></div>
          <button class="modal-nav" id="modal-next" type="button" aria-label="下一只滴水兽">下一兽 →</button>
        </div>
      </div>
    </section>
  </div>

  <div class="grain" aria-hidden="true"></div>
  <script src="{prefix}js/main.js" defer></script>
</body>
</html>
'''


def page_index(n: int) -> str:
    return f'<div class="page-index rv"><span>{n:02d}</span><small>/ 15</small></div>'


def detail_cards(items: list[dict], red: int | None = None, icons: bool = False) -> str:
    out = []
    for i, it in enumerate(items):
        art = f'<span class="detail-icon">{it["icon"]}</span>' if icons else f'<span class="detail-glyph">{it["glyph"]}</span>'
        cls = "detail-card detail-card--red" if red == i else "detail-card"
        out.append(
            f'<article class="{cls} rv" style="--i:{i}">'
            f'<span class="detail-card__idx">{i + 1:02d}</span>'
            f'<div class="detail-card__art">{art}</div>'
            f'<div class="detail-card__body"><h3>{it["title"]}<small>{it["en"]}</small></h3><p>{it["text"]}</p></div>'
            f'</article>'
        )
    return "\n        ".join(out)


def detail_screen(screen_index: int, label: str, eyebrow: str, title_html: str, note: str, cards_html: str,
                  beast: str, cta: str, source_text: str, extra_cls: str = "") -> str:
    extra = f" {extra_cls}" if extra_cls else ""
    return f'''<section class="screen detail-screen{extra}" data-screen="{screen_index}" aria-label="{label}">
        <div class="screen__inner detail-layout">
          <header class="detail-head">
            <div class="rv"><p class="eyebrow">{eyebrow}</p><h2 class="section-title">{title_html}</h2></div>
            <p class="detail-head__note rv" style="--i:1">{note}</p>
          </header>
          <div class="detail-grid">
        {cards_html}
          </div>
          <div class="detail-foot rv">
            <p class="detail-foot__cta"><button class="btn btn--primary btn--sm beast-trigger" type="button" data-beast="{beast}">{cta} <span aria-hidden="true">◎</span></button></p>
            {source_note(source_text)}
          </div>
        </div>
      </section>'''


def atlas_card(idx: int, key: str) -> str:
    p = PAGES[3 + idx]
    data = {
        "yulong": ("鱼龙", "鱼龙变化", "余", "YULONG"),
        "goldfish": ("金鱼", "年年有余", "鱼", "GOLDFISH"),
        "lion": ("醒狮", "迎福纳祥", "狮", "LION"),
        "qilin": ("麒麟", "麒麟送子", "麟", "QILIN"),
        "tiger": ("猛虎", "勇敢无畏", "虎", "TIGER"),
        "elephant": ("瑞象", "万象更新", "象", "ELEPHANT"),
        "pomegranate": ("石榴", "多籽多福", "榴", "POMEGRANATE"),
    }[key]
    name, meaning, glyph, en = data
    img = "hero-beast.png" if key == "yulong" else ("beast-goldfish.png" if key == "goldfish" else f"beast-{key}.png")
    red = " atlas-card--red" if idx in (0, 5) else ""
    return (
        f'<button class="atlas-card{red} beast-trigger rv" type="button" data-beast="{key}" style="--i:{idx}">'
        f'<span class="atlas-card__art"><img src="../assets/{img}" alt="{name}造型滴水兽插画" width="900" height="900" loading="lazy"></span>'
        f'<span class="atlas-card__body">'
        f'<span class="atlas-card__top"><span class="atlas-card__num">{idx + 1:02d}</span><span class="atlas-card__en">{en}</span></span>'
        f'<span class="atlas-card__name">{name}<em>{meaning}</em></span>'
        f'<span class="atlas-card__open">拆解纹样 <i aria-hidden="true">↗</i></span>'
        f'</span>'
        f'<span class="atlas-card__glyph" aria-hidden="true">{glyph}</span>'
        f'</button>'
    )


# @@PAGES_A2@@

def body_home(prefix: str) -> str:
    cards = [
        ("I", "CHAPTER I · 01—02", "缘起", "从排水护檐的实用之需，到南洋归来的文化相遇。", nav_path(1, prefix), "一滴水的远行", "chapter-card--red"),
        ("II", "CHAPTER II · 03—09", "形谱", "金鱼、醒狮、麒麟、猛虎、瑞象与草木，各自带着一句吉祥话。", nav_path(2, prefix), "屋檐上的机关", ""),
        ("III", "CHAPTER III · 10—12", "匠心", "泥、瓷、釉与水泥，四道工序，五色五纹，一场中西相遇。", nav_path(9, prefix), "由泥成兽", ""),
        ("IV", "CHAPTER IV · 13—15", "回响", "234 只滴水兽的今天，一张寻兽地图，和一次抬头。", nav_path(12, prefix), "今日守望", ""),
    ]
    chapter_html = "\n          ".join(
        f'<a class="chapter-card {cls} rv" style="--i:{i}" href="{href}" data-veil-label="{label}">'
        f'<span class="chapter-card__roman">{roman}</span><span class="chapter-card__label">{lab}</span>'
        f'<span class="chapter-card__title">{title}</span><span class="chapter-card__desc">{desc}</span>'
        f'<span class="chapter-card__arrow" aria-hidden="true">→</span></a>'
        for i, (roman, lab, title, desc, href, label, cls) in enumerate(cards)
    )
    return f'''      <section class="screen screen--hero is-active" data-screen="0" aria-label="序厅 · 主视觉">
        <div class="screen__inner hero-grid">
          <div class="hero-copy">
            <p class="eyebrow rv">闽南古厝滴水兽数字展 <span>· 15 页展陈</span></p>
            <h1 class="hero-title rv" style="--i:1" id="hero-title">
              <span class="hero-title__line">滴水</span>
              <span class="hero-title__line hero-title__line--indent">有<em>兽</em></span>
            </h1>
            <p class="hero-en rv" style="--i:2">GUARDIANS <i>of the</i> EAVES</p>
            <p class="hero-lede rv" style="--i:3">雨从瓦当落下，在兽口汇聚成线。<br>它们蹲在檐角，替一座房子接住百年的雨。</p>
            <div class="hero-actions rv" style="--i:4">
              <a class="btn btn--primary" href="{nav_path(1, prefix)}" data-veil-label="一滴水的远行">进入展览 <span aria-hidden="true">→</span></a>
              <button class="btn btn--soft beast-trigger" type="button" data-beast="yulong">触摸主视觉 <span aria-hidden="true">◎</span></button>
            </div>
            <div class="hero-chapterline rv" style="--i:5" aria-label="展览四章">
              <span><b>I</b>缘起</span><span><b>II</b>形谱</span><span><b>III</b>匠心</span><span><b>IV</b>回响</span>
            </div>
          </div>
          <div class="hero-stage rv" style="--i:2">
            <div class="hero-stage__halo" aria-hidden="true"></div>
            <span class="hero-stage__seal" aria-hidden="true">檐<br>下</span>
            <span class="hero-stage__label" aria-hidden="true">主视觉 / 鱼龙<br><b>YULONG · 2026</b></span>
            <button class="beast-btn hero-beast beast-trigger" type="button" data-beast="yulong" aria-label="查看鱼龙主视觉的纹样细节">
              <img src="{prefix}assets/hero-beast.png" alt="鱼龙造型滴水兽主视觉：墨色鱼身、龙吻、老墙红斑驳肌理与上扬燕尾" width="1200" height="1200" fetchpriority="high">
            </button>
            <span class="stage-hint" aria-hidden="true"><i></i>轻触兽身 · 拆解纹样</span>
          </div>
        </div>
        <img class="screen__shards screen__shards--home" src="{prefix}assets/deco-brick-shards.png" alt="" aria-hidden="true">
      </section>

      <section class="screen" data-screen="1" aria-label="序 · 展览引言与四章入口">
        <div class="screen__inner home-intro">
          <div class="intro-top">
            <div class="intro-statement">
              <p class="eyebrow rv">序 / PROLOGUE</p>
              <h2 class="rv" style="--i:1">它不是一尊雕塑。<br>它是屋檐的<em>排水口</em>，<br>也是家的<em>护身符</em>。</h2>
            </div>
            <div class="intro-copy rv" style="--i:2">
              <p>在闽南，雨水从不只是天气。红砖古厝与番仔楼的屋角，常蹲着一只只张口的小兽——鱼、狮、麒麟、虎、象，甚至石榴与寿桃。人们叫它“滴水兽”，也叫它“雨漏”。</p>
              <p>雨天，水从兽口倾泻而下，护住一面墙；晴天，它们便安静地伏在檐上，把吉祥话刻进瓦影里。本展以 15 个页面，从一滴水出发，重新认识这位屋檐上的守望者。</p>
            </div>
          </div>
          <div class="intro-stats rv" style="--i:3" aria-label="展览概览">
            <div><strong>15</strong><span>页展陈</span></div>
            <div><strong>06</strong><span>种常见兽形</span></div>
            <div><strong>04</strong><span>道手作工序</span></div>
            <div><strong>01</strong><span>场不停的雨</span></div>
          </div>
          <nav class="chapter-grid" aria-label="四章入口">
          {chapter_html}
          </nav>
        </div>
        <img class="screen__shards" src="{prefix}assets/deco-brick-shards.png" alt="" aria-hidden="true">
      </section>'''


def body_yuanqi(prefix: str) -> str:
    steps = [
        ("01", "实用之需", "DRAIN &amp; PROTECT", "承接瓦面雨水，把它送出墙外，保护檐下木构与红砖立面。所谓“守护”，最初是一件很具体的事。"),
        ("02", "南洋之风", "FROM NANYANG", "下南洋的华侨返乡置业，西式滴水嘴兽的构造思路随番仔楼而来，与本地匠作相遇。"),
        ("03", "吉祥之愿", "MEANING &amp; WISH", "兽形慢慢替代了素面出水口：鱼寓有余，狮寓纳福，麒麟寓祥瑞。实用构件从此有了表情。"),
    ]
    steps_html = "\n          ".join(
        f'<article class="fact-card rv" style="--i:{i}"><span class="fact-card__num">{num}</span>'
        f'<h3>{title}<small>{en}</small></h3><p>{text}</p></article>'
        for i, (num, title, en, text) in enumerate(steps)
    )
    source = "参考：福建省人民政府门户网站《留住文脉，古街更添新韵》（2024-06-28）；东南网泉州频道《重要的排水构件滴水兽 守护闽南人家的精灵》（2022-03-11）；中国国家地理《这里的房子上面长出了“鱼”》（2026-10-28）。"
    return f'''      <section class="screen is-active" data-screen="0" aria-label="一滴水的远行">
        <div class="screen__inner origin-grid">
          <div class="origin-copy">
            {page_index(2)}
            <p class="eyebrow rv" style="--i:1">第一章 · 缘起 / ORIGIN</p>
            <h1 class="display rv" style="--i:2">一滴水的<br><em>远行</em></h1>
            <p class="lede rv" style="--i:3">它从瓦面出发，穿过檐口，最后从一张兽嘴里落下。滴水兽的故事，先是一道水路，然后才是一个吉祥的愿望。</p>
            <div class="origin-keys rv" style="--i:4">
              <span><b>01</b>实用之需</span><span><b>02</b>南洋之风</span><span><b>03</b>吉祥之愿</span>
            </div>
          </div>
          <figure class="origin-figure rv" style="--i:2">
            <span class="origin-figure__back" aria-hidden="true"></span>
            <img src="{prefix}assets/eave-scene.jpg" alt="雨云下的闽南红砖古厝屋檐与滴水兽插画，艺术化再现" width="1920" height="1080">
            {tape("第一章 · 缘起", "tape--on-image")}
            {seal("雨漏", "origin-figure__stamp")}
            <figcaption><span>古厝屋檐 · 艺术化再现</span><span>EAVE, REIMAGINED</span></figcaption>
          </figure>
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="雨漏与三重缘由">
        <div class="screen__inner origin-story">
          <aside class="story-aside rv">
            <span class="story-aside__kicker">另一个名字 / ALIAS</span>
            <strong class="story-aside__title">雨<br>漏</strong>
            <p>闽南人对滴水兽的另一个称呼。一个“漏”字，先说尽了它的本职。</p>
            <img class="story-aside__tiles" src="{prefix}assets/deco-tile-row.png" alt="" aria-hidden="true">
          </aside>
          <div class="story-main">
            <p class="lead rv">闽南多雨。屋檐若没有出水口，雨水便会顺着椽头倒灌、沿墙而下，日复一日地侵蚀木构与红砖。</p>
            <p class="body rv" style="--i:1">于是，工匠把排水口做在了屋檐最显眼的位置：让它探出墙外，张口朝下，把水送得远一点，再远一点。滴水兽因此而生——先是一件建筑构件，然后才慢慢长成一张张有表情的脸。</p>
            <p class="body rv" style="--i:2">在侨乡建设浪潮中，下南洋的华侨返乡置业，西式滴水嘴兽的构造思路随番仔楼一起到来。它与闽南的红砖、白石、瑞兽信仰相遇，最终成为今天我们在檐角看见的模样。</p>
            <div class="origin-steps">
          {steps_html}
            </div>
            <div class="quote-strip rv">
              <span class="quote-mark" aria-hidden="true">“</span>
              <div><blockquote>滴水无言，吐水有声。</blockquote><cite>—— 关于滴水兽的民间概括</cite></div>
            </div>
            {source_note(source)}
          </div>
        </div>
      </section>'''


def body_jiguan(prefix: str) -> str:
    steps = [
        ("01", "瓦面集水", "CATCH", "雨水落在倾斜的瓦面上，顺着瓦垄向檐口汇聚。瓦当与滴水瓦让水集中到固定的出水点，而不是四处乱流。"),
        ("02", "兽身导流", "GUIDE", "瓦面下的空隙与兽身内的孔道把水引入滴水兽。兽身的腹腔就像一小段暗渠，让水顺着既定的方向走。"),
        ("03", "兽口吐水", "SPOUT", "水从兽口吐出，被送到离墙更远的位置。张口的角度与探出的长度，决定了水能否避开檐下木构与红砖墙面。"),
        ("04", "护檐守墙", "PROTECT", "水被送走，檐口免受倒灌，墙面少了冲刷，屋里的日子也就多一分安稳。所谓“守家”，原来是这样落地的。"),
    ]
    tabs = "".join(
        f'<button class="mech-tab{" is-active" if i == 0 else ""}" type="button" data-mech-step="{i}" data-title="{title}" data-en="{en}" data-text="{text}" aria-pressed="{"true" if i == 0 else "false"}"><span>{num}</span>{title}</button>'
        for i, (num, title, en, text) in enumerate(steps)
    )
    source = "参考：东南网泉州频道、福建省人民政府门户网站关于闽南滴水兽排水构件与工艺的公开报道。本页为常见排水原理示意，具体建筑的水路构造因做法而异。"
    facts = [
        ("01", "位置 / WHERE", "屋角 · 檐口", "常见于砖石古厝与番仔楼的檐角出水处，成排或成组出现。位置高、探出墙外，才能借重力把水送远。", "位"),
        ("02", "方向 / WHICH WAY", "口朝外，身顺水", "兽口多朝外或斜向下，使水流越过檐下；兽身与瓦垄、孔道方向一致，水才不会倒灌进木构。", "向"),
        ("03", "做法 / HOW", "因材而异", "灰塑、剪瓷、陶与水泥，材质不同，内孔与外壳的做法也不同。有的先塑后开孔，有的以模具成形再拼接。", "材"),
    ]
    facts_html = "\n          ".join(
        f'<article class="fact-large rv" style="--i:{i}"><span class="fact-large__num">{num}</span><span class="fact-large__tag">{tag}</span>'
        f'<h3>{title}</h3><p>{text}</p><span class="fact-large__glyph" aria-hidden="true">{glyph}</span></article>'
        for i, (num, tag, title, text, glyph) in enumerate(facts)
    )
    return f'''      <section class="screen is-active" data-screen="0" aria-label="排水原理互动示意">
        <div class="screen__inner mech-layout">
          <header class="screen-head screen-head--row">
            <div class="screen-head__lead">
              {page_index(3)}
              <div class="rv" style="--i:1"><p class="eyebrow">第二章 · 形谱 / ATLAS</p><h1 class="display display--md">屋檐上的机关</h1></div>
            </div>
            <p class="lede lede--sm rv" style="--i:2">先接住，再送走。兽只是水路最后一副面孔。点击右侧四步，看看一滴水怎样穿过它。</p>
          </header>
          <div class="mechanism">
            <div class="mech-stage rv" style="--i:1">
              <div class="mech-stage__head"><span>剖面示意 / SECTION</span><span>点击右侧步骤 · 高亮对应水路</span></div>
              <div class="mechanism__diagram">
<svg class="diagram" viewBox="0 0 600 520" role="img" aria-labelledby="diagram-title diagram-desc">
  <title id="diagram-title">滴水兽排水原理剖面示意</title>
  <desc id="diagram-desc">瓦面雨水汇集到檐口，经滴水兽兽身导流，从兽口喷出，远离墙面。</desc>
  <text x="40" y="42" class="diagram-small">RAIN / 瓦面集水</text>
  <text x="40" y="60" class="diagram-small">雨滴落在倾斜瓦面上，沿瓦垄向檐口汇聚</text>
  <text x="320" y="212" class="diagram-small">兽身导流</text>
  <text x="320" y="230" class="diagram-small">内部孔道把水引向兽口</text>
  <text x="430" y="330" class="diagram-small">兽口吐水</text>
  <text x="430" y="348" class="diagram-small">水流被送离墙面</text>
  <text x="40" y="392" class="diagram-small">护檐守墙</text>
  <text x="40" y="410" class="diagram-small">檐下木构与红砖墙免受冲刷</text>
  <g class="mech-part" data-mech-part="0">
    <path d="M70 150 L410 88 L436 116 L96 178 Z" class="diagram-roof"/>
    <path d="M88 168 L432 106" class="diagram-edge"/>
    <path d="M118 186 L438 128" class="diagram-tile-line"/>
    <circle cx="136" cy="126" r="4.5" class="water-drop"/><circle cx="184" cy="114" r="4.5" class="water-drop"/>
    <circle cx="232" cy="104" r="4.5" class="water-drop"/><circle cx="286" cy="95" r="4.5" class="water-drop"/>
    <circle cx="342" cy="85" r="4.5" class="water-drop"/><circle cx="394" cy="76" r="4.5" class="water-drop"/>
    <path d="M160 106 L196 154 M212 97 L250 146 M268 87 L306 136 M324 77 L364 126" class="water-flow water-flow--down"/>
    <circle cx="404" cy="112" r="7" class="water-drop"/><circle cx="396" cy="132" r="6" class="water-drop"/>
  </g>
  <g class="mech-part" data-mech-part="1">
    <path d="M392 234 C388 188, 422 158, 456 168 C480 176, 490 198, 486 228" class="beast-body"/>
    <path d="M416 226 C426 200, 454 190, 472 204" class="beast-detail"/>
    <circle cx="462" cy="186" r="5" class="beast-eye"/>
    <path d="M394 134 C410 150, 420 168, 416 196" class="water-flow water-flow--body"/>
    <path d="M405 144 C418 160, 425 176, 422 204" class="water-flow water-flow--body water-flow--thin"/>
  </g>
  <g class="mech-part" data-mech-part="2">
    <path d="M480 214 C506 212, 524 224, 530 244 L508 252 C502 240, 492 234, 480 234 Z" class="beast-mouth"/>
    <path d="M516 246 C548 268, 552 310, 530 352 C516 380, 490 400, 460 414" class="water-flow water-flow--spout"/>
    <path d="M504 256 C530 278, 534 310, 514 344" class="water-flow water-flow--spout water-flow--thin"/>
    <circle cx="536" cy="300" r="5" class="water-drop"/><circle cx="520" cy="356" r="5.5" class="water-drop"/>
    <circle cx="486" cy="394" r="4.5" class="water-drop"/><circle cx="456" cy="422" r="4" class="water-drop"/>
  </g>
  <g class="mech-part" data-mech-part="3">
    <path d="M96 300 L110 300 L110 420 L96 420 Z" class="diagram-wall"/>
    <path d="M124 286 L138 286 L138 420 L124 420 Z" class="diagram-wall diagram-wall--back"/>
    <path d="M84 286 L148 270 L150 286 L86 302 Z" class="diagram-eave"/>
    <path d="M70 448 C210 436, 360 438, 556 450" class="diagram-ground"/>
    <path d="M406 448 C452 428, 500 428, 548 448" class="diagram-puddle"/>
    <path d="M86 318 L86 410 M150 300 L150 410" class="diagram-wall-line"/>
  </g>
</svg>
              </div>
              <div class="mech-stage__foot"><span>剖面原理示意 · 非具体构件比例</span><span>RAIN → ROOF → CHANNEL → SPOUT → AWAY</span></div>
            </div>
            <div class="mech-panel rv" style="--i:2">
              <div class="mech-tabs" role="group" aria-label="排水四步">{tabs}</div>
              <div class="mech-copy" data-mech-number="01">
                <span class="mech-copy__num" data-mech-num>01</span>
                <h2 data-mech-title>瓦面集水<small data-mech-en>CATCH</small></h2>
                <p data-mech-text>{steps[0][3]}</p>
                <div class="mech-copy__note"><span aria-hidden="true">●</span>当前高亮：瓦面集水。点击其它步骤切换。</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="位置、方向与做法">
        <div class="screen__inner facts-layout">
          <header class="screen-head screen-head--row">
            <div class="rv"><p class="eyebrow">水路之外 / BESIDE THE CHANNEL</p><h2 class="display display--md">位置、朝向、做法，<br>决定它如何工作。</h2></div>
            <p class="lede lede--sm rv" style="--i:1">同一个“排水”的念头，落到不同的屋角，会长出不同的样子。</p>
          </header>
          <div class="facts-grid">
          {facts_html}
          </div>
          <div class="facts-foot rv">
            <img class="facts-foot__cloud" src="{prefix}assets/deco-cloud-band.png" alt="" aria-hidden="true">
            {source_note(source)}
          </div>
        </div>
      </section>'''


def body_tupu(prefix: str) -> str:
    keys = ["yulong", "goldfish", "lion", "qilin", "tiger", "elephant"]
    cards = "\n        ".join(atlas_card(i, k) for i, k in enumerate(keys))
    source = "参考：中国国家地理、福建省人民政府门户网站、东南网、石狮日报关于滴水兽常见造型与寓意的公开报道。形象为本展重新绘制，非逐只临摹。"
    return f'''      <section class="screen is-active" data-screen="0" aria-label="六种滴水兽图谱">
        <div class="screen__inner atlas-layout">
          <div class="atlas-head">
            <div class="atlas-head__left">
              {page_index(4)}
              <div class="rv" style="--i:1"><p class="eyebrow">第二章 · 形谱 / ATLAS</p><h1 class="display display--md">百兽图谱</h1></div>
            </div>
            <p class="lede lede--sm rv" style="--i:2">六张最容易在檐角相遇的面孔。它们不是全部，却各自带着一句说不出口的吉祥话。点击任一兽形，拆开它的纹样。</p>
            <button class="btn btn--primary btn--sm rv" style="--i:3" type="button" data-random-beast>随机遇一兽 <span aria-hidden="true">◎</span></button>
          </div>
          <div class="atlas-grid">
        {cards}
          </div>
          <div class="atlas-foot rv">
            <p><strong>不知道先看哪一只？</strong>把选择交给一场雨——点击“随机遇一兽”，看看它今天想告诉你什么。</p>
            {source_note(source)}
          </div>
        </div>
      </section>'''


def body_jinyu(prefix: str) -> str:
    cards = detail_cards([
        dict(icon=motif_svg("eye"), title="圆眼", en="ROUND EYE", text="外凸而圆，像被雨水洗亮的玻璃珠。圆眼既让鱼看起来有精神，也在檐下光影里形成最醒目的一点。"),
        dict(icon=motif_svg("mouth"), title="漏斗口", en="FUNNEL MOUTH", text="张开的兽口被做成漏斗形，口沿厚实、内腔收窄，雨水在口部聚成一束，再被送离墙面。"),
        dict(icon=motif_svg("tail"), title="扇形尾", en="FAN TAIL", text="尾鳍像一把小小的扇子向外展开，在红砖底上留下一块流动的暗影，也让整只鱼的重心更稳。"),
    ], red=1, icons=True)
    source = "参考：中国国家地理《这里的房子上面长出了“鱼”》；泉州晚报《带上童真问号 解锁世遗之城》。鱼形寓意“年年有余”，是闽南滴水兽中最普遍的造型之一。"
    return f'''      <section class="screen is-active" data-screen="0" aria-label="金鱼滴水兽">
        <div class="screen__inner feature-grid page--jinyu">
          <div class="feature-visual rv">
            <span class="feature-watermark" aria-hidden="true">余</span>
            <div class="feature-halo" aria-hidden="true"></div>
            {tape("形谱 04 · 鱼形 / GOLDFISH", "tape--tag")}
            <button class="beast-btn feature-beast beast-trigger" type="button" data-beast="goldfish" aria-label="查看金鱼滴水兽的纹样细节">
              <img src="{prefix}assets/beast-goldfish.png" alt="金鱼造型滴水兽插画：圆眼、漏斗口、扇形尾，灰蓝釉面与老墙红残彩" width="900" height="900" fetchpriority="high">
            </button>
            <span class="stage-hint"><i></i>点击鱼身 · 看鳞与尾</span>
          </div>
          <div class="feature-copy">
            <p class="eyebrow rv">第二章 · 形谱 / GOLDFISH</p>
            <h1 class="feature-title rv" style="--i:1"><span>金鱼</span><em>年年有余</em></h1>
            <p class="lede rv" style="--i:2">鱼，是滴水兽里最常见的身影。它离不开水，而屋檐最不缺的，就是雨。</p>
            <p class="body rv" style="--i:3">圆腹纳福，鳞片如瓦，张开的兽口把雨水汇成一束。人们把“年年有余”的愿望，交给一条永远游在墙上的鱼——雨越多，它越像在活。</p>
            <div class="feature-meta rv" style="--i:4"><span><b>04</b>形谱</span><span><b>红</b>老墙红点睛</span><span><b>鳞</b>圆腹叠鳞</span></div>
          </div>
        </div>
      </section>
{detail_screen(1, "金鱼 · 圆眼、漏斗口与扇形尾", "形谱 · 细看 / CLOSER LOOK", "三件要紧的事", "把一条鱼拆开，只剩三件要紧的事：怎么看，怎么接水，怎么收尾。", cards, "goldfish", "展开金鱼纹样", source, "page--jinyu-detail")}'''


def body_xingshi(prefix: str) -> str:
    cards = detail_cards([
        dict(icon=motif_svg("cloud"), title="卷云鬃", en="CLOUD MANE", text="一圈圈卷起的鬃毛，像被风吹开的云。蓬松的轮廓让威武的狮子多了一点喜气，也让檐角显得更热闹。"),
        dict(icon=motif_svg("mouth"), title="阔口", en="WIDE MOUTH", text="嘴张得大而方正，内壁留出一个斜坡，雨水从喉部滑出。狮口既要威猛，也必须是一只好用的排水口。"),
        dict(icon=motif_svg("paw"), title="按檐爪", en="PAW ON THE EAVE", text="前爪向前探出，紧紧按住檐口，像随时准备跳下去。这个动作把“镇宅守护”从一句口号变成了姿态。"),
    ], red=0, icons=True)
    source = "参考：福建省人民政府门户网站、中国国家地理、东南网关于醒狮滴水兽“迎福纳祥”“镇宅守护”等寓意的公开报道。"
    return f'''      <section class="screen is-active" data-screen="0" aria-label="醒狮滴水兽">
        <div class="screen__inner feature-grid feature-grid--flip page--xingshi">
          <div class="feature-visual rv">
            <span class="feature-watermark" aria-hidden="true">守</span>
            <div class="feature-halo feature-halo--red" aria-hidden="true"></div>
            {tape("形谱 05 · 狮形 / LION", "tape--tag")}
            {seal("纳福", "feature-seal")}
            <button class="beast-btn feature-beast beast-trigger" type="button" data-beast="lion" aria-label="查看醒狮滴水兽的纹样细节">
              <img src="{prefix}assets/beast-lion.png" alt="醒狮造型滴水兽插画：卷云鬃毛、阔口、前爪按住瓦檐，灰白石质与红色残彩" width="900" height="900" fetchpriority="high">
            </button>
            <span class="stage-hint"><i></i>点击狮身 · 看鬃与爪</span>
          </div>
          <div class="feature-copy">
            <p class="eyebrow rv">第二章 · 形谱 / LION</p>
            <h1 class="feature-title rv" style="--i:1"><span>醒狮</span><em>迎福纳祥</em></h1>
            <p class="lede rv" style="--i:2">它不是庙门口那种威严的石狮，更像一只刚睡醒的狮子：鬃毛蓬松，阔口大张，爪子还按着檐口。</p>
            <p class="body rv" style="--i:3">龙生九子，狮守一门。匠人把民间的瑞狮信仰安在檐角，让它张口迎水，也迎福。所谓醒狮，醒的不只是狮子，是新年的那股劲儿。</p>
            <div class="feature-meta rv" style="--i:4"><span><b>05</b>形谱</span><span><b>卷</b>卷云鬃</span><span><b>守</b>镇宅纳福</span></div>
          </div>
        </div>
      </section>
{detail_screen(1, "醒狮 · 卷云鬃、阔口与按檐爪", "形谱 · 细看 / CLOSER LOOK", "威武，也要好用", "醒狮的每一处夸张，最后都要落回一件事：接住雨，把它送走。", cards, "lion", "展开醒狮纹样", source, "page--xingshi-detail")}'''


def body_qilin(prefix: str) -> str:
    cards = detail_cards([
        dict(icon=motif_svg("horn"), title="双角", en="TWIN HORNS", text="角从额顶向后上方伸出，分叉的轮廓让它在屋檐剪影里一眼可辨。角既像龙，也像鹿，是麒麟身份最直接的记号。"),
        dict(icon=motif_svg("scale"), title="叠鳞", en="LAYERED SCALES", text="身上的鳞片层层相压，像瓦片，也像水波。它提醒人们：这只瑞兽从檐上来，与屋瓦和雨水是同一件事。"),
        dict(icon=motif_svg("flame"), title="焰鬃", en="FLAME MANE", text="鬃毛被处理成向上窜的火焰形，带有驱邪的意味。雨水从焰鬃间滑落，反而更衬出那一点跳动的力气。"),
    ], red=2, icons=True)
    source = "参考：福建省人民政府门户网站、东南网、中国国家地理关于麒麟滴水兽“驱邪纳祥”“麒麟送子”等寓意的公开报道。"
    return f'''      <section class="screen is-active" data-screen="0" aria-label="麒麟滴水兽">
        <div class="screen__inner feature-grid page--qilin">
          <div class="feature-visual qilin-visual rv">
            <span class="feature-watermark" aria-hidden="true">麟</span>
            <div class="qilin-disc" aria-hidden="true"></div>
            {seal("祥瑞", "qilin-seal")}
            {tape("形谱 06 · 麟形 / QILIN", "tape--tag")}
            <button class="beast-btn feature-beast beast-trigger" type="button" data-beast="qilin" aria-label="查看麒麟滴水兽的纹样细节">
              <img src="{prefix}assets/beast-qilin.png" alt="麒麟造型滴水兽插画：双角、层叠鳞身、火焰状鬃毛与蹄足，深灰釉面与老墙红残彩" width="900" height="900" fetchpriority="high">
            </button>
            <span class="stage-hint"><i></i>点击麟身 · 看角与鳞</span>
          </div>
          <div class="feature-copy">
            <p class="eyebrow rv">第二章 · 形谱 / QILIN</p>
            <h1 class="feature-title rv" style="--i:1"><span>麒麟</span><em>麒麟送子</em></h1>
            <p class="lede rv" style="--i:2">龙头、鳞身、蹄足、焰状鬃毛。人间并不存在的动物，被安放在屋檐上，替人看守最朴素的心愿。</p>
            <p class="body rv" style="--i:3">麒麟是祥瑞的集大成者：角像鹿，鳞像鱼，尾像牛，蹄像马。它不争不斗，却带着一种温和的威严。古人相信，麒麟出现的地方，会有好消息发生。</p>
            <div class="feature-meta rv" style="--i:4"><span><b>06</b>形谱</span><span><b>焰</b>火焰鬃</span><span><b>瑞</b>驱邪纳祥</span></div>
          </div>
        </div>
      </section>
{detail_screen(1, "麒麟 · 双角、叠鳞与焰鬃", "形谱 · 细看 / CLOSER LOOK", "角、鳞、焰，拼出一只瑞兽", "把想象中的动物说清楚，靠的是这些熟悉的零件。", cards, "qilin", "展开麒麟纹样", source, "page--qilin-detail")}'''


def body_huxiang(prefix: str) -> str:
    source = "参考：东南网泉州频道《重要的排水构件滴水兽 守护闽南人家的精灵》；泉州晚报关于“老虎代表勇敢无畏，大象代表万象更新”的报道。"
    return f'''      <section class="screen is-active" data-screen="0" aria-label="猛虎与瑞象">
        <div class="screen__inner duo-layout">
          <header class="screen-head screen-head--center">
            <p class="eyebrow rv">第二章 · 形谱 / TIGER &amp; ELEPHANT</p>
            <h1 class="display display--md rv" style="--i:1">一勇，<em>一新</em></h1>
            <p class="lede lede--sm rv" style="--i:2">虎守当下，象迎将来。两种性格，站在同一道檐口。点击任一兽形，展开它身上的纹样。</p>
          </header>
          <div class="duo-grid">
            <button class="duo-panel duo-panel--tiger beast-trigger rv" type="button" data-beast="tiger" style="--i:0" aria-label="查看猛虎滴水兽的纹样细节">
              <span class="duo-panel__top"><span class="duo-panel__num">01</span><span class="duo-panel__tag">勇敢 / COURAGE</span></span>
              <span class="duo-panel__glyph" aria-hidden="true">勇</span>
              <span class="duo-panel__copy">
                <span class="duo-panel__title">猛虎<em>勇敢无畏</em></span>
                <span class="duo-panel__desc">短耳、圆眼、刀刻般的条纹。它蹲在檐口，身体压低，爪子前探，把“敢”字写在最显眼的地方。</span>
                <span class="duo-panel__open">拆解纹样 <i aria-hidden="true">↗</i></span>
              </span>
              <span class="duo-panel__img"><img src="{prefix}assets/beast-tiger.png" alt="猛虎造型滴水兽插画：短耳圆眼、虎纹、前爪探出" width="900" height="900" loading="lazy"></span>
            </button>
            <button class="duo-panel duo-panel--elephant duo-panel--red beast-trigger rv" type="button" data-beast="elephant" style="--i:1" aria-label="查看瑞象滴水兽的纹样细节">
              <span class="duo-panel__top"><span class="duo-panel__num">02</span><span class="duo-panel__tag">更新 / RENEWAL</span></span>
              <span class="duo-panel__glyph" aria-hidden="true">新</span>
              <span class="duo-panel__copy">
                <span class="duo-panel__title">瑞象<em>万象更新</em></span>
                <span class="duo-panel__desc">大耳舒展，长鼻垂落，背上像驮着一小片屋瓦。它不凶猛，只用稳稳的步子，把新岁的第一天迈出去。</span>
                <span class="duo-panel__open">拆解纹样 <i aria-hidden="true">↗</i></span>
              </span>
              <span class="duo-panel__img"><img src="{prefix}assets/beast-elephant.png" alt="瑞象造型滴水兽插画：大耳长鼻，背上驮着瓦片" width="900" height="900" loading="lazy"></span>
            </button>
          </div>
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="守住已有迎接新生">
        <div class="screen__inner duo-second">
          <div class="duo-quote rv">
            <img class="duo-quote__cloud" src="{prefix}assets/deco-cloud-band.png" alt="" aria-hidden="true">
            <span class="quote-mark" aria-hidden="true">“</span>
            <blockquote>守住已有，<br>迎接新生。</blockquote>
            <p class="duo-quote__note">一年到头，不过这两件事。</p>
            {seal("檐中双愿", "duo-quote__seal")}
          </div>
          <div class="duo-notes">
            <p class="lead rv">虎与象，一个向内收，一个向外展。把它们放在同一页，是因为檐角从来不只一种愿望：既要镇得住风雨，也要迎得来新岁。</p>
            <div class="contrast-grid">
              <article class="contrast-card rv">
                <span class="contrast-card__glyph" aria-hidden="true">勇</span>
                <div><h3>猛虎 · 向内收<small>COURAGE</small></h3><p>短耳压低，前爪按住檐口，把“敢”字落在最贴近墙面的地方。</p></div>
              </article>
              <article class="contrast-card contrast-card--red rv" style="--i:1">
                <span class="contrast-card__glyph" aria-hidden="true">新</span>
                <div><h3>瑞象 · 向外展<small>RENEWAL</small></h3><p>大耳舒展，长鼻垂落，背上驮着屋瓦，像把新岁的第一步迈出去。</p></div>
              </article>
            </div>
            <div class="detail-foot rv">
              <p class="detail-foot__cta">
                <button class="btn btn--soft btn--sm beast-trigger" type="button" data-beast="tiger">再看猛虎 <span aria-hidden="true">◎</span></button>
                <button class="btn btn--soft btn--sm beast-trigger" type="button" data-beast="elephant">再看瑞象 <span aria-hidden="true">◎</span></button>
              </p>
              {source_note(source)}
            </div>
          </div>
        </div>
      </section>'''


def body_caomu(prefix: str) -> str:
    source = "参考：东南网泉州频道、石狮日报、泉州晚报关于滴水兽植物题材（石榴、寿桃、佛手、菊花等）的公开报道。"
    bots = [
        ("peach", "寿桃", "延年益寿", "饱满的桃形与尖尖的桃尖，把长寿的愿望说得圆润。", False),
        ("citron", "佛手", "多福之手", "像手掌一样张开的果实，谐音“福”，也像在向人招手。", False),
        ("chrysanthemum", "菊花", "清净长久", "层层花瓣向外舒展，秋意与长寿的愿望一起留在檐上。", False),
    ]
    bot_cards = "".join(
        f'<article class="bot-card rv" style="--i:{i + 1}"><span class="bot-card__num">{i + 2:02d}</span>'
        f'<span class="bot-card__icon">{icon_svg(key)}</span><h3>{name}<em>{meaning}</em></h3><p>{text}</p></article>'
        for i, (key, name, meaning, text, _) in enumerate(bots)
    )
    return f'''      <section class="screen is-active" data-screen="0" aria-label="草木入兽">
        <div class="screen__inner botanical-layout">
          <header class="screen-head screen-head--row">
            <div class="screen-head__lead">
              {page_index(9)}
              <div class="rv" style="--i:1"><p class="eyebrow">第二章 · 形谱 / BOTANICAL</p><h1 class="display display--md">草木入兽</h1></div>
            </div>
            <p class="lede lede--sm rv" style="--i:2">屋檐不只收留动物。果实与花朵也被请上檐角，替一个家把心愿说出口。</p>
          </header>
          <div class="botanical-grid">
            <button class="botanical-main beast-trigger rv" type="button" data-beast="pomegranate" aria-label="查看石榴造型滴水兽的纹样细节">
              <span class="botanical-main__head"><span>09 / 石榴 · POMEGRANATE</span><span>01</span></span>
              <span class="botanical-main__disc" aria-hidden="true"></span>
              <span class="botanical-main__img"><img src="{prefix}assets/beast-pomegranate.png" alt="石榴造型滴水兽插画：饱满果皮、顶部花萼小冠与两侧卷叶" width="900" height="900" fetchpriority="high"></span>
              <span class="botanical-main__copy">
                <span class="botanical-main__name">石榴<em>多籽多福</em></span>
                <span class="botanical-main__desc">饱满的果皮裂开一道吐水口，顶部花萼像一顶小冠，两侧卷叶像展开的翼。籽粒越多，福气越满。</span>
              </span>
            </button>
            <aside class="botanical-side rv" style="--i:1">
              <p class="eyebrow">草木入檐 / FRUIT &amp; FLOWER</p>
              <h2>花木不说话，<br>却把心愿<em>结成了果</em>。</h2>
              <p class="body">匠人把石榴、寿桃、佛手与菊花的形状安在檐角，让果实与花也替一座房子说话。</p>
              <img class="botanical-side__art" src="{prefix}assets/deco-botanical.png" alt="" aria-hidden="true">
              <span class="stage-hint"><i></i>点击石榴 · 拆解花萼与榴籽</span>
            </aside>
          </div>
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="石榴、寿桃、佛手与菊花">
        <div class="screen__inner bot-index">
          <header class="screen-head screen-head--row">
            <div class="rv"><p class="eyebrow">四时草木 / FOUR BOTANICALS</p><h2 class="display display--md">把果实与花，<em>安在檐角</em>。</h2></div>
            <p class="lede lede--sm rv" style="--i:1">石榴、寿桃、佛手、菊花——四种植物的形状，各带一句吉祥话。</p>
          </header>
          <div class="bot-cards">
            <button class="bot-card bot-card--red beast-trigger rv" type="button" data-beast="pomegranate">
              <span class="bot-card__num">01</span><span class="bot-card__icon">{icon_svg("pomegranate")}</span>
              <h3>石榴<em>多籽多福</em></h3><p>籽粒密密相依，是对家族兴旺最直白的祝愿。点击拆解纹样。</p>
              <span class="bot-card__open">拆解纹样 <i aria-hidden="true">↗</i></span>
            </button>
            {bot_cards}
          </div>
          {source_note(source)}
        </div>
      </section>'''


def body_shouyi(prefix: str) -> str:
    steps = [
        ("01", "起稿", "SKETCH", "按檐口尺寸与出水方向定形，先勾出兽身、口部与尾部在屋角的关系。"),
        ("02", "塑形", "SHAPE", "用灰泥或模具逐渐堆塑出兽身，留出内部导水孔道，再把表面压出毛发、鳞片等起伏。"),
        ("03", "赋色", "PAINT", "灰泥半干时镶贴剪瓷、施釉或上彩，让红、灰、白在檐下光影里更有层次。"),
        ("04", "上檐", "SET", "把做好的滴水兽安在檐口出水处，校正朝向与探出长度，使它既能吐水，也经得起日晒雨淋。"),
    ]
    steps_html = "\n          ".join(
        f'<li class="craft-step rv" style="--i:{i}"><span class="craft-step__num">{num}</span>'
        f'<div><h3>{title}<small>{en}</small></h3><p>{text}</p></div></li>'
        for i, (num, title, en, text) in enumerate(steps)
    )
    mats = [
        ("01", "灰塑", "GREY CLAY", "以石灰、沙与纸筋等调成灰泥，可塑性强、体量轻。表面常留有手工抹压的斑驳肌理。", "灰", ""),
        ("02", "剪瓷", "CUT PORCELAIN", "在灰塑坯体上镶贴彩色瓷片，边缘利落，颜色经久不褪。红、蓝、白相间，像给兽身披上一层碎光。", "瓷", " material-card--red"),
        ("03", "琉璃 · 陶", "GLAZED CERAMIC", "陶土成形后施釉入窑，表面光亮、易冲洗。雨水落在釉面上，会留下清亮的水痕。", "釉", ""),
        ("04", "水泥", "CEMENT", "近现代常用材料，可模具成形，坚固耐久。表面多做水泥本色或刷色，适合批量修缮。", "泥", ""),
    ]
    mats_html = "\n          ".join(
        f'<article class="material-card{cls} rv" style="--i:{i}"><span class="material-card__num">{num}</span>'
        f'<h3>{name}<em>{en}</em></h3><p>{text}</p><span class="material-card__glyph" aria-hidden="true">{glyph}</span></article>'
        for i, (num, name, en, text, glyph, cls) in enumerate(mats)
    )
    source = "参考：福建省人民政府门户网站《留住文脉，古街更添新韵》（剪瓷滴水兽在灰塑基础上镶贴瓷片）；东南网泉州频道（灰塑、剪瓷、琉璃、水泥与模具成形陶瓷）；石狮日报。工序为概括性说明，因材质与匠作而异。"
    return f'''      <section class="screen is-active" data-screen="0" aria-label="由泥成兽">
        <div class="screen__inner craft-layout">
          <header class="screen-head screen-head--row">
            <div class="screen-head__lead">
              {page_index(10)}
              <div class="rv" style="--i:1"><p class="eyebrow">第三章 · 匠心 / CRAFT</p><h1 class="display display--md">由泥成兽</h1></div>
            </div>
            <p class="lede lede--sm rv" style="--i:2">一团泥要经过起稿、塑形、赋色与上檐，才会成为檐角那只兽。四道工序，每一步都为“好好吐水”做准备。</p>
          </header>
          <div class="craft-grid">
            <figure class="craft-figure rv" style="--i:1">
              <div class="craft-figure__frame">
                <img src="{prefix}assets/craft-hands.jpg" alt="灰塑手作场景插画：一双手正在为滴水兽塑形，桌面散落灰泥与工具" width="1400" height="1050" fetchpriority="high">
                {tape("手作四步", "tape--on-image")}
              </div>
              <figcaption><span>塑形 · 艺术化再现</span><span>HANDS &amp; CLAY</span></figcaption>
            </figure>
            <ol class="craft-steps">
          {steps_html}
            </ol>
          </div>
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="四种材质">
        <div class="screen__inner materials-layout">
          <header class="screen-head screen-head--row">
            <div class="rv"><p class="eyebrow">四种材质 / FOUR MATERIALS</p><h2 class="display display--md">不同的泥，<em>不同的脾气</em>。</h2></div>
            <p class="lede lede--sm rv" style="--i:1">材质决定颜色、质感，也决定一只滴水兽能陪屋檐多久。</p>
          </header>
          <div class="materials-grid">
          {mats_html}
          </div>
          <div class="materials-foot rv">
            <img src="{prefix}assets/deco-cloud-band.png" alt="" aria-hidden="true">
            {source_note(source)}
          </div>
        </div>
      </section>'''


def body_sewen(prefix: str) -> str:
    colors = [
        ("老墙红", "#7A2E27", "被雨水与日光磨旧的红砖色，沉稳、不喧哗。"),
        ("檐炭", "#141312", "最深的底色，用来压住整个画面。"),
        ("石灰白", "#E8E2D5", "灰泥与石灰旧墙的颜色，温和而不刺眼。"),
        ("冷铁灰", "#3D403F", "檐下阴影与雨链的冷调，硬朗、克制。"),
        ("雨青灰", "#8E938F", "雨天里瓦面与水汽的颜色，用来过渡。"),
    ]
    swatches = "\n          ".join(
        f'<article class="swatch rv" style="--i:{i}"><span class="swatch__chip{" swatch__chip--light" if name == "石灰白" else ""}" style="background:{hexv}"><i>{i + 1:02d}</i></span>'
        f'<h3>{name}</h3><span class="swatch__hex">{hexv}</span><p>{desc}</p></article>'
        for i, (name, hexv, desc) in enumerate(colors)
    )
    patterns = [
        ("scale", "鱼鳞", "SCALES", "层层相叠的弧线，来自鱼身，也来自瓦片。"),
        ("wave", "水波", "WAVES", "连续起伏的水线，是雨水，也是海上来的记忆。"),
        ("cloud", "卷云", "CLOUD", "回卷的云纹，常见于山花与灰塑，带吉祥意味。"),
        ("fret", "回纹", "FRET", "方折往复的线条，用来收边，也寓意绵延不断。"),
        ("lotus", "莲瓣", "LOTUS", "向上展开的花瓣，多用在底座与边饰，取清净之意。"),
    ]
    pattern_cards = "\n          ".join(
        f'<article class="pattern-card rv" style="--i:{i}">'
        f'<div class="pattern-card__art pattern-card__art--{i + 1}">{motif_svg(kind)}</div>'
        f'<div class="pattern-card__body"><h3>{name}<small>{en}</small></h3><p>{desc}</p>'
        f'<span class="pattern-card__tag">再设计纹样 / 0{i + 1}</span></div></article>'
        for i, (kind, name, en, desc) in enumerate(patterns)
    )
    return f'''      <section class="screen is-active" data-screen="0" aria-label="五色色谱">
        <div class="screen__inner palette-layout">
          <header class="screen-head screen-head--row">
            <div class="screen-head__lead">
              {page_index(11)}
              <div class="rv" style="--i:1"><p class="eyebrow">第三章 · 匠心 / COLOUR</p><h1 class="display display--md">色与纹</h1></div>
            </div>
            <p class="lede lede--sm rv" style="--i:2">老墙红是主角，其余颜色替它压阵。五色都从古厝的砖、瓦、灰、铁与雨里取来。</p>
          </header>
          <div class="palette-grid">
          {swatches}
          </div>
          <div class="palette-note rv">
            <span class="quote-mark" aria-hidden="true">“</span>
            <p>不使用高饱和亮色。红色只出现在兽身、印章、按钮与关键数字上，像一方旧印，盖在黑白灰的纸面上。</p>
            <img src="{prefix}assets/deco-cloud-band.png" alt="" aria-hidden="true">
          </div>
          <img class="screen__shards palette-shards" src="{prefix}assets/deco-brick-shards.png" alt="" aria-hidden="true">
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="五种再设计纹样">
        <div class="screen__inner pattern-layout">
          <header class="screen-head screen-head--row">
            <div class="rv"><p class="eyebrow">古厝的语法 / A LOCAL GRAMMAR</p><h2 class="display display--md">古厝的<em>语法</em></h2></div>
            <p class="lede lede--sm rv" style="--i:1">五种从滴水兽与古厝装饰里提炼的纹样，被重新描成细线，成为本展的视觉标点。</p>
          </header>
          <div class="pattern-grid">
          {pattern_cards}
          </div>
          <p class="pattern-caption rv"><span class="quote-mark" aria-hidden="true">“</span>五种纹样被重新描成细线，用于本展的卡片、弹窗与背景。它们不是对某一只滴水兽的复刻，而是一种视觉提纯。</p>
        </div>
      </section>'''


def body_zhongxi(prefix: str) -> str:
    source = "参考：中国国家地理《这里的房子上面长出了“鱼”》（2026-10-28）；福建省人民政府门户网站《留住文脉，古街更添新韵》；泉州晚报关于滴水兽与番仔楼、南洋侨乡建设的报道。"
    return f'''      <section class="screen is-active" data-screen="0" aria-label="中西之间">
        <div class="screen__inner crossing-grid">
          <div class="crossing-copy">
            {page_index(12)}
            <p class="eyebrow rv" style="--i:1">第三章 · 匠心 / CROSSROADS</p>
            <h1 class="display rv" style="--i:2">中西<br><em>之间</em></h1>
            <p class="lede rv" style="--i:3">从南洋带回的守望：一只檐兽，如何同时说着两种语言？</p>
            <p class="crossing-statement rv" style="--i:4">功能是世界的，<br><em>寓意是闽南的。</em></p>
            <p class="body rv" style="--i:5">下南洋的侨胞返乡置业，番仔楼带来西式滴水嘴兽的构造思路；闽南匠人把它揉进红砖、白石与瑞兽的世界，减去凶猛，添上烟火气与吉祥意。</p>
          </div>
          <figure class="crossing-figure rv" style="--i:2">
            <span class="crossing-figure__back" aria-hidden="true"></span>
            <img src="{prefix}assets/scene-nanyang.jpg" alt="南洋归来番仔楼场景插画：红砖墙、绿釉栏杆、西式山花与檐上的鱼形滴水兽，艺术化再设计" width="1600" height="1067" fetchpriority="high">
            {tape("南洋归来", "tape--on-image")}
            {seal("侨", "crossing-figure__stamp")}
            <figcaption><span>番仔楼屋檐 · 艺术化再现</span><span>REIMAGINED, NOT A PHOTOGRAPH</span></figcaption>
          </figure>
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="相遇的公式">
        <div class="screen__inner formula-layout">
          <header class="screen-head screen-head--row">
            <div class="rv"><p class="eyebrow">相遇的公式 / A CROSSROADS FORMULA</p><h2 class="display display--md">西式构造 <em>+</em> 闽南想象</h2></div>
            <p class="lede lede--sm rv" style="--i:1">在侨乡的红砖大厝与番仔楼上，滴水兽与燕尾脊、出砖入石、彩瓷装饰同处一面墙。</p>
          </header>
          <div class="crossing-formula rv">
            <div class="formula-card">
              <span class="formula-card__num">01</span><span class="formula-card__tag">WEST / 构造</span>
              <span class="formula-card__glyph" aria-hidden="true">西</span>
              <h3>西式排水构造</h3>
              <p>让出水口从墙面探出，借重力把水送远。构造是理性的，只负责把水送走。</p>
            </div>
            <div class="formula-op" aria-hidden="true">+</div>
            <div class="formula-card">
              <span class="formula-card__num">02</span><span class="formula-card__tag">MINNAN / 寓意</span>
              <span class="formula-card__glyph" aria-hidden="true">吉</span>
              <h3>闽南祥瑞想象</h3>
              <p>红砖、白石、燕尾脊与瑞兽信仰，给功能加上寓意：鱼、狮、麟、象皆可入檐。</p>
            </div>
            <div class="formula-op" aria-hidden="true">=</div>
            <button class="formula-card formula-card--result beast-trigger" type="button" data-beast="goldfish" aria-label="查看金鱼滴水兽的纹样细节">
              <span class="formula-card__num">03</span><span class="formula-card__tag">RESULT / 檐兽</span>
              <span class="formula-card__img"><img src="{prefix}assets/beast-goldfish.png" alt="金鱼造型滴水兽" width="900" height="900" loading="lazy"></span>
              <h3>檐角滴水兽</h3>
              <p>既能吐水护墙，也替一个家说出愿望。点击看一只金鱼的纹样分解。</p>
            </button>
          </div>
          <div class="crossing-tags">
            <div class="crossing-tag rv"><strong>红砖</strong><span>烟炙砖的暗红，是古厝最醒目的底色。</span></div>
            <div class="crossing-tag rv" style="--i:1"><strong>白石</strong><span>石基、石梁与灰塑，压住红砖的暖。</span></div>
            <div class="crossing-tag rv" style="--i:2"><strong>绿釉栏杆</strong><span>番仔楼上的南洋颜色，与红砖相映。</span></div>
          </div>
          {source_note(source)}
        </div>
      </section>'''


def body_huixiang(prefix: str) -> str:
    source = "参考：石狮日报《闽南滴水兽：檐角滴答百年声》（2026-03-23，其中提及泉州中山南路改造重塑 234 只滴水兽）；福建省人民政府门户网站关于泉州中山路修缮与滴水兽复原的报道。"
    cards = [
        ("01", "修", "RESTORE", "修复", "对老滴水兽进行清洗、加固与补配，尽量保留原有的灰泥、瓷片与雨水留下的痕迹。"),
        ("02", "用", "REUSE", "沿用", "新修建筑继续请滴水兽回到檐口，让传统构件与现代排水、防水做法结合，而不是只做布景。"),
        ("03", "记", "RECORD", "记录", "拍照、测绘、编号、写下来。被记录得越多，越不容易在下一场修缮里被轻易替换。"),
    ]
    cards_html = "\n          ".join(
        f'<article class="today-card rv" style="--i:{i}"><span class="today-card__num">{num}</span>'
        f'<span class="today-card__glyph" aria-hidden="true">{glyph}</span>'
        f'<h3>{title}<small>{en}</small></h3><p>{text}</p></article>'
        for i, (num, glyph, en, title, text) in enumerate(cards)
    )
    return f'''      <section class="screen is-active" data-screen="0" aria-label="今日守望">
        <div class="screen__inner today-layout">
          <header class="screen-head screen-head--row">
            <div class="screen-head__lead">
              {page_index(13)}
              <div class="rv" style="--i:1"><p class="eyebrow">第四章 · 回响 / AFTERLIFE</p><h1 class="display display--md">今日守望</h1></div>
            </div>
            <p class="lede lede--sm rv" style="--i:2">当现代排水系统隐入墙内，滴水兽为何仍留在檐上？答案藏在一场街巷修缮里。</p>
          </header>
          <div class="today-grid">
            <div class="today-stat rv">
              <p class="eyebrow">一个数字 / ONE NUMBER</p>
              <div class="today-stat__num"><strong>234</strong><span>只</span></div>
              <p class="today-stat__lead">泉州中山南路改造中，重塑的滴水兽数量。</p>
              <p class="body">当新的排水系统藏进墙体，滴水兽本可以不再出现。但修缮者选择把它们一只只重塑回檐上——因为留住的不只是装饰，更是一段街巷的记忆。</p>
              <cite>—— 据石狮日报 2026 年 3 月报道</cite>
              <span class="today-stat__seal" aria-hidden="true">守</span>
            </div>
            <figure class="today-figure rv" style="--i:1">
              <span class="today-figure__back" aria-hidden="true"></span>
              <img src="{prefix}assets/arcade-rain.jpg" alt="雨天骑楼街景插画：檐下成排滴水兽与湿润的街面，艺术化再现" width="1920" height="1080" fetchpriority="high">
              {tape("今日骑楼", "tape--on-image")}
              <figcaption><span>雨天骑楼 · 艺术化再现</span><span>ARCADE IN THE RAIN</span></figcaption>
            </figure>
          </div>
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="修、用、记">
        <div class="screen__inner today-actions">
          <header class="screen-head screen-head--row">
            <div class="rv"><p class="eyebrow">继续吐水 / STILL SPITTING</p><h2 class="display display--md">让它继续吐水，<br>也让更多人<em>抬头</em>。</h2></div>
            <p class="lede lede--sm rv" style="--i:1">保护不只发生在修复现场，也发生在每一次使用、记录与讲述里。</p>
          </header>
          <div class="today-cards">
          {cards_html}
          </div>
          <div class="today-quote rv">
            <span class="today-quote__label">保护手记 / NOTE</span>
            <blockquote>保护不是把旧物封存起来，<br>而是让它继续待在雨里。</blockquote>
            <img src="{prefix}assets/deco-cloud-band.png" alt="" aria-hidden="true">
          </div>
          {source_note(source)}
        </div>
      </section>'''


def body_ditu(prefix: str) -> str:
    source = "地点线索参考：福建省人民政府门户网站（泉州中山路骑楼滴水兽）；中国国家地理、视觉中国图片说明（晋江梧林传统村落红砖大厝滴水兽）；石狮日报（石狮古厝中的滴水兽）。本页地图为叙事示意，非精确导航地图，出行前请核对当地开放信息。"
    looks = [
        ("01", "先看檐口", "POSITION", "檐", "从屋角、檐口开始找，特别是长期淋雨的滴水位。成排出现的出水口里，最容易发现兽形。"),
        ("02", "再看兽口", "SPOUT", "口", "看兽口朝向与深浅：朝外、朝下，水才能被送离墙面。口沿越厚实，越经得起雨水长年冲刷。"),
        ("03", "分辨兽形", "SHAPE", "形", "鱼、狮、麒麟、虎、象、石榴……先从整体轮廓认起，再看角、耳、鬃毛、尾鳍这些身份记号。"),
        ("04", "再看材质", "MATERIAL", "材", "灰泥、瓷片、釉陶或水泥，颜色与表面质感会告诉你它的做法，也会告诉你它经历过什么。"),
    ]
    looks_html = "\n          ".join(
        f'<article class="look-card rv" style="--i:{i}"><span class="look-card__num">{num}</span>'
        f'<span class="look-card__glyph" aria-hidden="true">{glyph}</span>'
        f'<h3>{title}<small>{en}</small></h3><p>{text}</p></article>'
        for i, (num, title, en, glyph, text) in enumerate(looks)
    )
    return f'''      <section class="screen is-active" data-screen="0" aria-label="寻兽地图">
        <div class="screen__inner map-layout">
          <header class="screen-head screen-head--row">
            <div class="screen-head__lead">
              {page_index(14)}
              <div class="rv" style="--i:1"><p class="eyebrow">第四章 · 回响 / FIELD NOTES</p><h1 class="display display--md">寻兽地图</h1></div>
            </div>
            <p class="lede lede--sm rv" style="--i:2">三条看兽线索，一张手绘示意。带把伞，慢慢走，抬头看。</p>
          </header>
          <div class="map-grid">
            <div class="map-board rv" style="--i:1">
              <div class="map-board__head"><span>手绘示意 / NOT TO SCALE</span><span>闽南 · 三处看兽线索</span></div>
              <div class="map-board__canvas">
<svg class="district-map" viewBox="0 0 600 500" role="img" aria-labelledby="map-title map-desc">
  <title id="map-title">闽南寻兽线索手绘示意地图</title>
  <desc id="map-desc">从泉州中山路骑楼出发，向西南到晋江梧林传统村落，再向东南到石狮古厝群。</desc>
  <g class="map-sea">
    <path d="M0 330 C70 300, 120 335, 180 320 C260 300, 310 350, 390 342 C470 334, 530 360, 600 340 L600 500 L0 500 Z"/>
  </g>
  <g class="map-sea-waves">
    <path d="M30 388 q12 -10 24 0 t24 0 t24 0"/>
    <path d="M66 424 q12 -10 24 0 t24 0 t24 0"/>
    <path d="M252 388 q12 -10 24 0 t24 0 t24 0"/>
    <path d="M386 432 q12 -10 24 0 t24 0 t24 0"/>
    <path d="M498 400 q12 -10 24 0 t24 0 t24 0"/>
    <path d="M120 462 q12 -10 24 0 t24 0 t24 0"/>
    <path d="M320 466 q12 -10 24 0 t24 0 t24 0"/>
  </g>
  <g class="map-compass" transform="translate(528 82)">
    <circle cx="0" cy="0" r="26"/>
    <path d="M0 -22 L7 0 L0 22 L-7 0 Z"/>
    <path d="M0 -22 L7 0 L-7 0 Z" class="map-compass__north"/>
    <text x="0" y="-34" text-anchor="middle">N</text>
  </g>
  <text x="40" y="46" class="map-title">闽南 · 寻兽线索示意</text>
  <text x="40" y="68" class="map-sub">QUANZHOU — JINJIANG — SHISHI</text>
  <path d="M476 92 L540 92" class="map-scale"/>
  <path d="M476 86 L476 92 M540 86 L540 92 M508 86 L508 92" class="map-scale"/>
  <text x="476" y="82" class="map-small">约 10 km（示意）</text>
  <g class="map-route map-route--1">
    <path d="M170 130 C260 170, 350 148, 414 196"/>
    <path class="map-route__dash" d="M170 130 C260 170, 350 148, 414 196"/>
  </g>
  <g class="map-route map-route--2">
    <path d="M414 196 C430 260, 392 300, 338 356"/>
    <path class="map-route__dash" d="M414 196 C430 260, 392 300, 338 356"/>
  </g>
  <g class="map-node map-node--1" transform="translate(170 130)">
    <circle r="30" class="map-node__ring"/>
    <circle r="17" class="map-node__core"/>
    <text x="0" y="5" text-anchor="middle" class="map-node__num">01</text>
    <text x="0" y="-44" text-anchor="middle" class="map-node__name">泉州中山路骑楼</text>
    <text x="0" y="-62" text-anchor="middle" class="map-node__en">ZHONGSHAN RD</text>
  </g>
  <g class="map-node map-node--2" transform="translate(414 196)">
    <circle r="30" class="map-node__ring"/>
    <circle r="17" class="map-node__core"/>
    <text x="0" y="5" text-anchor="middle" class="map-node__num">02</text>
    <text x="0" y="-44" text-anchor="middle" class="map-node__name">晋江梧林传统村落</text>
    <text x="0" y="-62" text-anchor="middle" class="map-node__en">WULIN VILLAGE</text>
  </g>
  <g class="map-node map-node--3" transform="translate(338 356)">
    <circle r="30" class="map-node__ring"/>
    <circle r="17" class="map-node__core"/>
    <text x="0" y="5" text-anchor="middle" class="map-node__num">03</text>
    <text x="0" y="-44" text-anchor="middle" class="map-node__name">石狮古厝群</text>
    <text x="0" y="-62" text-anchor="middle" class="map-node__en">SHISHI OLD HOUSES</text>
  </g>
  <g class="map-tag" transform="translate(54 196)">
    <rect x="0" y="0" width="84" height="38" rx="2"/>
    <text x="42" y="17" text-anchor="middle">泉州</text>
    <text x="42" y="31" text-anchor="middle" class="map-tag__en">QUANZHOU</text>
  </g>
  <g class="map-tag" transform="translate(468 252)">
    <rect x="0" y="0" width="84" height="38" rx="2"/>
    <text x="42" y="17" text-anchor="middle">晋江</text>
    <text x="42" y="31" text-anchor="middle" class="map-tag__en">JINJIANG</text>
  </g>
  <g class="map-tag" transform="translate(190 392)">
    <rect x="0" y="0" width="84" height="38" rx="2"/>
    <text x="42" y="17" text-anchor="middle">石狮</text>
    <text x="42" y="31" text-anchor="middle" class="map-tag__en">SHISHI</text>
  </g>
</svg>
              </div>
              <div class="map-board__foot"><span>示意图 · 非比例地图</span><span>QUANZHOU → JINJIANG → SHISHI</span></div>
            </div>
            <ol class="route-list">
              <li class="route-card rv" style="--i:0"><span class="route-card__num">01</span><div><h3>泉州中山路骑楼<small>ZHONGSHAN RD, QUANZHOU</small></h3><p>沿街骑楼的檐口与阳台栏板下，常能遇见成排的滴水兽。修缮后的 234 只，是观察“新旧并存”的起点。</p></div><span class="route-card__glyph" aria-hidden="true">泉</span></li>
              <li class="route-card rv" style="--i:1"><span class="route-card__num">02</span><div><h3>晋江梧林传统村落<small>WULIN, JINJIANG</small></h3><p>红砖大厝与番仔楼密集，村巷尺度亲切，适合抬头慢慢看屋檐、山墙与洋楼立面上的滴水兽。</p></div><span class="route-card__glyph" aria-hidden="true">梧</span></li>
              <li class="route-card rv" style="--i:2"><span class="route-card__num">03</span><div><h3>石狮古厝群<small>OLD HOUSES, SHISHI</small></h3><p>侨乡老宅与街巷里的滴水兽，题材丰富，也更容易看到灰塑、剪瓷与水泥等不同材质的做法。</p></div><span class="route-card__glyph" aria-hidden="true">狮</span></li>
            </ol>
          </div>
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="看兽四式">
        <div class="screen__inner look-layout">
          <header class="screen-head screen-head--row">
            <div class="rv"><p class="eyebrow">看兽四式 / HOW TO LOOK UP</p><h2 class="display display--md">抬头，也需要<em>方法</em>。</h2></div>
            <p class="lede lede--sm rv" style="--i:1">到了现场，不用急着拍照。先按这四步看，再决定要不要举起相机。</p>
          </header>
          <div class="look-grid">
          {looks_html}
          </div>
          <div class="look-tip rv"><span aria-hidden="true">●</span><p>抬头之前，先看脚下；在居民区与文保建筑附近，不攀爬、不触碰、不乱扔垃圾，把安静留给檐上的兽。</p></div>
          {source_note(source)}
        </div>
      </section>'''


def body_weiting(prefix: str) -> str:
    thumbs = [
        ("goldfish", "金鱼", "beast-goldfish.png"),
        ("lion", "醒狮", "beast-lion.png"),
        ("qilin", "麒麟", "beast-qilin.png"),
        ("tiger", "猛虎", "beast-tiger.png"),
        ("elephant", "瑞象", "beast-elephant.png"),
        ("pomegranate", "石榴", "beast-pomegranate.png"),
    ]
    thumbs_html = "".join(
        f'<button class="thumb-beast beast-trigger" type="button" data-beast="{key}" aria-label="查看{name}滴水兽的纹样细节">'
        f'<span class="thumb-beast__disc"><img src="{prefix}assets/{img}" alt="" width="900" height="900" loading="lazy"></span>'
        f'<span class="thumb-beast__name">{name}</span></button>'
        for key, name, img in thumbs
    )
    total_screens = sum(p["screens"] for p in PAGES)
    return f'''      <section class="screen is-active" data-screen="0" aria-label="与兽同檐">
        <div class="screen__inner epilogue-layout">
          <div class="epilogue-top">
            <div class="epilogue-copy">
              <p class="eyebrow rv">第四章 · 回响 / EPILOGUE</p>
              <p class="epilogue-small rv" style="--i:1">尾厅 / LAST ROOM · 15 / 15</p>
              <h1 class="epilogue-title rv" style="--i:2">下次路过古厝，<br><em>记得抬头。</em></h1>
              <p class="lede rv" style="--i:3">滴水兽不会说话。它只是蹲在檐角，把每一场雨接住，再送走。下一次，当你听见檐下滴答，不妨停一停——抬头看看，那是谁在替你守着一片瓦。</p>
              <div class="hero-actions rv" style="--i:4">
                <a class="btn btn--primary" href="{nav_path(3, prefix)}" data-veil-label="百兽图谱">再遇六兽 <span aria-hidden="true">→</span></a>
                <button class="btn btn--soft beast-trigger" type="button" data-beast="yulong">触摸主视觉 <span aria-hidden="true">◎</span></button>
              </div>
              <div class="epilogue-sign rv" style="--i:5"><span>GUARDIANS OF THE EAVES</span><i></i><span>15 ROOMS · 01 RAIN</span></div>
            </div>
            <figure class="epilogue-figure rv" style="--i:2">
              <span class="epilogue-figure__back" aria-hidden="true"></span>
              <img src="{prefix}assets/eave-scene.jpg" alt="雨云下的闽南红砖古厝屋檐与滴水兽插画，艺术化再现" width="1920" height="1080" fetchpriority="high">
              {tape("尾厅 · 与兽同檐", "tape--on-image")}
              {seal("抬头", "epilogue-figure__stamp")}
              <figcaption><span>古厝屋檐 · 艺术化再现</span><span>LOOK UP</span></figcaption>
            </figure>
          </div>
          <div class="epilogue-thumbs rv" style="--i:3">
            <span class="epilogue-thumbs__label">再遇六兽<br><small>MEET AGAIN</small></span>
            <div class="epilogue-thumbs__row">{thumbs_html}</div>
            <a class="epilogue-thumbs__more" href="{nav_path(3, prefix)}" data-veil-label="百兽图谱">查看图谱 <span aria-hidden="true">→</span></a>
          </div>
        </div>
      </section>

      <section class="screen" data-screen="1" aria-label="展览说明">
        <div class="screen__inner credits-layout">
          <header class="credits-head">
            <p class="eyebrow rv">展览说明 / COLOPHON</p>
            <h2 class="display display--md rv" style="--i:1">关于这场展览</h2>
          </header>
          <div class="credits-grid">
            <article class="credit-col rv">
              <span class="credit-col__num">01</span>
              <h3>内容参考<small>SOURCES</small></h3>
              <ul>
                <li>福建省人民政府门户网站《留住文脉，古街更添新韵》（2024-06-28）</li>
                <li>东南网泉州频道《重要的排水构件滴水兽 守护闽南人家的精灵》（2022-03-11）</li>
                <li>石狮日报《滴水无言，吐水有声》《闽南滴水兽：檐角滴答百年声》（2026-03）</li>
                <li>中国国家地理《这里的房子上面长出了“鱼”》（2026-10-28）</li>
                <li>泉州晚报《带上童真问号 解锁世遗之城》（2026-05-26）</li>
              </ul>
            </article>
            <article class="credit-col rv" style="--i:1">
              <span class="credit-col__num">02</span>
              <h3>图像说明<small>IMAGE NOTES</small></h3>
              <p>本展滴水兽插画、屋檐场景与装饰素材均为 AI 辅助生成或艺术化再设计，用于展览叙事与视觉设计，并非文物照片，也不能替代实物测绘与鉴定。</p>
              <p>滴水兽形象在保留原始轮廓特征的基础上，被提炼为现代视觉符号：兽形、纹样与肌理统一服务于“古厝岁月感”的叙事。</p>
            </article>
            <article class="credit-col rv" style="--i:2">
              <span class="credit-col__num">03</span>
              <h3>展览说明<small>ABOUT</small></h3>
              <p>《滴水有兽》是一份关于闽南古厝滴水兽的数字展览，以 15 个切页式页面，从缘起、形谱、匠心到回响，重新认识屋檐上的守望者。</p>
              <p>全站不使用高饱和亮色，以沉稳的老墙红、黑白灰与冷硬深灰构建画面对比，把注意力留给兽形、雨水和留白。</p>
            </article>
          </div>
          <footer class="credits-foot rv">
            <p class="credits-foot__motto"><strong>雨落百年，兽守一方。</strong><span>15 个页面 · {total_screens} 张展板 · 一场不停的雨</span></p>
            <div class="credits-foot__actions">
              <a class="btn btn--soft btn--sm" href="{nav_path(13, prefix)}" data-veil-label="寻兽地图">去看寻兽地图 <span aria-hidden="true">→</span></a>
              <a class="credits-foot__home" href="{nav_path(0, prefix)}" data-veil-label="序厅 · 滴水有兽">回到序厅 ↺</a>
            </div>
          </footer>
        </div>
      </section>'''


BODY_BUILDERS = {
    "home": body_home,
    "yuanqi": body_yuanqi,
    "jiguan": body_jiguan,
    "tupu": body_tupu,
    "jinyu": body_jinyu,
    "xingshi": body_xingshi,
    "qilin": body_qilin,
    "huxiang": body_huxiang,
    "caomu": body_caomu,
    "shouyi": body_shouyi,
    "sewen": body_sewen,
    "zhongxi": body_zhongxi,
    "huixiang": body_huixiang,
    "ditu": body_ditu,
    "weiting": body_weiting,
}

def build() -> None:
    for page in PAGES:
        prefix = "./" if page["n"] == 0 else "../"
        out_path = ROOT / page["file"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        body = BODY_BUILDERS[page["slug"]](prefix)
        html = (
            head(page, prefix)
            + topbar(page, prefix)
            + f'    <main id="main" class="deck-main" tabindex="-1">\n      <div class="deck-track" data-deck-track>\n{body}\n      </div>\n    </main>\n'
            + deck_bar(page, prefix)
            + "\n"
            + drawer(page, prefix)
            + modal_and_tail(prefix)
        )
        out_path.write_text(html, encoding="utf-8")
        print(f"built {page['file']} ({len(html):,} chars, {page['screens']} plate{'s' if page['screens'] > 1 else ''})")


if __name__ == "__main__":
    build()