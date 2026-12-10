#!/usr/bin/env python3
"""DZ Chess Club - next-cup POSTER graphics V1.0 (2026-12-09). Written by Hermis for Akram.

Same look as results_graphic.py (it imports its fonts, snow, social icons, logo loader and date helpers, and changes NOTHING in it).
The poster NEVER shows the Lichess link or the entry code (it goes to Facebook and Reddit too).

Output (3 images, same set as the winners graphics):
  out/poster_cup<N>_story_ar.png, out/poster_cup<N>_square_ar.png, out/poster_cup<N>_square_en.png

Usage:
  python3 poster_graphic.py --num 29 --date 2026-12-18 --start 22:00 --format "Rapid 10+0" --dur 90 --logo logo.png --out out
"""
import argparse, datetime as dt, sys
from pathlib import Path
import results_graphic as rg

TXT = {
    'ar': dict(h='التسجيل مفتوح', tz='بتوقيت الجزائر · Lichess', dur=lambda m: f'{m} دقيقة', pts=lambda n: f"{n} {'نقاط' if n <= 10 else 'نقطة'}",
               rank='نقاط الترتيب العام', cta='انضم لمجموعة الواتساب لتصلك إشعارات التورنوات'),
    'en': dict(h='Registration Open', tz='Algeria time · Lichess', dur=lambda m: f'{m} min', pts=lambda n: f'{n} pts',
               rank='Season ranking points', cta='Join our WhatsApp group for tournament alerts')}


def build(fmt, d, logo, lang):
    AR = lang == 'ar'
    T = TXT[lang]
    S = fmt == 'story'
    W, H = 1080, (1920 if S else 1080)
    day = rg.DAY_AR[d['date'].weekday()] if AR else rg.DAY_EN[d['date'].weekday()]
    dtxt = rg.fdate_ar(d['date']) if AR else rg.fdate_en(d['date'])
    HF = '' if AR else 'font-family:CairoL;'
    sc = 1.0 if S else 0.8  # square is tighter
    chips = ''.join(
        f'<div class="chip {c}"><b>{r}</b><span>{T["pts"](p)}</span></div>'
        for r, p, c in ((1, d['pts'][0], 'gold'), (2, d['pts'][1], 'silver'), (3, d['pts'][2], 'bronze')))
    css = f'''{rg.assets()['fonts']}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{overflow:hidden;width:{W}px;height:{H}px}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#0b121b;position:relative;font-family:'CairoL','CairoA',sans-serif;color:#EFE6D8;font-variant-numeric:lining-nums;direction:{'rtl' if AR else 'ltr'}}}
.bg{{position:absolute;inset:0;background:radial-gradient(900px 520px at 50% 0%,rgba(140,190,225,.22),transparent 70%),radial-gradient(700px 500px at 50% 100%,rgba(15,74,50,.30),transparent 70%),linear-gradient(180deg,#121d2c 0%,#0c141f 55%,#0a0f17 100%)}}
.floor{{position:absolute;left:-40%;right:-40%;top:{H - (520 if S else 330)}px;height:{520 if S else 330}px;perspective:900px;perspective-origin:50% 0;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 30%,#000 60%,transparent 100%)}}
.floor div{{position:absolute;inset:0;transform:rotateX(62deg);transform-origin:50% 0;background:conic-gradient(#243a54 25%,#0e1825 0 50%,#243a54 0 75%,#0e1825 0);background-size:160px 160px;opacity:.9}}
.snow i{{position:absolute;border-radius:50%;background:#fff}}
.col{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;padding:{70 if S else 34}px 66px {40 if S else 30}px}}
.logo{{width:{190 if S else 120}px;filter:drop-shadow(0 8px 22px rgba(0,0,0,.55))}}
.wm{{font-weight:800;font-size:{28 if S else 22}px;letter-spacing:.34em;color:#D4AF63;padding-left:.34em;margin-top:{10 if S else 4}px}}
.h{{{HF}font-family:{"'CairoA'" if AR else "'CairoL'"};font-weight:800;line-height:1.5;padding-bottom:6px;font-size:{(112 if AR else 100) if S else (92 if AR else 84)}px;margin-top:{24 if S else 4}px;background:linear-gradient(180deg,#FFF3CF,#E2BD6E 60%,#B98A38);-webkit-background-clip:text;color:transparent;text-align:center}}
.sub{{font-family:'PF';font-style:italic;font-weight:700;font-size:{52 if S else 40}px;margin-top:{6 if S else 0}px;color:#EFE6D8;text-align:center;direction:ltr}}
.dt{{margin-top:{26 if S else 12}px;font-weight:800;font-size:{34 if S else 26}px;color:#D4AF63;text-align:center;letter-spacing:{'0' if AR else '.16em'}}}
.dt bdi{{letter-spacing:{'0' if AR else '.16em'}}}
.card{{width:100%;margin-top:{40 if S else 18}px;border-radius:20px;padding:{26 if S else 14}px 34px;display:flex;align-items:center;justify-content:space-between;border:1.5px solid rgba(212,175,99,.55);box-shadow:0 14px 34px rgba(0,0,0,.4);background:linear-gradient(160deg,#145a3d,#0b3624)}}
.time{{font-weight:800;font-size:{110 if S else 78}px;line-height:1;color:#F0D08A;direction:ltr}}
.time small{{display:block;font-weight:600;font-size:{22 if S else 17}px;color:#CFE3D8;margin-top:6px;direction:{'rtl' if AR else 'ltr'};white-space:nowrap}}
.meta{{text-align:end}}
.meta b{{display:block;font-weight:800;font-size:{46 if S else 34}px;color:#fff;direction:ltr;white-space:nowrap}}
.meta span{{display:block;font-weight:800;font-size:{34 if S else 26}px;color:#F0D08A;margin-top:4px}}
.lab{{font-weight:800;font-size:{26 if S else 20}px;letter-spacing:{'0' if AR else '.14em'};color:#D4AF63;margin-top:{40 if S else 18}px}}
.chips{{display:flex;gap:{22 if S else 14}px;margin-top:{14 if S else 8}px;width:100%;justify-content:space-between}}
.chip{{flex:1;border-radius:18px;padding:{18 if S else 8}px 10px;text-align:center;border:2px solid currentColor;background:rgba(10,15,23,.6)}}
.chip b{{display:block;font-family:'PF';font-weight:800;font-size:{70 if S else 44}px;line-height:1}}
.chip span{{display:block;font-weight:800;font-size:{30 if S else 23}px;margin-top:4px}}
.gold{{color:#F0D08A}} .silver{{color:#D5DCE6}} .bronze{{color:#E7AC78}}
.cta{{margin-top:{40 if S else 18}px;font-weight:800;font-size:{30 if S else 23}px;color:#EFE6D8;text-align:center}}
.spacer{{flex:1}}
.socs{{display:flex;justify-content:space-between;width:{680 if S else 520}px}}
.soc{{display:flex;flex-direction:column;align-items:center;gap:8px;flex:1}}
.ico{{border-radius:50%;display:flex;align-items:center;justify-content:center;border:2px solid rgba(239,230,216,.85);box-shadow:0 8px 18px rgba(0,0,0,.4)}}
.soc span{{font-weight:600;font-size:{22 if S else 18}px;color:#EFE6D8;white-space:nowrap}}'''
    body = (f'<div class="col"><img class="logo" src="{logo}"><div class="wm">DZ CHESS CLUB</div>'
            f'<div class="h">{T["h"]}</div><div class="sub">Weekly Rapid Cup #{d["num"]}</div>'
            f'<div class="dt">{day} · <bdi>{dtxt}</bdi></div>'
            f'<div class="card"><div class="time">{d["start"]}<small>{T["tz"]}</small></div>'
            f'<div class="meta"><b>{rg.esc(d["format"])}</b><span>{T["dur"](d["dur"])}</span></div></div>'
            f'<div class="lab">{T["rank"]}</div><div class="chips">{chips}</div>'
            f'<div class="cta">{T["cta"]}</div><div class="spacer"></div>{rg.socials(S)}</div>')
    page = (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>{css}</style></head><body><div class="bg"></div>'
            f'<div class="floor"><div></div></div><div class="snow">{rg.snow(W, H, 150 if S else 100, 11 if S else 5)}</div>{body}</body></html>')
    return page, W, H


JOBS = (('story', 'ar'), ('square', 'ar'), ('square', 'en'))


def render(d, logo_path, out_dir):
    from playwright.sync_api import sync_playwright
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    logo = rg.logo_uri(logo_path)
    files = []
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox'])
        for fmt, lang in JOBS:
            h, W, H = build(fmt, d, logo, lang)
            pg = b.new_page(viewport={'width': W, 'height': H})
            pg.set_content(h)
            pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(700)
            f = out / f'poster_cup{d["num"]}_{fmt}_{lang}.png'
            pg.screenshot(path=str(f))
            pg.close()
            files.append(f)
        b.close()
    missing = [str(f) for f in files if not f.exists()]
    if missing:
        rg.die('render failed, missing: ' + ', '.join(missing), 3)
    return files


def main(argv=None):
    ap = argparse.ArgumentParser(description='DZ Chess Club next-cup poster (V1.0)')
    ap.add_argument('--num', type=int, required=True)
    ap.add_argument('--date', required=True, help='cup date YYYY-MM-DD')
    ap.add_argument('--start', required=True, help='start time HH:mm, Algeria time')
    ap.add_argument('--format', required=True, help='for example "Rapid 10+0"')
    ap.add_argument('--dur', type=int, required=True, help='duration in minutes')
    ap.add_argument('--pts1', type=int, default=10); ap.add_argument('--pts2', type=int, default=5); ap.add_argument('--pts3', type=int, default=3)
    ap.add_argument('--logo', default='logo.png')
    ap.add_argument('--out', default='out')
    a = ap.parse_args(argv)
    try:
        date = dt.date.fromisoformat(a.date)
    except ValueError:
        rg.die(f'bad --date "{a.date}" (use YYYY-MM-DD)')
    if not __import__('re').fullmatch(r'([01]\d|2[0-3]):[0-5]\d', a.start):
        rg.die(f'bad --start "{a.start}" (use HH:mm)')
    d = dict(num=a.num, date=date, start=a.start, format=a.format.strip(), dur=a.dur, pts=(a.pts1, a.pts2, a.pts3))
    for f in render(d, a.logo, a.out):
        print('saved', f)


if __name__ == '__main__':
    main()
