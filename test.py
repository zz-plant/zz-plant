import io
import uharfbuzz as hb
from build import TTFont,specs,history,fine,json
for name,(_,demo,other) in specs.items():
 f=TTFont(name.replace(' ','')+'.woff2')
 f.flavor=None
 raw=io.BytesIO()
 f.save(raw)
 font=hb.Font(hb.Face(raw.getvalue()))
 def shape(t):
  b=hb.Buffer()
  b.add_str(t)
  b.guess_segment_properties()
  hb.shape(font,b)
  assert all(g.codepoint for g in b.glyph_infos)
  return [f.getGlyphName(g.codepoint) for g in b.glyph_infos]
 def plain(t):return [f.getBestCmap()[ord(c)] for c in t]
 for s in [demo,other]:
  assert shape(s)!=plain(s),s
 for s in ['everybody robustly', 'displays x...', 'the cat ran', 'democracy@1995','opt outside']:
  assert shape(s)==plain(s),s
 table={'Says Who':json.load(open('style.json')),'At Your Expense':fine,'As Of':history}.get(name)
 if table:
  for i,k in enumerate(table):
   for s in [k,k.capitalize(),k.upper()]:
    assert shape(s)==plain(s)+['note'+str(i)],s
    for w in ['a'+s,s+'s']:
     assert shape(w)==plain(w),w
  assert len(shape(demo))==len(demo)+ (1 if name=='As Of' else 2)
 else:
  prefix='plays ' if name=='In the Pocket' else '~'
  for s in [demo,other]:
   for j,g in enumerate(shape(s)[len(prefix):]):assert g.startswith('tile%dg'%(j%4)),(s,j,g)
 print(name,'OK')
