#!/usr/bin/env python3
"""Generateur site statique - Affaires et finance."""
import os
import urllib.parse
from pathlib import Path

ROOT = Path(r"F:\Public_Folder\951_Affaires_et_finance")
PER_PAGE = 50

IMG_EXT = {".gif", ".jpg", ".jpeg", ".png", ".webp", ".bmp", ".svg"}
AUDIO_EXT = {".mp3", ".ogg", ".wav", ".m4a", ".flac"}
VIDEO_EXT = {".mp4", ".webm", ".ogv", ".mov", ".mkv"}
CURSOR_EXT = {".cur", ".ani"}

EXTERNAL_HEAD = """<link rel="canonical" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.png" type="image/png">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.ico" type="image/x-icon">
<link rel="stylesheet" type="text/css" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/style.css" onerror="this.remove()">
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/script.js" onerror="this.remove()"></script>
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/menu.js" defer onerror="this.remove()"></script>
<link rel="stylesheet" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/basedusite.css" onerror="this.remove()">"""

SOCIAL_NAV = """<nav class="social-menu" aria-label="Liens sociaux">
  <ul>
    <li><a href="https://fr.pinterest.com/pascal509/mes-tableaux-tous-genre/" target="_blank" rel="noopener">Pinterest</a></li>
    <li><a href="https://www.flickr.com/photos/delfossepascal" target="_blank" rel="noopener">Flickr</a></li>
    <li><a href="https://www.tumblr.com/lestoilesdepascal" target="_blank" rel="noopener">Tumblr</a></li>
    <li><a href="https://x.com/PascalDelfossee" target="_blank" rel="noopener">X</a></li>
    <li><a href="https://www.youtube.com/c/DelfossePascal" target="_blank" rel="noopener">YouTube</a></li>
  </ul>
</nav>"""

# CSS inline pour garantir hors-ligne
INLINE_CSS = """:root{
  --beige:#f0e3c6;--beige2:#e6d3a8;--encre:#1a1410;--brun:#5a3a1e;
  --brun2:#8b5a2b;--accent:#c4a05a;--papier:#f5ead0;
  --ombre:0 4px 14px rgba(26,20,16,.25);
}
[data-theme="dark"]{
  --beige:#1f1a14;--beige2:#2a221a;--encre:#f0e3c6;--brun:#c4a05a;
  --brun2:#d4b070;--accent:#e6d3a8;--papier:#15110c;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:var(--papier);color:var(--encre);font-family:var(--police,"Georgia",serif);min-height:100%;line-height:1.6}
body{
  background-image:
    radial-gradient(circle at 20% 30%,rgba(139,90,43,.08) 0,transparent 40%),
    radial-gradient(circle at 80% 70%,rgba(139,90,43,.06) 0,transparent 40%),
    repeating-linear-gradient(0deg,transparent 0 28px,rgba(90,58,30,.04) 28px 29px);
  padding-bottom:60px;
}
.social-menu{display:flex;justify-content:center;padding:14px 8px 6px;background:var(--beige);border-bottom:2px solid var(--brun)}
.social-menu ul{list-style:none;display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center;margin:0;padding:0}
.social-menu li{margin:0}
.social-menu a{display:inline-block;padding:6px 14px;color:var(--encre);text-decoration:none;border:1px solid var(--brun);border-radius:3px;background:var(--papier);font-weight:600;font-size:.92em;transition:.25s}
.social-menu a:hover{background:var(--brun);color:var(--papier);transform:translateY(-2px)}
header.toolbar{display:flex;justify-content:center;align-items:center;gap:10px;padding:10px;background:var(--beige2);border-bottom:3px double var(--brun);flex-wrap:wrap}
header.toolbar button{
  padding:9px 18px;border:2px solid var(--brun);background:var(--papier);color:var(--encre);
  font-family:inherit;font-weight:700;font-size:.95em;cursor:pointer;border-radius:4px;
  box-shadow:var(--ombre);transition:.25s;
}
header.toolbar button:hover{background:var(--brun);color:var(--papier);transform:translateY(-2px)}
header.toolbar button.music-btn{
  background:linear-gradient(90deg,#c44,#e8a04a,#c4a05a,#5a3a1e,#8b5a2b);
  color:#fff;border-color:#1a1410;text-shadow:1px 1px 2px rgba(0,0,0,.6);
}
h1.page-title{text-align:center;margin:30px 16px 10px;font-size:2.2em;color:var(--brun);text-shadow:2px 2px 0 var(--beige2),3px 3px 0 rgba(0,0,0,.15);letter-spacing:.04em}
.intro{max-width:780px;margin:14px auto 24px;padding:18px 22px;background:var(--beige);border:1px solid var(--brun);border-radius:6px;box-shadow:var(--ombre);position:relative}
.intro::before,.intro::after{content:"";position:absolute;width:48px;height:48px;background:radial-gradient(circle,rgba(196,68,68,.25),transparent 70%);border-radius:50%}
.intro::before{top:-12px;left:-12px}
.intro::after{bottom:-12px;right:-12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px;padding:18px;max-width:1400px;margin:0 auto}
.card{background:var(--beige);border:1px solid var(--brun);border-radius:6px;overflow:hidden;box-shadow:var(--ombre);transition:.3s;display:flex;flex-direction:column;animation:fadein .5s ease-out both}
.card:hover{transform:translateY(-4px) rotate(-.4deg);box-shadow:0 10px 22px rgba(26,20,16,.35)}
.card img,.card video{width:100%;height:auto;display:block;cursor:zoom-in;background:var(--papier)}
.card audio{width:100%;margin-top:8px}
.meta{padding:8px 10px;font-size:.82em;color:var(--brun);border-top:1px dashed var(--brun)}
.meta .name{font-weight:700;color:var(--encre);word-break:break-word;display:block;margin-bottom:3px}
@keyframes fadein{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.pager{display:flex;justify-content:center;gap:8px;flex-wrap:wrap;padding:24px;margin-top:14px}
.pager a,.pager span{padding:8px 14px;border:1px solid var(--brun);background:var(--beige);color:var(--encre);text-decoration:none;border-radius:3px;font-weight:600}
.pager a:hover{background:var(--brun);color:var(--papier)}
.pager .cur{background:var(--brun);color:var(--papier)}
.lightbox{position:fixed;inset:0;background:rgba(0,0,0,.92);display:none;align-items:center;justify-content:center;z-index:9999;padding:20px;flex-direction:column}
.lightbox.show{display:flex;animation:fadein .25s ease-out both}
.lightbox img,.lightbox video{max-width:96vw;max-height:88vh;border:4px solid var(--accent);box-shadow:0 0 40px rgba(0,0,0,.7);background:#000}
.lightbox .lb-caption{color:#f0e3c6;margin-top:10px;font-size:.95em;text-align:center}
.lightbox .lb-close{position:absolute;top:14px;right:18px;background:var(--brun);color:#fff;border:none;font-size:1.8em;width:46px;height:46px;border-radius:50%;cursor:pointer}
.lightbox .lb-nav{position:absolute;top:50%;transform:translateY(-50%);background:var(--brun);color:#fff;border:none;font-size:2em;width:54px;height:54px;border-radius:50%;cursor:pointer;opacity:.85}
.lightbox .lb-prev{left:18px}.lightbox .lb-next{right:18px}
footer.foot{text-align:center;padding:20px;font-size:.85em;color:var(--brun);border-top:1px dashed var(--brun);margin-top:40px;background:var(--beige)}
.tile-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:20px;padding:24px;max-width:1300px;margin:0 auto}
.tile{position:relative;padding:24px 14px;text-align:center;background:var(--beige);border:2px solid var(--brun);text-decoration:none;color:var(--encre);font-weight:700;box-shadow:var(--ombre);transition:.3s;min-height:170px;display:flex;flex-direction:column;justify-content:center;align-items:center;overflow:hidden}
.tile:hover{transform:scale(1.05) rotate(-1deg);box-shadow:0 12px 28px rgba(26,20,16,.4)}
.tile .thumb{width:96px;height:96px;object-fit:cover;margin-bottom:10px;background:var(--papier);border:1px solid var(--brun)}
.tile.round .thumb{border-radius:50%}
.tile.square .thumb{border-radius:0}
.tile.rect .thumb{width:140px;height:84px}
.tile.diamond .thumb{clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%)}
.tile.trapeze .thumb{clip-path:polygon(15% 0,85% 0,100% 100%,0 100%)}
.tile small{display:block;margin-top:6px;color:var(--brun);font-weight:400;font-size:.78em}
.stamp{position:absolute;top:8px;right:8px;color:rgba(196,68,68,.7);border:2px solid rgba(196,68,68,.7);padding:2px 6px;font-size:.7em;font-weight:900;transform:rotate(-12deg);text-transform:uppercase;border-radius:3px}
.crumpled{background-image:
  radial-gradient(ellipse at 25% 15%,rgba(0,0,0,.04),transparent 50%),
  radial-gradient(ellipse at 75% 85%,rgba(0,0,0,.05),transparent 50%);
}
.cols{column-count:1;column-gap:24px;padding:16px 24px;max-width:1100px;margin:0 auto;text-align:justify}
@media(min-width:680px){.cols{column-count:2}}
.cols p{margin:0 0 14px;break-inside:avoid}
"""

# JS inline pour hors-ligne
INLINE_JS = r"""
(function(){
  // Theme
  var saved=localStorage.getItem('theme')||'light';
  document.documentElement.setAttribute('data-theme',saved);
  // Font
  var fonts=['"Brush Script MT","Lucida Handwriting",cursive','"Georgia",serif','"Courier New",monospace','"Trebuchet MS",sans-serif','"Palatino Linotype","Book Antiqua",serif'];
  var fontIdx=parseInt(localStorage.getItem('fontIdx')||'0',10);
  function applyFont(){document.documentElement.style.setProperty('--police',fonts[fontIdx])}
  applyFont();

  window.addEventListener('DOMContentLoaded',function(){
    var tt=document.querySelector('header.toolbar');
    if(!tt) return;
    var bMus=tt.querySelector('[data-act="music"]');
    var bFont=tt.querySelector('[data-act="font"]');
    var bHome=tt.querySelector('[data-act="home"]');
    var bMode=tt.querySelector('[data-act="theme"]');

    if(bMus) bMus.addEventListener('click',function(){
      var p=tt.getAttribute('data-player')||'player.html';
      try{
        var w=window.open(p,'pdmusique','width=480,height=320,resizable=yes,scrollbars=no,status=no,location=no,toolbar=no,menubar=no');
        if(!w) alert('Veuillez autoriser les fenetres pop-up pour le lecteur.');
      }catch(e){alert('Lecteur indisponible : '+e.message)}
    });
    if(bFont) bFont.addEventListener('click',function(){
      fontIdx=(fontIdx+1)%fonts.length;localStorage.setItem('fontIdx',fontIdx);applyFont();
    });
    if(bHome) bHome.addEventListener('click',function(){
      var h=tt.getAttribute('data-home')||'index.html';
      window.location.href=h;
    });
    if(bMode) bMode.addEventListener('click',function(){
      var cur=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';
      document.documentElement.setAttribute('data-theme',cur);
      localStorage.setItem('theme',cur);
    });

    // Lightbox
    var imgs=[].slice.call(document.querySelectorAll('.card img, .card video'));
    if(imgs.length===0) return;
    var lb=document.createElement('div');
    lb.className='lightbox';
    lb.innerHTML='<button class="lb-close" aria-label="Fermer">&times;</button><button class="lb-nav lb-prev" aria-label="Precedent">&#10094;</button><div class="lb-content"></div><div class="lb-caption"></div><button class="lb-nav lb-next" aria-label="Suivant">&#10095;</button>';
    document.body.appendChild(lb);
    var curIdx=0;
    function show(i){
      curIdx=(i+imgs.length)%imgs.length;
      var src=imgs[curIdx];
      var c=lb.querySelector('.lb-content');
      c.innerHTML='';
      var el;
      if(src.tagName==='VIDEO'){
        el=document.createElement('video');el.src=src.currentSrc||src.src;el.controls=true;el.autoplay=true;
      }else{
        el=document.createElement('img');el.src=src.src;el.alt=src.alt||'';
      }
      c.appendChild(el);
      lb.querySelector('.lb-caption').textContent=src.alt||src.getAttribute('data-name')||'';
      lb.classList.add('show');
    }
    imgs.forEach(function(im,i){im.addEventListener('click',function(){show(i)})});
    lb.querySelector('.lb-close').addEventListener('click',function(){lb.classList.remove('show')});
    lb.querySelector('.lb-prev').addEventListener('click',function(){show(curIdx-1)});
    lb.querySelector('.lb-next').addEventListener('click',function(){show(curIdx+1)});
    lb.addEventListener('click',function(e){if(e.target===lb) lb.classList.remove('show')});
    document.addEventListener('keydown',function(e){
      if(!lb.classList.contains('show')) return;
      if(e.key==='Escape') lb.classList.remove('show');
      else if(e.key==='ArrowLeft') show(curIdx-1);
      else if(e.key==='ArrowRight') show(curIdx+1);
    });
  });
})();
"""


def rel_path(from_file: Path, to_file: Path) -> str:
    rel = os.path.relpath(to_file, start=from_file.parent)
    return urllib.parse.quote(rel.replace("\\", "/"), safe="/")


def fmt_size(b: int) -> str:
    if b < 1024:
        return f"{b} o"
    if b < 1024 * 1024:
        return f"{b/1024:.1f} Ko"
    return f"{b/(1024*1024):.2f} Mo"


def html_head(title: str, depth: int) -> str:
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
{EXTERNAL_HEAD}
<style>{INLINE_CSS}</style>
</head>"""


def toolbar(home_rel: str, player_rel: str) -> str:
    return f"""<header class="toolbar" data-home="{home_rel}" data-player="{player_rel}">
  <button type="button" class="music-btn" data-act="music" title="Ouvrir le lecteur musique">&#9835; Musique</button>
  <button type="button" data-act="font" title="Changer la police">A Police</button>
  <button type="button" data-act="home" title="Retour accueil">&#8962; Accueil</button>
  <button type="button" data-act="theme" title="Basculer clair / sombre">&#9788;/&#9789; Mode</button>
</header>"""


def page_wrapper(title: str, depth: int, body: str, layout_class: str = "") -> str:
    home_rel = "../" * depth + "index.html"
    player_rel = "../" * depth + "player.html"
    return f"""{html_head(title, depth)}
<body class="{layout_class}">
{SOCIAL_NAV}
{toolbar(home_rel, player_rel)}
{body}
<footer class="foot">Affaires &amp; finance &mdash; Galerie statique hors-ligne &mdash; {len(IMG_EXT)+len(AUDIO_EXT)+len(VIDEO_EXT)} formats supportes</footer>
<script>{INLINE_JS}</script>
</body>
</html>
"""


def collect_media(folder: Path):
    files = []
    for f in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
        if f.is_file():
            ext = f.suffix.lower()
            kind = None
            if ext in IMG_EXT:
                kind = "image"
            elif ext in AUDIO_EXT:
                kind = "audio"
            elif ext in VIDEO_EXT:
                kind = "video"
            elif ext in CURSOR_EXT:
                kind = "cursor"
            if kind:
                files.append((f, kind))
    return files


def render_card(f: Path, kind: str) -> str:
    name = f.name
    size = fmt_size(f.stat().st_size)
    src = urllib.parse.quote(name)
    if kind == "image":
        body = f'<img loading="lazy" src="{src}" alt="{name}" data-name="{name}">'
    elif kind == "audio":
        body = f'<audio controls preload="none" src="{src}"></audio>'
    elif kind == "video":
        body = f'<video controls preload="metadata" src="{src}" data-name="{name}"></video>'
    else:
        body = f'<a href="{src}" download>Telecharger</a>'
    return f"""<div class="card">
  {body}
  <div class="meta"><span class="name">{name}</span>{size}</div>
</div>"""


LAYOUTS = ["", "crumpled", "", "crumpled", ""]
INTROS = {
    "image": [
        "Collection vintage : illustrations et animations dediees aux affaires, finances et productivite. Cliquez sur une miniature pour la voir agrandie.",
        "Galerie de pictogrammes anciens, traites a l'encre brune sur papier beige. Naviguez entre les vignettes a votre rythme.",
        "Planche d'archives animees. Chaque case raconte un fragment du monde du commerce et de la gestion.",
        "Repertoire visuel : reunions, calculs, signatures, poignees de mains. Cliquez pour zoomer.",
        "Cabinet de curiosites animees. Selection libre, telechargement par clic droit.",
    ],
    "audio": [
        "Ambiance sonore d'epoque : selection de morceaux pour accompagner la consultation des archives.",
    ],
}


def make_media_page(folder: Path, page_num: int, total_pages: int, page_items, folder_rel_to_root: str, depth: int):
    title = f"{folder.name} - page {page_num}/{total_pages}" if total_pages > 1 else folder.name
    layout = LAYOUTS[(page_num - 1) % len(LAYOUTS)]
    intros = INTROS.get(page_items[0][1] if page_items else "image", INTROS["image"])
    intro = intros[(page_num - 1) % len(intros)]
    cards = "\n".join(render_card(f, k) for f, k in page_items)
    pager = ""
    if total_pages > 1:
        parts = []
        if page_num > 1:
            prev = "index.html" if page_num == 2 else f"page-{page_num-1}.html"
            parts.append(f'<a href="{prev}">&laquo; Precedent</a>')
        for p in range(1, total_pages + 1):
            href = "index.html" if p == 1 else f"page-{p}.html"
            cls = "cur" if p == page_num else ""
            parts.append(f'<a class="{cls}" href="{href}">{p}</a>')
        if page_num < total_pages:
            nxt = f"page-{page_num+1}.html"
            parts.append(f'<a href="{nxt}">Suivant &raquo;</a>')
        pager = '<nav class="pager">' + "".join(parts) + "</nav>"
    body = f"""<h1 class="page-title">{folder.name.replace('_',' ')}</h1>
<section class="intro"><p>{intro}</p><p><strong>Page {page_num}/{total_pages}</strong> &mdash; {len(page_items)} elements sur cette page.</p></section>
<section class="grid">
{cards}
</section>
{pager}"""
    return page_wrapper(title, depth, body, layout)


def make_music_page(folder: Path, files, depth: int):
    cards = "\n".join(render_card(f, k) for f, k in files)
    body = f"""<h1 class="page-title">Musiques</h1>
<section class="intro"><p>Selection sonore d'ambiance. Pour conserver la lecture entre les pages, utilisez le bouton <strong>Musique</strong> en haut afin d'ouvrir le lecteur dans une fenetre dediee.</p></section>
<section class="grid">
{cards}
</section>"""
    return page_wrapper("Musiques", depth, body, "crumpled")


def make_player_page(music_files):
    """Player popup window standalone."""
    items = [urllib.parse.quote(f"musique/{f.name}") for f in music_files]
    items_js = "[" + ",".join('"' + s + '"' for s in items) + "]"
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Lecteur Musique</title>
<style>
body{{margin:0;font-family:Georgia,serif;background:#f0e3c6;color:#1a1410;padding:14px;text-align:center}}
h1{{margin:6px 0 12px;font-size:1.3em;color:#5a3a1e}}
audio{{width:100%;margin:8px 0}}
.list{{display:flex;flex-direction:column;gap:6px;text-align:left;margin-top:10px}}
.list button{{padding:7px 10px;border:1px solid #5a3a1e;background:#f5ead0;color:#1a1410;font-family:inherit;cursor:pointer;text-align:left;border-radius:3px}}
.list button:hover{{background:#5a3a1e;color:#f0e3c6}}
.list button.cur{{background:#8b5a2b;color:#fff;font-weight:700}}
.ctrls{{display:flex;justify-content:center;gap:6px;margin-top:6px}}
.ctrls button{{padding:5px 12px;border:1px solid #5a3a1e;background:#f5ead0;cursor:pointer;border-radius:3px;font-family:inherit}}
</style>
</head>
<body>
<h1>Lecteur Musique</h1>
<audio id="ap" controls></audio>
<div class="ctrls">
  <button id="prev">&laquo; Precedent</button>
  <button id="next">Suivant &raquo;</button>
  <label><input type="checkbox" id="loop"> boucle</label>
</div>
<div class="list" id="list"></div>
<script>
var tracks={items_js};
var idx=parseInt(localStorage.getItem('musIdx')||'0',10);
if(idx>=tracks.length) idx=0;
var ap=document.getElementById('ap'),listEl=document.getElementById('list');
function renderList(){{
  listEl.innerHTML='';
  tracks.forEach(function(t,i){{
    var b=document.createElement('button');
    b.textContent=(i+1)+'. '+decodeURIComponent(t.split('/').pop());
    if(i===idx) b.className='cur';
    b.addEventListener('click',function(){{idx=i;load(true)}});
    listEl.appendChild(b);
  }});
}}
function load(play){{
  ap.src=tracks[idx];
  localStorage.setItem('musIdx',idx);
  renderList();
  if(play) ap.play().catch(function(){{}});
}}
document.getElementById('prev').addEventListener('click',function(){{idx=(idx-1+tracks.length)%tracks.length;load(true)}});
document.getElementById('next').addEventListener('click',function(){{idx=(idx+1)%tracks.length;load(true)}});
document.getElementById('loop').addEventListener('change',function(e){{ap.loop=e.target.checked}});
ap.addEventListener('ended',function(){{idx=(idx+1)%tracks.length;load(true)}});
load(false);
</script>
</body>
</html>
"""


def make_root_index(image_dirs, music_dir):
    tiles = []
    shapes = ["round", "square", "rect", "diamond", "trapeze"]
    # tile per image dir
    for i, (d, count) in enumerate(image_dirs):
        # first file as thumb
        first = next((f for f in sorted(d.iterdir(), key=lambda p: p.name.lower()) if f.is_file() and f.suffix.lower() in IMG_EXT), None)
        thumb = ""
        if first:
            thumb = f'<img class="thumb" loading="lazy" src="image/{urllib.parse.quote(d.name)}/{urllib.parse.quote(first.name)}" alt="">'
        shape = shapes[i % len(shapes)]
        tiles.append(f"""<a class="tile {shape}" href="image/{urllib.parse.quote(d.name)}/index.html">
  <span class="stamp">N&deg; {i+1:02d}</span>
  {thumb}
  <span>{d.name.replace('_',' ')}</span>
  <small>{count} elements</small>
</a>""")
    # music tile
    music_count = sum(1 for f in music_dir.iterdir() if f.is_file() and f.suffix.lower() in AUDIO_EXT)
    tiles.append(f"""<a class="tile round" href="musique/index.html">
  <span class="stamp">Audio</span>
  <span style="font-size:3em;line-height:1">&#9835;</span>
  <span>Musiques</span>
  <small>{music_count} pistes</small>
</a>""")
    grid = "\n".join(tiles)
    body = f"""<h1 class="page-title">Affaires &amp; Finance</h1>
<section class="intro">
  <p><strong>Bienvenue</strong> dans une galerie statique hors-ligne consacree au monde des affaires, du commerce et de la finance, illustree par des animations vintage a l'encre brune.</p>
  <p>Explorez les dix planches d'archives ci-dessous ainsi que la selection musicale. Tous les contenus sont consultables sans connexion Internet. Le bouton <em>Musique</em> ouvre un lecteur independant qui survit aux changements de page.</p>
</section>
<section class="cols crumpled">
  <p>Le site se decoupe en planches numerotees regroupant chacune une centaine d'illustrations animees. Vous y trouverez des representations de la productivite quotidienne, des reunions, des calculs, des transactions et bien d'autres scenes de la vie economique.</p>
  <p>La barre superieure permet a tout moment de revenir a cette page d'accueil, de basculer entre theme clair et sombre, de changer la police d'affichage parmi cinq variantes, et d'ouvrir le lecteur musical. Vos preferences sont memorisees localement.</p>
  <p>Pour zoomer une illustration, cliquez simplement sur sa vignette : un mode plein ecran s'ouvre. La touche <kbd>Echap</kbd> referme la vue, les fleches du clavier permettent de naviguer entre les images.</p>
</section>
<section class="tile-grid">
{grid}
</section>"""
    return page_wrapper("Affaires & Finance - Accueil", 0, body, "crumpled")


def main():
    image_root = ROOT / "image"
    music_dir = ROOT / "musique"
    image_dirs = sorted(d for d in image_root.iterdir() if d.is_dir())
    image_dirs_with_count = []

    for d in image_dirs:
        files = collect_media(d)
        if not files:
            continue
        image_dirs_with_count.append((d, len(files)))
        total = (len(files) + PER_PAGE - 1) // PER_PAGE
        for p in range(1, total + 1):
            chunk = files[(p - 1) * PER_PAGE : p * PER_PAGE]
            html = make_media_page(d, p, total, chunk, d.name, 2)
            out = d / ("index.html" if p == 1 else f"page-{p}.html")
            out.write_text(html, encoding="utf-8")
            print(f"  wrote {out.relative_to(ROOT)}")

    # Music page
    music_files = collect_media(music_dir)
    music_html = make_music_page(music_dir, music_files, 1)
    (music_dir / "index.html").write_text(music_html, encoding="utf-8")
    print(f"  wrote musique/index.html ({len(music_files)} files)")

    # Player popup
    music_only = [f for f, k in music_files]
    player_html = make_player_page(music_only)
    (ROOT / "player.html").write_text(player_html, encoding="utf-8")
    print("  wrote player.html")

    # Root index
    root_html = make_root_index(image_dirs_with_count, music_dir)
    (ROOT / "index.html").write_text(root_html, encoding="utf-8")
    print("  wrote index.html")


if __name__ == "__main__":
    main()
    print("== done ==")
