from catalog import *
from fontTools.ttLib import TTFont
import uharfbuzz as hb, io

for i, stem in enumerate(stems):
    for ext in ["ttf", "woff2"]:
        path = stem + "." + ext
        f = TTFont(path)
        f.flavor = None
        raw = io.BytesIO()
        f.save(raw)
        font = hb.Font(hb.Face(raw.getvalue()))

        def shape(s):
            b = hb.Buffer()
            b.add_str(s)
            b.guess_segment_properties()
            hb.shape(font, b)
            glyphs = [f.getGlyphName(g.codepoint) for g in b.glyph_infos]
            assert ".notdef" not in glyphs, s
            return glyphs

        def plain(s):
            return [f.getBestCmap()[ord(c)] for c in s]

        for s in examples[i]:
            a = shape(s)
            assert a != plain(s), s
            if ext == "ttf":
                print(
                    s,
                    [g for g in a if g.startswith(("cost", "note", "pad", "line"))][
                        :18
                    ],
                )
        for s in [
            "robustly",
            "a verylongword",
            "displays x..",
            "5/8",
            "3:4",
            "!9/8!",
            "opt outside",
            "hello there",
            "simplyput",
            "feminism@example.com",
            "xfeminism@2012",
            "xnoncompliant",
            "click heretofore",
        ]:
            assert shape(s) == plain(s), (s, shape(s))
        if i == 0:
            assert shape("~ABC")[2:] != shape("~DBC")[2:]
        if i == 1:
            for n in range(2, 17):
                for k in range(1, n + 1):
                    a = shape(f"!{k}/{n}!")
                    assert len(a) == n and sum(bool(int(g[3:]) & 2) for g in a) == k
            assert [int(g[3:]) % 4 for g in shape("!3:4!")] == [
                3,
                0,
                0,
                1,
                2,
                0,
                1,
                0,
                2,
                1,
                0,
                0,
            ]
        if i == 2:
            assert [
                g
                for g in shape("Opt out. Contact support. Follow up.")
                if g.startswith("cost")
            ] == ["cost1", "cost2", "cost3"]
        if i in [2, 4]:
            for k in (burdens if i == 2 else style):
                for v in [k, k.capitalize(), k.upper()]:
                    assert shape(v) != plain(v), v
                    for x in [v + "s", "b" + v]:
                        assert shape(x) == plain(x), x
        if i == 3:
            for title, rows in history.items():
                for date, rev, h in rows:
                    y = date[:4]
                    s = title + "@" + y
                    got = "".join(
                        chr(int(g[5:])) for g in shape(s) if g.startswith("small")
                    )
                    expected = [r[2] for r in rows if r[0].startswith(y)][-1]
                    assert got == "  [" + y + " / " + expected + "...]", (
                        s,
                        got,
                        expected,
                    )
        print(path, "OK", flush=True)
