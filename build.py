"""Build the five standalone typefaces. Run from this folder."""
import string, json, math
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.colorLib.builder import buildCOLR,buildCPAL

history={
 'liberalism@2004':('government defends liberty',9039235),
 'liberalism@2014':('liberty and equality',640261363),
 'liberalism@2024':('rights, liberty, consent',1261970259),
 'democracy@2004':('citizens can change laws',9010988),
 'democracy@2014':('equal participation',640278523),
 'democracy@2024':('power rests with people',1265626262)}
fine={
 'self-service':'you do the work','patient responsibility':'you pay',
 'contact support':'you chase a fix','automatic renewal':'silence renews',
 'opt out':'refusal takes work','failure to respond':'silence has a cost',
 'at your convenience':'on your time','please resubmit':'you repeat the work',
 'allow 30 days':'you wait','check back later':'you keep watch',
 'action required':'your next task','keep a copy':'you keep the record'}
specs={
 'In the Pocket':('Type plays and a space, then use X x o + - . to draw a beat.','plays X..o+x--X.x.o.x.','plays x-..o.+.'),
 'Selvedge':('Type ~ and a word to weave a ribbon of geometric tiles.','~counterpoint counterpoint','~bookkeeper'),
 'Says Who':('Flag stock phrases with editorial questions and suggested edits.','Our seamless, world-class service','Click here to utilize it'),
 'At Your Expense':('See who does the work hidden in everyday notices.','Self-service. Contact support.','Automatic renewal, opt out.'),
 'As Of':('Type a concept and year to see the emphasis of an old Wikipedia definition.','liberalism@2004','democracy@2024')}

def poly(p,pts):
 p.moveTo(pts[0])
 for pt in pts[1:]: p.lineTo(pt)
 p.closePath()

def rect(p,x,y,w,h):
 poly(p,[(x,y),(x,y+h),(x+w,y+h),(x+w,y)])

def build(name):
 f=TTFont('DMMono_400Regular.ttf',recalcTimestamp=False)
 for tag in ['GSUB','GPOS','GDEF']: del f[tag]
 stem=name.replace(' ','')
 names=f['name']
 for k,v in {1:name,2:'Regular',3:'1.000;ZZPL;'+stem,4:name,5:'Version 1.000',6:stem+'-Regular',16:name,17:'Regular',13:'SIL Open Font License 1.1'}.items():
  names.removeNames(nameID=k)
  names.setName(v,k,3,1,1033)
 f['post'].isFixedPitch=0
 f['head'].fontRevision=1
 cmap=f.getBestCmap()
 def ids(s):return ' '.join(cmap[ord(c)] for c in s)
 layers={}
 def put(key,p,w=600,color=None):
  g=p.glyph()
  f['glyf'][key]=g
  g.recalcBounds(f['glyf'])
  f['hmtx'][key]=(w,g.xMin)
  if color is not None:
   layer=key+'Ink'
   f['glyf'][layer]=g
   f['hmtx'][layer]=(w,g.xMin)
   layers[key]=[(layer,color)]
 rules=[]
 defs=['@word = ['+ids(string.ascii_letters+string.digits+'_')+'];']
 if name in ('In the Pocket','Selvedge'):
  groove=name=='In the Pocket'
  chars='Xxo+.-' if groove else string.ascii_letters+string.digits+' .,!?'
  prefix='plays ' if groove else '~'
  defs+=['@input = ['+ids(chars)+'];']
  for phase in range(4):
   tiles=[]
   for i,ch in enumerate(chars):
    key='tile%dg%d'%(phase,i)
    tiles.append(key)
    p=TTGlyphPen(None)
    if groove:
     x=100 if phase==0 else 35
     rect(p,x,0,565-x,44)
     if phase==0:rect(p,15,0,34,740)
     if i<3:rect(p,x,90,565-x,[650,442,210][i])
     if i==3:
      rect(p,265,170,76,330)
      rect(p,137,297,332,76)
     if i==5:rect(p,0,238,600,85)
     color=[0,1,2,3,2,1][i]
    else:
     # Quarter-turns of a tile with matching edge midpoints.
     def shape(points):
      for _ in range(phase):points=[(600-y,x) for x,y in points]
      poly(p,points)
     t=48+9*(i%6)
     shape([(0,300-t),(0,300+t),(300-t,600),(300+t,600)])
     shape([(600,300+t),(600,300-t),(300+t,0),(300-t,0)])
     r=32+13*((i//6)%6)
     if i%2:shape([(300-r,300),(300,300+r),(300+r,300),(300,300-r)])
     else:rect(p,300-r,300-r,2*r,2*r)
     color=(i+phase)%4
    put(key,p,color=color)
   defs.append('@p%d = [%s];'%(phase,' '.join(tiles)))
  if groove:rules.append("ignore sub @word "+ids(prefix)+" @input';")
  rules.append("sub "+ids(prefix)+" @input' by @p0;")
  for j in range(4):rules.append("sub @p%d @input' by @p%d;"%(j,(j+1)%4))
 else:
  table={'Says Who':json.load(open('style.json')),'At Your Expense':fine,
         'As Of':{k:v[0] for k,v in history.items()}}[name]
  base=f.getGlyphSet()
  for i,(word,note) in enumerate(table.items()):
   key='note%d'%i
   p=TTGlyphPen(None)
   scale=.63
   label='['+note+']'
   for j,c in enumerate(label):
    base[cmap[ord(c)]].draw(TransformPen(p,(scale,0,0,scale,125+378*j,86)))
   put(key,p,250+378*len(label),{'Says Who':3,'At Your Expense':0,'As Of':1}[name])
   for variant in dict.fromkeys([word,word.capitalize(),word.upper()]):
    end=ids(variant[-1])
    pattern=ids(variant[:-1])+" "+end+"'"
    rules+=['ignore sub @word '+pattern+', '+pattern+' @word;',
            'sub '+pattern+' by '+end+' '+key+';']
 addOpenTypeFeaturesFromString(f,'\n'.join(['languagesystem DFLT dflt;','languagesystem latn dflt;',*defs,'feature calt {',*rules,'} calt;']))
 f['COLR']=buildCOLR(layers,version=0)
 f['CPAL']=buildCPAL([[(.05,.39,.39,1.),(.22,.29,.72,1.),(.47,.32,.61,1.),(.76,.24,.12,1.)]])
 f.flavor='woff2'
 f.save(stem+'.woff2')

if __name__=='__main__':
 for n in specs:build(n)
