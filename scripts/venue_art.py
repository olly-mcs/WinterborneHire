"""Hand-drawn venue illustrations and the Dorset map for the Wedding Venues pages (scripts/build-venues.py).

Each illustration is drawn in a 120 x 90 box (ground line at y = 86) in a flat, inked style; the shared "vm-sketch"
filter (defs below) wobbles the lines so they read as hand drawn. Kingston Maurward and Abbots Court are drawn from
photos of the houses; the others are simpler impressions of each venue.
"""
import json
import re
import math
import os
import random

INK = "#3a3835"
LINE = f'stroke="{INK}" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"'
GRASS = "#cdd99b"


def crenels(x0, x1, y, fill, tooth=5, h=4):
    """A crenellated parapet along y, from x0 to x1."""
    pts, x, up = [f"{x0},{y + h}"], x0, True
    while x < x1:
        nx = min(x + tooth, x1)
        pts += [f"{x},{y if up else y + h}", f"{nx},{y if up else y + h}"]
        x, up = nx, not up
    pts.append(f"{x1},{y + h}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" {LINE}/>'


def windows(xs, y, w, h, fill="#4e5862", sash=True):
    out = []
    for x in xs:
        out.append(f'<rect x="{x - w / 2:.1f}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#f4efe4" stroke-width="1"/>')
        if sash:
            out.append(f'<line x1="{x - w / 2:.1f}" y1="{y + h / 2:.1f}" x2="{x + w / 2:.1f}" y2="{y + h / 2:.1f}" stroke="#f4efe4" stroke-width=".8"/>')
    return "".join(out)


def ground(w=54):
    return f'<ellipse cx="60" cy="86" rx="{w}" ry="3.6" fill="{GRASS}"/>'


def tree(x, y, s=1.0, c="#6f8f5a"):
    return (f'<rect x="{x - 1.2 * s:.1f}" y="{y - 6 * s:.1f}" width="{2.4 * s:.1f}" height="{6 * s:.1f}" fill="#8a6a4f"/>'
            f'<circle cx="{x}" cy="{y - 11 * s:.1f}" r="{7 * s:.1f}" fill="{c}" {LINE}/>')


def kingston():
    # Georgian front, from the photo: three storeys, seven bays, central pediment, four chimney stacks, topiary
    xs = [19, 32, 45, 60, 75, 88, 101]
    return (ground(58)
            + "".join(f'<rect x="{x}" y="5" width="6" height="15" fill="#e2dccd" {LINE}/>' for x in (24, 33, 81, 90))
            + f'<rect x="12" y="19" width="96" height="66" fill="#e9e4d6" {LINE}/>'
            + f'<polygon points="40,20 60,9 80,20" fill="#efebe1" {LINE}/>'
            + f'<line x1="12" y1="31" x2="108" y2="31" {LINE}/>'
            + f'<line x1="12" y1="56" x2="108" y2="56" stroke="{INK}" stroke-width="1"/>'
            + f'<line x1="41" y1="20" x2="41" y2="85" stroke="{INK}" stroke-width=".9"/><line x1="79" y1="20" x2="79" y2="85" stroke="{INK}" stroke-width=".9"/>'
            + windows(xs, 22.5, 5, 6, sash=False)
            + windows(xs, 35, 5.5, 15)
            + windows([x for x in xs if x != 60], 60, 5.5, 16)
            + f'<path d="M56,85 V64 a4,4 0 0 1 8,0 V85 Z" fill="#f1ece0" {LINE}/>'
            + f'<polygon points="50,85 70,85 74,89 46,89" fill="#d8d1c1" {LINE}/>'
            + "".join(f'<rect x="{x - 3.5}" y="54" width="7" height="31" rx="3.5" fill="#55764a" {LINE}/>' for x in (26, 38.5, 81.5, 94)))


def abbots():
    # Victorian red brick, from the photo: slate roof, three dormers, two chimneys, bay windows, gabled porch
    brick, slate, white = "#c4704b", "#6d6a69", "#f4f0e8"
    dormer = lambda x: (f'<rect x="{x - 6}" y="25" width="12" height="11" fill="{white}" {LINE}/>'
                        f'<polygon points="{x - 8},26 {x},19 {x + 8},26" fill="{slate}" {LINE}/>'
                        f'<rect x="{x - 3.5}" y="27.5" width="7" height="7" fill="#4e5862"/>')
    bay = lambda x0, x1: (f'<rect x="{x0}" y="63" width="{x1 - x0}" height="22" fill="{brick}" {LINE}/>'
                          f'<polygon points="{x0 - 2},64 {x0 + 3},58 {x1 - 3},58 {x1 + 2},64" fill="{slate}" {LINE}/>'
                          + windows([x0 + (x1 - x0) * f for f in (.25, .5, .75)], 67, 5.5, 14))
    return (ground(58)
            + f'<rect x="20" y="3" width="8" height="20" fill="{brick}" {LINE}/><rect x="92" y="1" width="8" height="22" fill="{brick}" {LINE}/>'
            + f'<polygon points="6,42 22,16 98,16 114,42" fill="{slate}" {LINE}/>'
            + "".join(dormer(x) for x in (36, 60, 84))
            + f'<rect x="10" y="41" width="100" height="44" fill="{brick}" {LINE}/>'
            + windows([30, 60, 90], 45, 7, 13)
            + bay(16, 42) + bay(78, 104)
            + f'<rect x="52" y="64" width="16" height="21" fill="{brick}" {LINE}/>'
            + f'<polygon points="49,65 60,55 71,65" fill="{slate}" stroke="{white}" stroke-width="1.6"/>'
            + f'<path d="M55,85 V71 a5,5 0 0 1 10,0 V85 Z" fill="{white}" {LINE}/>'
            + f'<circle cx="112" cy="78" r="9" fill="#5f8452" {LINE}/>')


def lulworth():
    stone, roof = "#e6d8b9", "#cbbd9c"
    tower = lambda x: (f'<rect x="{x}" y="22" width="22" height="63" fill="{roof}" {LINE}/>'
                       + crenels(x - 1, x + 23, 18, roof, 4.4, 4)
                       + windows([x + 11], 34, 4, 7, sash=False) + windows([x + 11], 56, 4, 9, sash=False))
    return (ground(58)
            + f'<rect x="30" y="28" width="60" height="57" fill="{stone}" {LINE}/>'
            + crenels(29, 91, 24, stone, 5, 4)
            + windows([42, 54, 66, 78], 36, 5, 9) + windows([42, 78], 56, 5, 11)
            + f'<path d="M54,85 V64 a6,6 0 0 1 12,0 V85 Z" fill="#7d5a44" {LINE}/>'
            + tower(10) + tower(88))


def gothic():
    grey = "#d8d4ca"
    return (f'<path d="M4,86 Q30,80 46,86 T116,84 L116,90 L4,90 Z" fill="#c9dbe0"/>'
            + f'<path d="M12,86 L18,70 L102,70 L110,86 Z" fill="#bfae8c" {LINE}/>'
            + f'<rect x="22" y="34" width="62" height="37" fill="{grey}" {LINE}/>' + crenels(21, 85, 30, grey, 5, 4)
            + f'<rect x="80" y="14" width="20" height="57" fill="{grey}" {LINE}/>' + crenels(79, 101, 10, grey, 4.4, 4)
            + "".join(f'<path d="M{x - 3},64 V48 L{x},44 L{x + 3},48 V64 Z" fill="#4e5862"/>' for x in (32, 44, 56, 68))
            + "".join(f'<path d="M{90 - 3},{y + 10} V{y + 3} L90,{y} L{90 + 3},{y + 3} V{y + 10} Z" fill="#4e5862"/>' for y in (24, 42)))


def farm():
    return (ground(58)
            + f'<ellipse cx="80" cy="82" rx="30" ry="7" fill="#b9d3da" {LINE}/>'
            + f'<path d="M70,80 Q80,85 90,80 L88,83 Q80,87 72,83 Z" fill="#9a6b45" {LINE}/>'
            + "".join(f'<circle cx="{x}" cy="79" r="2.2" fill="{c}"/>' for x, c in ((75, "#e59775"), (79, "#e86a9a"), (83, "#f2c14e"), (87, "#7aa2d6")))
            + f'<rect x="12" y="44" width="46" height="34" fill="#a3543a" {LINE}/>'
            + f'<polygon points="8,46 35,24 62,46" fill="#5d5a57" {LINE}/>'
            + f'<rect x="28" y="56" width="14" height="22" fill="#e9dcc0" {LINE}/>'
            + f'<line x1="35" y1="56" x2="35" y2="78" stroke="{INK}" stroke-width="1"/>'
            + tree(100, 64, 1.0) + tree(70, 60, .8, "#5f8452"))


def hotel():
    render, slate = "#efe3cf", "#6d6a69"
    return (ground(58)
            + f'<rect x="16" y="36" width="88" height="49" fill="{render}" {LINE}/>'
            + f'<polygon points="12,38 30,18 48,38" fill="{slate}" {LINE}/><polygon points="72,38 90,18 108,38" fill="{slate}" {LINE}/>'
            + f'<rect x="46" y="28" width="28" height="10" fill="{slate}" {LINE}/>'
            + f'<rect x="56" y="8" width="7" height="22" fill="#b4633f" {LINE}/>'
            + windows([30, 90], 42, 8, 12) + windows([52, 68], 44, 6, 10)
            + f'<polygon points="20,85 20,62 40,62 40,85" fill="{render}" {LINE}/>' + windows([25, 35], 66, 5, 12)
            + f'<polygon points="80,85 80,62 100,62 100,85" fill="{render}" {LINE}/>' + windows([85, 95], 66, 5, 12)
            + f'<path d="M54,85 V70 a6,6 0 0 1 12,0 V85 Z" fill="#7a8b6a" {LINE}/>'
            + "".join(f'<circle cx="{x}" cy="84" r="4" fill="#6f8f5a" {LINE}/>' for x in (12, 108)))


def palm(x, h, lean):
    top = (x + lean, 86 - h)
    fronds = "".join(f'<path d="M{top[0]},{top[1]} q{dx / 2},{-6} {dx},{dy}" fill="none" stroke="#4f7a4a" stroke-width="3" stroke-linecap="round"/>'
                     for dx, dy in ((-14, 6), (14, 6), (-10, -2), (10, -2), (0, -10)))
    return f'<path d="M{x},86 Q{x + lean / 2},{86 - h / 2} {top[0]},{top[1]}" fill="none" stroke="#8a6a4f" stroke-width="3"/>' + fronds


def garden():
    wood = "#a77a52"
    return (ground(58) + palm(16, 62, 6) + palm(104, 56, -8)
            + f'<polygon points="34,44 60,26 86,44" fill="#8b5e3c" {LINE}/>'
            + "".join(f'<rect x="{x}" y="44" width="4" height="41" fill="{wood}" {LINE}/>' for x in (38, 58, 78))
            + f'<path d="M40,58 Q60,52 80,58" fill="none" stroke="{wood}" stroke-width="2"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}" {LINE}/>' for x, y, c in ((34, 82, "#f3c3a6"), (86, 82, "#f3c3a6"), (30, 76, "#ffffff"), (90, 76, "#ffffff")))
            + f'<ellipse cx="60" cy="84" rx="14" ry="5" fill="#7f9e62" {LINE}/>')


def well():
    stone, roof = "#ddd3bf", "#8b5e3c"
    return (ground(52)
            + f'<rect x="78" y="44" width="34" height="41" fill="#efe3cf" {LINE}/><polygon points="74,46 95,28 116,46" fill="#6d6a69" {LINE}/>'
            + windows([88, 102], 52, 6, 9)
            + "".join(f'<rect x="{x}" y="34" width="4" height="34" fill="{roof}" {LINE}/>' for x in (26, 62))
            + f'<polygon points="18,36 46,18 74,36" fill="{roof}" {LINE}/>'
            + f'<line x1="30" y1="46" x2="62" y2="46" stroke="{INK}" stroke-width="1.6"/><line x1="46" y1="46" x2="46" y2="58" stroke="{INK}" stroke-width="1"/>'
            + f'<rect x="42" y="58" width="8" height="7" fill="#8a6a4f" {LINE}/>'
            + f'<path d="M22,68 H70 V85 H22 Z" fill="{stone}" {LINE}/>'
            + "".join(f'<line x1="22" y1="{y}" x2="70" y2="{y}" stroke="{INK}" stroke-width=".7"/>' for y in (74, 80))
            + "".join(f'<circle cx="{x}" cy="86" r="3" fill="{c}"/>' for x, c in ((16, "#e59775"), (20, "#e86a9a"), (74, "#f2c14e"))))


def barn():
    return (ground(58)
            + f'<rect x="10" y="46" width="56" height="39" fill="#cdbfa3" {LINE}/>'
            + f'<polygon points="6,48 38,26 70,48" fill="#6d6a69" {LINE}/>'
            + f'<path d="M30,85 V64 a8,8 0 0 1 16,0 V85 Z" fill="#7d5a44" {LINE}/>'
            + windows([20, 56], 54, 6, 8, sash=False)
            + f'<polygon points="76,56 92,46 108,56" fill="#8b5e3c" {LINE}/>'
            + "".join(f'<rect x="{x}" y="56" width="3" height="29" fill="#a77a52" {LINE}/>' for x in (79, 91, 103))
            + "".join(f'<circle cx="{x}" cy="84" r="3.4" fill="{c}"/>' for x, c in ((80, "#e59775"), (86, "#f2c14e"), (98, "#e86a9a"), (104, "#7aa2d6")))
            + tree(114, 80, .7))


def manor():
    stone, roof = "#e4d4b0", "#77706a"
    return (ground(58)
            + f'<rect x="12" y="40" width="96" height="45" fill="{stone}" {LINE}/>'
            + f'<polygon points="8,42 20,26 100,26 112,42" fill="{roof}" {LINE}/>'
            + f'<polygon points="22,42 32,30 42,42" fill="{stone}" {LINE}/><polygon points="78,42 88,30 98,42" fill="{stone}" {LINE}/>'
            + f'<rect x="50" y="14" width="20" height="71" fill="{stone}" {LINE}/>' + crenels(49, 71, 10, stone, 4.4, 4)
            + f'<rect x="26" y="16" width="6" height="12" fill="{stone}" {LINE}/><rect x="90" y="16" width="6" height="12" fill="{stone}" {LINE}/>'
            + windows([22, 32, 42, 78, 88, 98], 48, 5, 11) + windows([22, 32, 42, 78, 88, 98], 66, 5, 12)
            + windows([60], 22, 5, 9) + windows([60], 40, 5, 11)
            + f'<path d="M55,85 V66 a5,5 0 0 1 10,0 V85 Z" fill="#7d5a44" {LINE}/>'
            + tree(6, 86, .8) + tree(116, 86, .8, "#5f8452"))


def mapperton():
    # a Jacobean manor in honey stone: three gables with finials, mullioned windows, a terraced garden in front
    stone, roof = "#e3cd98", "#8f8478"
    gable = lambda x: (f'<polygon points="{x - 13},40 {x},20 {x + 13},40" fill="{stone}" {LINE}/>'
                       f'<line x1="{x}" y1="20" x2="{x}" y2="14" {LINE}/><circle cx="{x}" cy="13" r="1.6" fill="{INK}"/>')
    return (ground(58)
            + f'<rect x="12" y="38" width="96" height="47" fill="{stone}" {LINE}/>'
            + f'<polygon points="10,40 18,30 102,30 110,40" fill="{roof}" {LINE}/>'
            + gable(30) + gable(60) + gable(90)
            + windows([30, 60, 90], 28, 6, 8, sash=False)
            + "".join(f'<rect x="{x - 8}" y="{y}" width="16" height="10" fill="#4e5862" stroke="#f4efe4" stroke-width="1"/>'
                      f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 10}" stroke="#f4efe4" stroke-width="1"/>'
                      for x in (30, 90) for y in (46, 64))
            + f'<path d="M54,85 V68 a6,6 0 0 1 12,0 V85 Z" fill="#7d5a44" {LINE}/>'
            + f'<rect x="4" y="82" width="112" height="4" fill="#b7c98a" {LINE}/>'
            + "".join(f'<path d="M{x},82 q-3,-9 0,-14 q3,5 0,14 Z" fill="#4f7a4a"/>' for x in (8, 112)))


def farmhouse():
    # Hope Farm: a stone farmhouse with a timber barn beside it
    return (ground(58)
            + f'<rect x="10" y="44" width="50" height="41" fill="#ddcfb2" {LINE}/>'
            + f'<polygon points="6,46 35,24 64,46" fill="#7b6a58" {LINE}/>'
            + f'<rect x="44" y="16" width="7" height="20" fill="#ddcfb2" {LINE}/>'
            + windows([22, 48], 52, 7, 9) + windows([22, 48], 68, 7, 9)
            + f'<path d="M30,85 V66 h10 V85 Z" fill="#6f8f5a" {LINE}/>'
            + f'<rect x="64" y="52" width="46" height="33" fill="#9a6b45" {LINE}/>'
            + f'<polygon points="60,54 87,36 114,54" fill="#5d5a57" {LINE}/>'
            + "".join(f'<line x1="{x}" y1="54" x2="{x}" y2="85" stroke="{INK}" stroke-width=".7"/>' for x in (72, 80, 94, 102))
            + f'<rect x="80" y="62" width="14" height="23" fill="#c9a77d" {LINE}/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#f2c14e"/>' for x, y in ((64, 52), (72, 49), (80, 46), (88, 44), (96, 46), (104, 49))))


def townhouse():
    # Upwey House: a classic stone house with a porch, sash windows and a garden wall
    stone = "#eae1cc"
    return (ground(56)
            + f'<rect x="22" y="30" width="76" height="55" fill="{stone}" {LINE}/>'
            + f'<polygon points="18,32 32,18 88,18 102,32" fill="#6d6a69" {LINE}/>'
            + f'<rect x="30" y="8" width="7" height="14" fill="{stone}" {LINE}/><rect x="83" y="8" width="7" height="14" fill="{stone}" {LINE}/>'
            + windows([36, 60, 84], 38, 8, 14) + windows([36, 84], 60, 8, 16)
            + f'<polygon points="50,62 60,54 70,62" fill="{stone}" {LINE}/>'
            + f'<rect x="54" y="62" width="12" height="23" fill="#5f7686" {LINE}/>'
            + f'<rect x="4" y="74" width="18" height="11" fill="#d9cbb0" {LINE}/><rect x="98" y="74" width="18" height="11" fill="#d9cbb0" {LINE}/>'
            + "".join(f'<circle cx="{x}" cy="72" r="4" fill="#6f8f5a" {LINE}/>' for x in (10, 110)))


def villa():
    # The Italian Villa: terracotta roofs, a belvedere tower, arched windows and cypress trees
    render, tile = "#f1e4c8", "#c06a45"
    cypress = lambda x, h: f'<path d="M{x},86 C{x - 6},{86 - h / 2} {x - 2},{86 - h} {x},{86 - h - 4} C{x + 2},{86 - h} {x + 6},{86 - h / 2} {x},86 Z" fill="#4f6e45" {LINE}/>'
    arch = lambda x, y, w, h: f'<path d="M{x - w / 2},{y + h} V{y + w / 2} a{w / 2},{w / 2} 0 0 1 {w},0 V{y + h} Z" fill="#5f7686"/>'
    return (ground(58)
            + f'<rect x="18" y="44" width="84" height="41" fill="{render}" {LINE}/>'
            + f'<polygon points="14,46 24,38 96,38 106,46" fill="{tile}" {LINE}/>'
            + f'<rect x="46" y="16" width="22" height="30" fill="{render}" {LINE}/>'
            + f'<polygon points="42,18 57,9 72,18" fill="{tile}" {LINE}/>'
            + arch(52, 22, 4, 12) + arch(62, 22, 4, 12)
            + "".join(arch(x, 52, 7, 13) for x in (28, 40, 80, 92))
            + f'<path d="M50,85 V66 h20 V85" fill="none" {LINE}/>' + "".join(arch(x, 66, 5, 19) for x in (55, 65))
            + cypress(8, 46) + cypress(112, 52))


def courtyard():
    # Kingston Country Courtyard: Purbeck stone barns around a courtyard, with the sea beyond
    stone, roof = "#d9cfbd", "#7b746c"
    return (f'<path d="M0,40 Q30,36 60,40 T120,38 V50 H0 Z" fill="#c9dbe0"/>'
            + ground(58)
            + f'<rect x="6" y="50" width="40" height="35" fill="{stone}" {LINE}/><polygon points="2,52 26,38 50,52" fill="{roof}" {LINE}/>'
            + f'<rect x="74" y="50" width="40" height="35" fill="{stone}" {LINE}/><polygon points="70,52 94,38 118,52" fill="{roof}" {LINE}/>'
            + f'<rect x="38" y="60" width="44" height="25" fill="{stone}" {LINE}/><polygon points="34,62 60,48 86,62" fill="{roof}" {LINE}/>'
            + windows([16, 36, 84, 104], 60, 6, 8, sash=False)
            + f'<path d="M52,85 V72 a8,8 0 0 1 16,0 V85 Z" fill="#7d5a44" {LINE}/>'
            + "".join(f'<circle cx="{x}" cy="84" r="3" fill="{c}"/>' for x, c in ((44, "#e59775"), (76, "#f2c14e"))))


def pavilion():
    # Larmer Tree Gardens: an ornate garden pavilion among trees
    wood, roof = "#d9b984", "#3f6a5a"
    return (ground(58) + tree(14, 86, 1.1, "#5f8452") + tree(106, 86, 1.2)
            + f'<path d="M30,44 Q60,10 90,44 Z" fill="{roof}" {LINE}/>'
            + f'<line x1="60" y1="24" x2="60" y2="12" {LINE}/><circle cx="60" cy="11" r="2" fill="#e5b84b" {LINE}/>'
            + f'<rect x="28" y="44" width="64" height="6" fill="{wood}" {LINE}/>'
            + "".join(f'<rect x="{x}" y="50" width="4" height="35" fill="{wood}" {LINE}/>' for x in (32, 50, 66, 84))
            + "".join(f'<path d="M{a},50 q{(b - a) / 2},10 {b - a},0" fill="none" stroke="{wood}" stroke-width="2"/>' for a, b in ((36, 50), (54, 66), (70, 84)))
            + f'<rect x="26" y="83" width="68" height="3" fill="{wood}" {LINE}/>')


def almer():
    # Almer Manor: a country manor with the little village church beside it
    stone, roof = "#e7dcc4", "#6d6a69"
    return (ground(58)
            + f'<rect x="8" y="36" width="20" height="49" fill="#d6cbb4" {LINE}/>' + crenels(7, 29, 32, "#d6cbb4", 4.4, 4)
            + f'<path d="M14,56 V48 l4,-4 l4,4 V56 Z" fill="#4e5862"/>'
            + f'<rect x="32" y="40" width="80" height="45" fill="{stone}" {LINE}/>'
            + f'<polygon points="28,42 42,24 102,24 116,42" fill="{roof}" {LINE}/>'
            + f'<rect x="44" y="12" width="7" height="16" fill="{stone}" {LINE}/><rect x="93" y="12" width="7" height="16" fill="{stone}" {LINE}/>'
            + windows([44, 60, 88, 104], 48, 7, 12) + windows([44, 60, 88, 104], 66, 7, 13)
            + f'<polygon points="66,62 74,55 82,62" fill="{stone}" {LINE}/><rect x="69" y="62" width="10" height="23" fill="#5f7686" {LINE}/>')


def lake():
    # Morden Lake: a timber boathouse and jetty on the lake, with reeds and trees
    return (ground(58)
            + f'<ellipse cx="66" cy="80" rx="50" ry="9" fill="#b9d3da" {LINE}/>'
            + f'<rect x="20" y="46" width="44" height="30" fill="#b98a5e" {LINE}/>'
            + f'<polygon points="16,48 42,28 68,48" fill="#5d5a57" {LINE}/>'
            + "".join(f'<line x1="{x}" y1="48" x2="{x}" y2="76" stroke="{INK}" stroke-width=".7"/>' for x in (28, 36, 48, 56))
            + f'<rect x="34" y="56" width="16" height="20" fill="#f1e4c8" {LINE}/>'
            + f'<rect x="64" y="72" width="34" height="4" fill="#a77a52" {LINE}/>'
            + "".join(f'<line x1="{x}" y1="76" x2="{x}" y2="83" stroke="{INK}" stroke-width="1"/>' for x in (68, 80, 94))
            + "".join(f'<path d="M{x},84 q-2,-8 0,-13" fill="none" stroke="#4f7a4a" stroke-width="1.6"/>' for x in (104, 108, 112))
            + tree(108, 70, .9) + tree(10, 86, .8, "#5f8452"))


def orchardleigh():
    # Orchardleigh: a grand Victorian house with a tall tower and steep roofs
    stone, roof = "#e6dcc6", "#6d6a69"
    return (ground(58)
            + f'<rect x="10" y="44" width="74" height="41" fill="{stone}" {LINE}/>'
            + f'<polygon points="6,46 24,28 42,46" fill="{roof}" {LINE}/><polygon points="40,46 62,26 86,46" fill="{roof}" {LINE}/>'
            + f'<rect x="82" y="16" width="26" height="69" fill="{stone}" {LINE}/>'
            + f'<polygon points="80,18 95,4 110,18" fill="{roof}" {LINE}/>'
            + windows([18, 30, 52, 70], 52, 6, 11) + windows([18, 30, 52, 70], 68, 6, 12)
            + windows([95], 26, 7, 10) + windows([95], 44, 7, 12)
            + f'<path d="M90,85 V68 a5,5 0 0 1 10,0 V85 Z" fill="#7d5a44" {LINE}/>'
            + f'<ellipse cx="40" cy="88" rx="26" ry="3" fill="#b9d3da"/>')


def tithebarn():
    # a long medieval stone barn with a deep thatched roof and tall cart doors in the middle
    stone, thatch = "#d9c79f", "#b89a5e"
    return (ground(58)
            + f'<rect x="10" y="50" width="100" height="35" fill="{stone}" {LINE}/>'
            + f'<path d="M4,52 Q8,32 22,28 L98,28 Q112,32 116,52 Z" fill="{thatch}" {LINE}/>'
            + "".join(f'<line x1="{x}" y1="31" x2="{x - 3}" y2="50" stroke="#8f7442" stroke-width="1"/>' for x in range(20, 104, 9))
            + f'<path d="M48,85 V62 L60,54 L72,62 V85 Z" fill="{stone}" {LINE}/>'
            + f'<path d="M52,85 V64 h16 V85 Z" fill="#7d5a44" {LINE}/><line x1="60" y1="64" x2="60" y2="85" {LINE}/>'
            + "".join(f'<rect x="{x}" y="62" width="3" height="10" fill="#4f4a44"/>' for x in (24, 36, 84, 96))
            + tree(118, 86, .7))


ART = {"kingston": kingston, "abbots": abbots, "castle": lulworth, "gothic": gothic, "farm": farm, "hotel": hotel,
       "garden": garden, "well": well, "barn": barn, "manor": manor, "mapperton": mapperton, "farmhouse": farmhouse,
       "townhouse": townhouse, "villa": villa, "courtyard": courtyard, "pavilion": pavilion, "orchardleigh": orchardleigh,
       "almer": almer, "lake": lake, "tithebarn": tithebarn}

DEFS = ('<filter id="vm-sketch" x="-5%" y="-5%" width="110%" height="110%">'
        '<feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="7" result="n"/>'
        '<feDisplacementMap in="SourceGraphic" in2="n" scale="1.6"/></filter>')


def illustration(icon, title=None, cls="vn-art"):
    """A standalone illustration (cards, venue pages)."""
    t = f"<title>{title}</title>" if title else ""
    role = f'role="img" aria-label="{title}"' if title else 'aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="0 -2 120 94" {role} focusable="false">{t}<defs>{DEFS}</defs>'
            f'<g filter="url(#vm-sketch)">{ART[icon]()}</g></svg>')


# ---------------- the map ----------------

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# towns for orientation; "end" puts the name to the left of the dot, clear of a venue's line
TOWNS = [("Sherborne", -2.517, 50.947, "start"), ("Shaftesbury", -2.1956, 51.0059, "below"),
         ("Bridport", -2.758, 50.7336, "start"),
         ("Lyme Regis", -2.936, 50.725, "below"), ("Dorchester", -2.4369, 50.7154, "end"), ("Weymouth", -2.456, 50.614, "below"),
         ("Poole", -1.987, 50.715, "below"), ("Bournemouth", -1.88, 50.72, "start"),
         ("Wareham", -2.112, 50.687, "end")]
COUNTY_LABELS = [("Somerset", 360, 92), ("Devon", 222, 432), ("Wiltshire", 700, 82), ("Hampshire", 905, 232)]
# the part of the projected map that's shown: Dorset with a margin of its neighbours
VIEW = (176, -64, 812, 672)
SHOWROOM = ("Our showroom", -2.508, 50.706)


def load_map():
    return json.load(open(os.path.join(ROOT, "data", "dorset-map.json"), encoding="utf-8"))


def project(m, lon, lat):
    lon0, lon1, lat0, lat1 = m["bounds"]
    return (lon - lon0) / (lon1 - lon0) * m["w"], (lat1 - lat) / (lat1 - lat0) * m["h"]


def inside(pt, rings):
    x, y = pt
    hit = False
    for ring in rings:
        for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                hit = not hit
    return hit


def rings_of(d):
    return [[tuple(map(float, p.split(","))) for p in part.strip("MZ ").split()] for part in d.split("Z") if part.strip()]


def name_lines(v):
    return v["short"].upper().split(" ", 1) if len(v["short"]) > 14 else [v["short"].upper()]


def label_box(lx, ly, lines):
    """The area a venue's drawing and name take up on the map (names are about 7.3 units a letter)."""
    half = max(42, max(len(t) for t in lines) * 3.65 + 4)
    return lx - half, ly - 50, lx + half, ly + (30 if len(lines) > 1 else 20)


def town_box(m, name, lon, lat, anchor):
    x, y = project(m, lon, lat)
    w = len(name) * 6.7
    tx, ty = {"start": (x + 5, y - 4), "end": (x - 5 - w, y - 4), "below": (x - w / 2, y + 13)}[anchor]
    return tx - 2, ty - 10, tx + w + 2, ty + 3


def leader(px, py, box, gap=4):
    """The dotted line from a venue's pin towards its drawing, stopping short of the drawing and its name (none when
    the pin sits right by them)."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = cx - px, cy - py
    if x0 - gap <= px <= x1 + gap and y0 - gap <= py <= y1 + gap:
        return ""
    # where the line from the pin to the middle of the box first meets the box
    ts = [((lo - p0) / d, (hi - p0) / d) for lo, hi, p0, d in ((x0, x1, px, dx), (y0, y1, py, dy)) if d]
    t_enter = max(min(a, b) for a, b in ts)
    length = math.hypot(dx, dy) or 1
    t_end = max(t_enter - gap / length, 0)
    ex, ey = px + dx * t_end, py + dy * t_end
    if math.hypot(ex - px, ey - py) < 8:
        return ""
    return (f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#8a8178" stroke-width="1.2" '
            f'stroke-dasharray="2 3" pointer-events="none"/>')


def venue_map(venues, url_of):
    m = load_map()
    w, h = m["w"], m["h"]
    dorset = m["counties"]["Dorset"]
    rings = rings_of(dorset)
    out = [f'<svg class="vm" viewBox="{" ".join(map(str, VIEW))}" role="group" aria-labelledby="vm-title">'
           f'<title id="vm-title">Illustrated map of Dorset showing the wedding venues we have styled</title>'
           f'<defs>{DEFS}<clipPath id="vm-dorset"><path d="{dorset}"/></clipPath></defs>',
           f'<rect width="{w:.0f}" height="{h:.0f}" fill="#e4eef1"/>']
    # sea ripples
    rnd = random.Random(11)
    for _ in range(46):
        x, y = rnd.uniform(20, w - 20), rnd.uniform(h * .62, h - 12)
        if not inside((x, y), rings) and not any(inside((x, y), rings_of(m["counties"][c])) for c in ("Devon", "Hampshire")):
            out.append(f'<path d="M{x:.0f},{y:.0f} q4,-3 8,0 t8,0" fill="none" stroke="#bcd3da" stroke-width="1.6" stroke-linecap="round"/>')
    for name in ("Devon", "Somerset", "Wiltshire", "Hampshire"):
        out.append(f'<path d="{m["counties"][name]}" fill="#ebe8e3" stroke="#ffffff" stroke-width="2.2" stroke-linejoin="round"/>')
    for name, x, y in COUNTY_LABELS:
        out.append(f'<text class="vm-county" x="{x}" y="{y}" text-anchor="middle">{name.upper()}</text>')
    # Dorset: a white halo, the land, soft hills
    out.append(f'<path d="{dorset}" fill="#ffffff" stroke="#ffffff" stroke-width="16" stroke-linejoin="round"/>')
    out.append(f'<path d="{dorset}" fill="#e6eab8"/>')
    hills = [(470, 230, 120, 60), (360, 330, 110, 50), (640, 250, 110, 70), (560, 380, 90, 40), (720, 330, 70, 40), (300, 280, 60, 30)]
    out.append('<g clip-path="url(#vm-dorset)">' + "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#d4de9f" opacity=".85"/>' for x, y, rx, ry in hills) + "</g>")
    # trees, scattered inside Dorset and away from the venue drawings
    keep = [(v["label"][0], v["label"][1]) for v in venues] + [project(m, v["lon"], v["lat"]) for v in venues]
    for name, lon, lat, anchor in TOWNS:     # and clear of the town names
        x, y = project(m, lon, lat)
        n = len(name) * 3.2
        keep += [(x + (n if anchor == "start" else -n if anchor == "end" else 0) * k, y) for k in (0, .5, 1)]
    # and off the dotted lines
    on_lines = []
    for v in venues:
        l = leader(*project(m, v["lon"], v["lat"]), label_box(*v["label"], name_lines(v)))
        if l:
            x1, y1, x2, y2 = (float(n) for n in re.search(r'x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)"', l).groups())
            on_lines += [(x1 + (x2 - x1) * k / 20, y1 + (y2 - y1) * k / 20) for k in range(21)]
    trng = random.Random(5)
    trees = []
    for _ in range(900):
        x, y = trng.uniform(230, 860), trng.uniform(80, 520)
        if inside((x, y), rings) and all(math.hypot(x - a, y - b) > 52 for a, b in keep) and all(math.hypot(x - a, y - b) > 26 for a, b in trees) \
                and all(math.hypot(x - a, y - 7 - b) > 13 for a, b in on_lines):
            trees.append((x, y))
        if len(trees) >= 34:
            break
    for x, y in trees:
        c = trng.choice(["#7f9e62", "#6a8d58", "#93ad70"])
        out.append(f'<g class="vm-tree"><rect x="{x - 1:.0f}" y="{y - 4:.0f}" width="2" height="5" fill="#8a6a4f"/>'
                   f'<path d="M{x:.0f},{y - 16:.0f} L{x + 6:.0f},{y - 3:.0f} L{x - 6:.0f},{y - 3:.0f} Z" fill="{c}"/></g>')
    # towns
    for name, lon, lat, anchor in TOWNS:
        x, y = project(m, lon, lat)
        tx, ty, ta = {"start": (x + 5, y - 4, "start"), "end": (x - 5, y - 4, "end"), "below": (x, y + 13, "middle")}[anchor]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="#9a9187"/>'
                   f'<text class="vm-town" x="{tx:.1f}" y="{ty:.1f}" text-anchor="{ta}">{name.upper()}</text>')
    sx, sy = project(m, SHOWROOM[1], SHOWROOM[2])
    out.append(f'<a class="vm-showroom" href="/showroom" aria-label="Our showroom: book a visit">'
               f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="5" fill="#898c6b" stroke="#fff" stroke-width="2"/>'
               # a peach label, so the showroom stands out from the towns
               f'<rect class="vm-showroom-pill" x="{sx + 2:.1f}" y="{sy + 5.5:.1f}" width="99" height="14" rx="7" fill="#e59775"/>'
               f'<text x="{sx + 8:.1f}" y="{sy + 15.5:.1f}">OUR SHOWROOM</text></a>')
    # a boat
    out.append('<g transform="translate(790 520)"><path d="M0,0 L22,0 L18,6 L4,6 Z" fill="#8a6a4f"/><path d="M11,-1 V-22 L22,-3 Z" fill="#fff" stroke="#bcd3da"/></g>')
    # venues: a pin at the real place, a dashed line to the drawing, the drawing and its name. The lines go in
    # first, under every drawing and name, and each stops short of its own drawing and name
    out.append('<g class="vm-leaders">' + "".join(
        leader(*project(m, v["lon"], v["lat"]), label_box(*v["label"], name_lines(v))) for v in venues) + "</g>")
    for v in venues:
        px, py = project(m, v["lon"], v["lat"])
        lx, ly = v["label"]
        lines = name_lines(v)
        text = "".join(f'<tspan x="{lx}" dy="{0 if i == 0 else 11}">{t}</tspan>' for i, t in enumerate(lines))
        out.append(
            f'<a class="vm-venue" href="{url_of(v)}" aria-label="Wedding styling at {v["name"]}">'
            # venues we've styled get a solid peach pin; "further afield" ones an outlined pin
            + (f'<circle class="vm-pin" cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="#fff" stroke="#e59775" stroke-width="2.2" pointer-events="none"/>'
               if v.get("further") else
               f'<circle class="vm-pin" cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="#e59775" stroke="#fff" stroke-width="2" pointer-events="none"/>')
            # a still, invisible hit area over the drawing and its name, so the lift on hover can't move the
            # target out from under the pointer; the drawing is placed by the outer group and lifted by the inner one
            + f'<rect class="vm-hit" x="{lx - 40}" y="{ly - 50}" width="80" height="{80 if len(lines) > 1 else 70}" rx="6" fill="transparent" pointer-events="all"/>'
            f'<g transform="translate({lx - 33} {ly - 46}) scale(.55)" pointer-events="none"><g class="vm-art"><g filter="url(#vm-sketch)">{ART[v["icon"]]()}</g></g></g>'
            f'<text class="vm-name" x="{lx}" y="{ly + 16}" text-anchor="middle" pointer-events="none">{text}</text></a>')
    out.append("</svg>")
    return "".join(out)
