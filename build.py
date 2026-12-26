from catalog import *
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.colorLib.builder import buildCOLR, buildCPAL
import math, string, sys


def pen():
    return TTGlyphPen(None)


def poly(p, points):
    p.moveTo(points[0])
    for t in points[1:]:
        p.lineTo(t)
    p.closePath()


def box(p, x, y, w, h):
    poly(p, [(x, y), (x, y + h), (x + w, y + h), (x + w, y)])


def cls(keys):
    return "[" + " ".join(keys) + "]"


def build(index):
    name, stem = names[index], stems[index]
    f = TTFont(bases[index] + "_400Regular.ttf", recalcTimestamp=False)
    for tag in ["GSUB", "GPOS", "GDEF", "DSIG"]:
        if tag in f:
            del f[tag]
    nt = f["name"]
    for k, v in {
        1: name,
        2: "Regular",
        3: "2.000;ZZPL;" + stem,
        4: name,
        5: "Version 2.000",
        6: stem + "-Regular",
        16: name,
        17: "Regular",
        13: "SIL Open Font License 1.1",
    }.items():
        nt.removeNames(nameID=k)
        nt.setName(v, k, 3, 1, 1033)
    f["post"].isFixedPitch = 0
    f["head"].fontRevision = 2
    cmap = f.getBestCmap()

    def letters(s):
        return [cmap[ord(c)] for c in s]

    def ids(s):
        return " ".join(letters(s))

    base = f.getGlyphSet()
    colors = {}

    def put(key, p, w, color=None):
        g = p.glyph()
        f["glyf"][key] = g
        g.recalcBounds(f["glyf"])
        f["hmtx"][key] = (w, g.xMin)
        if color != None:
            layer = key + "Ink"
            f["glyf"][layer] = g
            f["hmtx"][layer] = (w, g.xMin)
            colors[key] = [(layer, color)]
        return key

    def draw(p, text, x, y, scale):
        for k in letters(text):
            base[k].draw(TransformPen(p, (scale, 0, 0, scale, x, y)))
            x += scale * base[k].width
        return round(x)

    defs = [
        "languagesystem DFLT dflt;",
        "languagesystem latn dflt;",
        "@word = " + cls(letters(string.ascii_letters + string.digits + "_")) + ";",
    ]
    lookups = []

    def lookup(rules):
        key = "Stage" + str(len(lookups))
        lookups.append(
            "lookup "
            + key
            + " useExtension {\n"
            + "\n".join(rules)
            + "\n} "
            + key
            + ";"
        )

    def append(rules, s, extra, guard="@word"):
        pattern = ids(s[:-1]) + " " + ids(s[-1]) + "'"
        rules.extend(
            [
                "ignore sub @word " + pattern + ", " + pattern + " " + guard + ";",
                "sub " + pattern + " by " + ids(s[-1]) + " " + extra + ";",
            ]
        )

    if index == 0:
        # Eight loom states. Every transition shares the same eight edge anchors.
        chars = string.ascii_letters + string.digits + " .,!?"
        defs += ["@input = " + cls(letters(chars)) + ";"]
        rules = ["sub " + ids("~") + " @input' by @s0;"]
        incoming = [[] for _ in range(8)]
        for state in range(8):
            keys = []
            for i, c in enumerate(chars):
                key = "weave%dg%d" % (state, i)
                keys.append(key)
                nxt = (state * 3 + 1 + i * 5) % 8
                incoming[nxt].append(key)
                pieces = [pen() for _ in range(5)]
                box(pieces[0], 0, -140, 680, 1040)
                for j in range(8):
                    y = -40 + j * 120
                    swing = (1 if j % 2 == 0 else -1) * (
                        120 if (nxt >> (j // 2 % 3)) & 1 else 0
                    )
                    a = pieces[1 + (state + j // 2 + i) % 3]
                    pts = [
                        (0, y),
                        (100, y),
                        (250, y + swing),
                        (430, y + swing),
                        (580, y),
                        (680, y),
                    ]
                    for shift in [-16, 16]:
                        poly(
                            a,
                            [(x, z + shift + 12) for x, z in pts]
                            + [(x, z + shift - 12) for x, z in reversed(pts)],
                        )
                    if (i + state + j) % 3 == 0:
                        poly(
                            pieces[4],
                            [(284, y), (340, y + 48), (396, y), (340, y - 48)],
                        )
                    if swing and j % 2 == (state % 2):
                        for x in [175, 505]:
                            box(pieces[4], x - 15, y + swing // 2 - 15, 30, 30)
                flat = pen()
                colors[key] = []
                for j, p in enumerate(pieces):
                    if not p.points:
                        continue
                    part = key + "c" + str(j)
                    put(part, p, 680)
                    colors[key].append((part, [4, 5, 6, 7, 8][j]))
                    if j:
                        f["glyf"][part].draw(flat, f["glyf"])
                put(key, flat, 680)
            defs += ["@s%d = %s;" % (state, cls(keys))]
        for j, keys in enumerate(incoming):
            rules.append("sub " + cls(keys) + " @input' by @s%d;" % j)
        lookup(rules)
    elif index == 1:
        # Render each cell once, then compose the possible bars from those cells.
        for j in range(16):
            p = pen()
            for r in range(2):
                y = 18 + 380 * r
                if j & (1 << r):
                    box(p, 44, y, 295, 308)
                else:
                    for x in [44, 310]:
                        box(p, x, y, 29, 308)
                    for z in [y, y + 279]:
                        box(p, 44, z, 295, 29)
            if j & 4:
                box(p, 0, -68, 380, 40)
            if j & 8:
                box(p, 0, 765, 380, 38)
            put("pad" + str(j), p, 380, [9, 0, 1, 3][j % 4])
        bars = {}

        def hits(k, n, r=0):
            return {(j * n // k + r) % n for j in range(k)}

        def bar(a, b, n):
            return " ".join(
                "pad" + str((i in b) + 2 * (i in a) + 4 * (i % 4 == 0) + 8 * (i == 0))
                for i in range(n)
            )

        for n in range(2, 17):
            for k in range(1, n + 1):
                a = hits(k, n)
                s = f"{k}/{n}"
                bars[s] = bar(a, set(), n)
                for r in range(n):
                    bars[s + ">" + str(r)] = bar(hits(k, n, r), set(), n)
                for m in range(1, n + 1):
                    bars[s + "|" + str(m) + "/" + str(n)] = bar(a, hits(m, n), n)
        for k in range(2, 9):
            for m in range(2, 9):
                n = math.lcm(k, m)
                if n <= 32:
                    bars[f"{k}:{m}"] = bar(hits(k, n), hits(m, n), n)
        # Explicit introducer prevents dates, ratios and ordinary fractions from changing.
        rules = []
        expand = []
        for j, s in enumerate(sorted(bars, key=len, reverse=True)):
            k = put("bar" + str(j), pen(), 0)
            rules.append("sub " + ids("!" + s + "!") + " by " + k + ";")
            expand.append("sub " + k + " by " + bars[s] + ";")
        for z in range(0, len(rules), 500):
            lookup(rules[z : z + 500])
        for z in range(0, len(expand), 500):
            lookup(expand[z : z + 500])
        chars = "Xxo+.-"
        defs.append("@step = " + cls(letters(chars)) + ";")
        for j in range(4):
            keys = []
            for i, c in enumerate(chars):
                p = pen()
                box(p, 25, 0, 410, 36)
                if j == 0:
                    box(p, 0, -75, 460, 40)
                if i < 3:
                    box(p, 25, 78, 410, [650, 433, 215][i])
                if i == 3:
                    box(p, 195, 162, 70, 318)
                    box(p, 72, 286, 316, 70)
                if i == 5:
                    box(p, 0, 262, 460, 68)
                keys.append(put(f"step{j}g{i}", p, 460, [0, 1, 2, 3, 9, 1][i]))
            defs.append("@row%d = %s;" % (j, cls(keys)))
        lookup(
            [
                "ignore sub @word " + ids("plays ") + " @step';",
                "sub " + ids("plays ") + " @step' by @row0;",
            ]
            + ["sub @row%d @step' by @row%d;" % (j, (j + 1) % 4) for j in range(4)]
        )
    elif index == 3:
        # One token per article, then context selects a dated gloss. Expand only at the end.
        tokens = []
        yearrules = []
        out = []
        fallback = []
        restore = []
        topics = []
        for i, c in enumerate(string.printable[:95]):
            p = TTGlyphPen(base)
            w = draw(p, c, 0, 120, 0.70)
            put("small" + str(ord(c)), p, w, 1)
        for i, (title, rows) in enumerate(history.items()):
            token = put("topic" + str(i), pen(), 0)
            topics.append(token)
            restore.append("sub " + token + " by " + ids(title + "@") + ";")
            tokens.append("sub " + ids(title + "@") + " by " + token + ";")
            p = pen()
            box(p, 80, 288, 1930, 22)
            for date, rev, h in rows:
                x = 80 + int((int(date[:4]) - 2001) * 76)
                box(p, x, 200, 27, 196)
            timeline = put("line" + str(i), p, 2110, 3)
            fallback.append(
                "sub " + token + " by " + ids(title + "@") + " " + timeline + ";"
            )
            for j, (date, rev, h) in enumerate(rows):
                start = int(date[:4])
                stop = int(rows[j + 1][0][:4]) if j + 1 < len(rows) else 2027
                if start >= stop:
                    continue
                note = put(f"date{i}g{j}", pen(), 0)
                short = "  [" + str(start) + " / " + h + "...]"
                out.append(
                    "sub "
                    + note
                    + " by "
                    + " ".join("small" + str(ord(c)) for c in short)
                    + ";"
                )
                for decade in range(200, 203):
                    digits = [
                        str(y % 10) for y in range(start, stop) if y // 10 == decade
                    ]
                    if not digits:
                        continue

                    # Preserve the exact final digit in a separate one-to-many lookup.
                    for digit in digits:
                        pat = token + " " + ids(str(decade)) + " " + ids(digit) + "'"
                        yearrules.append(
                            "sub " + pat + " by " + ids(digit) + " " + note + ";"
                        )
        lookup(tokens)
        defs.append("@topics = " + cls(topics) + ";")
        defs.append("@mail = " + cls(letters(string.ascii_letters + "_")) + ";")
        defs.append("lookup Undo useExtension { " + " ".join(restore) + " } Undo;")
        lookup(["sub @word @topics' lookup Undo;", "sub @topics' lookup Undo @mail;"])

        for k in range(0, len(yearrules), 900):
            lookup(yearrules[k : k + 900])
        lookup(fallback)
        for k in range(0, len(out), 350):
            lookup(out[k : k + 350])
    else:
        rules = []
        notes = []
        table = burdens if index == 2 else style
        if not all(
            isinstance(k, str)
            and k.isascii()
            and len(k) > 1
            and isinstance(v, str)
            and v.isascii()
            and len(v) < 48
            for k, v in table.items()
        ):
            raise ValueError("Use ASCII phrase keys and short prompts")
        for i, (k, v) in enumerate(table.items()):
            p = pen()
            if index == 2:
                w = draw(p, v.upper(), 110, 118, 0.78) + 100
                for y in [0, 770]:
                    box(p, 30, y, w - 60, 28)
                for x in [30, w - 58]:
                    box(p, x, 0, 28, 778)
            else:
                w = draw(p, v, 244, 220, 0.60) + 78
                poly(p, [(34, 120), (134, 400), (234, 120), (134, 274)])
                box(p, 235, 108, w - 260, 26)
            key = put("note" + str(i), p, w, 3)
            notes.append(key)
            for s in dict.fromkeys([k, k.upper(), k.capitalize()]):
                append(rules, s, key)
        lookup(rules)
        if index == 2:
            # Count recognized phrases within one shaping run. Carry a running state over ordinary text.
            defs += ["@notes = " + cls(notes) + ";"]
            plain = list(dict.fromkeys(letters(string.printable[:95])))
            defs += ["@plain = " + cls(plain) + ";"]
            marks = []
            chain = []
            finish = []
            for j in range(1, 7):
                p = pen()
                w = draw(p, "#" + str(j) + ("+" if j == 6 else ""), 70, 132, 0.78) + 70
                mark = put("cost" + str(j), p, w, 0)
                marks.append(mark)
                state = []
                for i, g in enumerate(plain):
                    k = f"carry{j}g{i}"
                    state.append(k)
                    f["glyf"][k] = f["glyf"][g]
                    f["hmtx"][k] = f["hmtx"][g]
                defs.append("@carry%d = %s;" % (j, cls(state)))
                defs.append("@after%d = %s;" % (j, cls(state + [mark])))
                chain.extend(
                    [
                        "sub @after%d @plain' by @carry%d;" % (j, j),
                        "sub @after%d cost1' by cost%d;" % (j, min(j + 1, 6)),
                    ]
                )
                finish.append("sub @carry%d by @plain;" % j)
            lookup(["sub " + k + " by " + k + " cost1;" for k in notes])
            # The stamp itself is between the last character and the tally.
            chain = [s.replace(" cost1'", " @notes cost1'") for s in chain]
            lookup(chain)
            lookup(finish)
    palette = [
        "007369",
        "3645a1",
        "795692",
        "bd3922",
        "132b3a",
        "f3bf63",
        "f17f61",
        "55bdae",
        "fff6ce",
        "859299",
    ]
    addOpenTypeFeaturesFromString(
        f,
        "\n".join(
            defs
            + lookups
            + ["feature calt {"]
            + ["lookup Stage%d;" % i for i in range(len(lookups))]
            + ["} calt;"]
        ),
    )
    f["COLR"] = buildCOLR(colors, version=0)
    f["CPAL"] = buildCPAL(
        [[tuple(v / 255 for v in bytes.fromhex(h)) + (1.0,) for h in palette]]
    )
    f.save(stem + ".ttf")
    f.flavor = "woff2"
    f.save(stem + ".woff2")
    print(stem, len(f.getGlyphOrder()), flush=True)


if __name__ == "__main__":
    for i in (map(int, sys.argv[1:]) if len(sys.argv) > 1 else range(5)):
        build(i)
