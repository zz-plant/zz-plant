from catalog import *
from html import escape

titles = [
    "Weave a name",
    "Find the shared beat",
    "Count the work",
    "Read across time",
    "Question the copy",
]
details = [
    "Begin with ~ and type letters, numbers, spaces or . , ! ? Each character sets the next tile. Change the first letter and watch the rest of the fabric shift. End with a semicolon.",
    "Wrap a rhythm in ! marks. Try 5/8 for five evenly spaced hits, 5/8>2 for a two-step rotation, 3/8|5/8 for two rows or 3:4 for a shared cycle. Red marks a collision. For a single manual row, type plays and a space, then use X x o + - .",
    "The red stamps interpret common instructions. The green number counts matches in the current stretch of text, up to six. It resets when text shaping restarts. It cannot measure a person’s actual effort.",
    "Type a lowercase topic followed by @ for a timeline, then a year through 2026. Ticks show recorded changes. Brackets give the start year and leading words of the latest recorded entry by that year. The record is sampled. Read the linked revisions for context.",
    "The proof marks suggest a question or a shorter phrase. Try the prompts below or edit style.json and rebuild your own edition. These are editorial suggestions. Context still matters.",
]
css = """
*{box-sizing:border-box}body{margin:auto;max-width:1240px;padding:32px 5%;color:#192f38;background:#faf7f0;font:16px/1.5 system-ui}
header,nav,section>div,.downloads{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
header{font:600 12px monospace;letter-spacing:.12em;border-bottom:2px solid;padding-bottom:12px}a{color:inherit;text-underline-offset:4px}h1,h2{font:normal 32px/1 Georgia,serif;margin:0}h1{font-size:clamp(48px,7vw,88px);letter-spacing:-.05em;margin:36px 0 18px}
p{max-width:68ch}small,nav,button,input,.downloads,select{font:14px monospace}small{color:#a1381a}section{border-top:1px solid #9eaca9;padding:24px 0}section h2 a{text-decoration:none}article{white-space:pre;overflow-x:auto;font-size:clamp(26px,3.5vw,45px);padding:15px 0;line-height:1.5;font-feature-settings:"calt" 1}
.s0{font-size:clamp(32px,5vw,63px)}.s3{font-size:clamp(23px,2.65vw,34px)}.s4{font-size:clamp(24px,3vw,38px)}
input,select,button{background:none;color:inherit;border:1px solid #82918d;padding:10px;max-width:100%}input{width:100%;background:white;margin:10px 0}button{cursor:pointer;margin:2px}button:hover,button:focus{background:#173340;color:white}aside{margin:16px 0}label{font-size:14px}nav{justify-content:flex-start;margin:24px 0}footer{padding:24px 0;border-top:1px solid}details{margin:20px 0}summary{cursor:pointer}ol{padding-left:20px}li{margin:6px 0}
"""
for i, stem in enumerate(stems):
    css += (
        "@font-face{font-family:"
        + stem
        + ";src:url("
        + stem
        + ".woff2)}.s"
        + str(i)
        + "{font-family:"
        + stem
        + "}"
    )
head = (
    '<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>'
    + css
    + '</style><title>Small Type / 02</title><header><a href="index.html">SMALL TYPE</a>FIVE OPENTYPE EXPERIMENTS &nbsp; / &nbsp; 02</header>'
)
foot = '<footer>Original text stays on the clipboard. The font draws the changes. &nbsp; <a href="README.md">Build notes and credits</a></footer></html>'
cards = ""
for i, (n, s, ex) in enumerate(zip(names, stems, examples)):
    demo = escape(ex[0])
    card = f'<section><div><h2><a href="{s}.html">{n} →</a></h2><small>0{i+1} / {titles[i]}</small></div><article class="s{i}" id="preview">{demo}</article>'
    cards += card.replace(' id="preview"', "") + f"<small>{demo}</small></section>"
    page = (
        head
        + f'<h1>{n}</h1><p>{details[i]}</p><section><label>Type here<input autocomplete="off" spellcheck="false" id="source" value="{demo}"></label><article id="preview" class="s{i}">{demo}</article>'
    )
    page += (
        "<aside>"
        + "".join("<button>" + escape(v) + "</button>" for v in ex)
        + "</aside>"
    )
    if i in [2, 4]:
        page += (
            "<details><summary>All phrase triggers</summary>"
            + "".join(
                "<button>" + escape(v) + "</button>"
                for v in (burdens if i == 2 else style)
            )
            + "</details>"
        )
    if i == 3:
        page += (
            '<select aria-label="Choose a topic" id="topics">'
            + "".join("<option>" + escape(k) + "</option>" for k in history)
            + '</select><ol id="links"></ol><script src="history.js"></script>'
        )
        Path("history.js").write_text("const records=" + json.dumps(history) + ";")
    page += f'<nav><a download href="{s}.ttf">Desktop TTF ↓</a><a download href="{s}.woff2">Web WOFF2 ↓</a><a href="{stems[(i+1)%5]}.html">Next font →</a></nav></section>'
    page += """<script>
 const src=document.querySelector('#source'),view=document.querySelector('#preview'),menu=document.querySelector('#topics')
 function render(){
  view.textContent=src.value
  if(!menu)return
  const [title,year]=src.value.split('@'),list=document.querySelector('#links')
  list.replaceChildren()
  if(!Object.hasOwn(records,title))return
  menu.value=title
  const rows=records[title],selected=rows.filter(r=>+r[0].slice(0,4)<=+year).pop()
  for(const row of rows){
   const [date,id,excerpt]=row,li=document.createElement('li'),a=document.createElement('a')
   a.href='https://en.wikipedia.org/w/index.php?oldid='+id
   a.textContent=date+' / '+excerpt+'…'
   if(row===selected)li.style.fontWeight='bold'
   li.append(a);list.append(li)
  }
 }
 if(menu)menu.onchange=()=>{src.value=menu.value+'@2024';render()}
 src.oninput=render
 document.querySelectorAll('button').forEach(b=>b.onclick=()=>{src.value=b.textContent;render()})
 render()</script>"""
    Path(s + ".html").write_text(page + foot)
Path("index.html").write_text(
    head
    + "<h1>Small Type</h1><p>Choose a face to try it. Everything below is live text.</p>"
    + cards
    + foot
)
