# Builds the three "Read more" pages (holiday-projects.html, kids-birthday-party.html, craft-together.html)
# from index.html's shared head/styles/header/footer, using one compact product-page layout.
# Run from inside pws.site:  python3 "../Website Mockups/_gen_workshop_pages.py"
# Edit page content in PAGES below, then re-run. Re-run too after changing index.html's header/footer/styles.
import json, re, sys
ONLY = sys.argv[1:]  # optional: only (re)build these page files, e.g. python3 _gen_workshop_pages.py first-cut.html
s = open('index.html').read()
top = s[:s.index('<title>')]
headbits = s[s.index('<title>'):s.index('<style>')]
style = s[s.index('<style>'):s.index('</style>') + 8]
header = s[s.index('<header class="nav"'):s.index('<section class="hero"')]
footer = s[s.index('<footer>'):s.index('</footer>') + 9]
for a in ['#experiences', '#calendar', '#studio', '#visit', '#faq', '#contact', '#top', '#projects']:
    header = header.replace(f'href="{a}"', f'href="index.html{a}"')
    footer = footer.replace(f'href="{a}"', f'href="index.html{a}"')
# pull the booking email templates from index.html so there is one source of truth
WA = {k: re.search(r'const %s = `(.*?)`;' % k, s, re.S).group(1) for k in ['WA_PARTY', 'WA_CRAFT']}

CSS = '''<style>
  /* COMPACT WORKSHOP PAGE (product-page layout) */
  .pd{padding:96px 0 40px;}
  .crumb{display:flex;flex-wrap:wrap;gap:8px;font-size:13px;font-weight:600;color:var(--charcoal-soft);margin-bottom:14px;}
  .crumb a{color:var(--red);} .crumb a:hover{text-decoration:underline;}
  .picker{display:flex;gap:10px;overflow-x:auto;padding:2px 2px 12px;margin-bottom:8px;scrollbar-width:thin;}
  .pick{flex:0 0 auto;display:flex;align-items:center;gap:10px;background:var(--white);border:2px solid var(--cream-dark);border-radius:14px;padding:6px 14px 6px 6px;cursor:pointer;font-family:var(--display);font-weight:600;font-size:14.5px;color:var(--charcoal);transition:border-color .2s,transform .2s;}
  .pick img{width:42px;height:42px;border-radius:9px;object-fit:cover;}
  .pick:hover{transform:translateY(-2px);}
  .pick.on{border-color:var(--red);box-shadow:0 8px 18px -10px rgba(191,38,38,.6);}
  .pd-grid{display:grid;grid-template-columns:1.08fr .92fr;gap:34px;align-items:start;}
  /* media viewer */
  .media{min-width:0;position:sticky;top:84px;}
  .stage{position:relative;border-radius:22px;overflow:hidden;box-shadow:var(--shadow);background:var(--charcoal);}
  .track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none;}
  .track::-webkit-scrollbar{display:none;}
  .slide{flex:0 0 100%;aspect-ratio:4/3;max-width:100%;scroll-snap-align:start;position:relative;}
  .slide img{width:100%;height:100%;object-fit:cover;}
  .slide iframe{position:absolute;inset:0;width:100%;height:100%;border:0;}
  .vposter{position:absolute;inset:0;border:none;padding:0;cursor:pointer;background:var(--charcoal);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;width:100%;}
  .vposter img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.5;}
  .vposter .play{position:relative;z-index:1;width:76px;height:76px;border-radius:50%;background:var(--gold);color:var(--charcoal);display:flex;align-items:center;justify-content:center;font-size:28px;padding-left:5px;transition:transform .3s var(--ease);}
  .vposter:hover .play{transform:scale(1.08);}
  .vposter .vl{position:relative;z-index:1;font-family:var(--display);font-weight:600;color:var(--white);font-size:16px;text-shadow:0 2px 10px rgba(0,0,0,.5);}
  .vposter .soon{position:relative;z-index:1;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;background:rgba(36,28,24,.6);color:var(--gold-light);padding:4px 11px;border-radius:100px;}
  .nav-btn{position:absolute;top:50%;transform:translateY(-50%);width:42px;height:42px;border-radius:50%;border:none;background:rgba(251,243,236,.92);color:var(--charcoal);font-size:22px;cursor:pointer;box-shadow:var(--shadow-sm);display:flex;align-items:center;justify-content:center;z-index:2;}
  .nav-btn:hover{background:var(--gold);} .nav-btn:disabled{opacity:.3;cursor:default;}
  .nb-prev{left:12px;} .nb-next{right:12px;}
  .count{position:absolute;right:12px;bottom:12px;z-index:2;background:rgba(36,28,24,.65);color:var(--white);font-size:12px;font-weight:700;padding:4px 10px;border-radius:100px;font-variant-numeric:tabular-nums;}
  .thumbs{display:flex;gap:8px;overflow-x:auto;margin-top:10px;padding-bottom:4px;scrollbar-width:thin;}
  .thumbs button{flex:0 0 auto;width:78px;height:58px;border-radius:10px;overflow:hidden;border:3px solid transparent;padding:0;cursor:pointer;opacity:.6;background:var(--charcoal);position:relative;transition:opacity .2s,border-color .2s;}
  .thumbs button img{width:100%;height:100%;object-fit:cover;}
  .thumbs button.on{border-color:var(--red);opacity:1;}
  .thumbs .vt::after{content:'\\25B6';position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:var(--white);font-size:16px;background:rgba(36,28,24,.35);}
  /* info column */
  .info{min-width:0;}
  .tag{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--red);background:rgba(191,38,38,.08);padding:4px 10px;border-radius:100px;margin-bottom:8px;}
  .info h1{font-family:var(--logo);font-weight:800;font-size:clamp(30px,3.6vw,42px);line-height:1.05;margin-bottom:6px;}
  .info h1 em{font-style:normal;color:var(--red);}
  .sub{font-family:var(--display);font-weight:600;font-size:17px;color:var(--charcoal-soft);margin-bottom:8px;}
  .lede{color:var(--charcoal-soft);font-size:15px;margin-bottom:14px;}
  .facts{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:14px;}
  .facts div{background:var(--white);border-radius:12px;padding:8px 10px;min-width:0;}
  .facts dt{font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--charcoal-soft);}
  .facts dd{font-family:var(--display);font-weight:600;font-size:14px;line-height:1.25;}
  .buy{display:flex;align-items:center;gap:16px;flex-wrap:wrap;background:var(--white);border-radius:18px;padding:14px 16px;box-shadow:var(--shadow-sm);margin-bottom:14px;}
  .buy .p{display:flex;flex-direction:column;line-height:1.1;margin-right:auto;}
  .buy .p strong{font-family:var(--display);font-size:30px;font-weight:600;color:var(--red);font-variant-numeric:tabular-nums;}
  .buy .p span{font-size:12px;color:var(--charcoal-soft);margin-top:3px;max-width:230px;}
  .buy .btn{padding:14px 24px;}
  .buy .alt{flex-basis:100%;font-size:12.5px;color:var(--charcoal-soft);}
  .buy .alt a{color:var(--red);font-weight:700;}
  .lists{display:grid;grid-template-columns:1fr 1fr;gap:16px;}
  .lists h3{font-size:15px;margin-bottom:6px;}
  .lists ul{display:flex;flex-direction:column;gap:5px;}
  .lists li{display:flex;gap:8px;font-size:13.5px;line-height:1.4;}
  .lists li .check{width:16px;height:16px;font-size:9px;margin-top:2px;}
  /* strip below */
  .strip{display:grid;grid-template-columns:1.5fr 1fr;gap:20px;margin-top:30px;align-items:start;}
  .card{background:var(--white);border-radius:18px;padding:18px 20px;box-shadow:var(--shadow-sm);min-width:0;}
  .card h2{font-size:18px;margin-bottom:12px;}
  .steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;}
  .steps div{display:flex;flex-direction:column;gap:4px;}
  .steps b{display:flex;align-items:center;gap:8px;font-family:var(--display);font-weight:600;font-size:14.5px;}
  .steps b i{flex:0 0 26px;height:26px;border-radius:50%;background:var(--red);color:var(--white);font-style:normal;font-size:13px;display:flex;align-items:center;justify-content:center;}
  .steps span{font-size:13px;color:var(--charcoal-soft);line-height:1.45;}
  .chips2{display:flex;flex-wrap:wrap;gap:7px;}
  .chips2 span{background:var(--cream);border-radius:100px;padding:6px 12px;font-size:13px;font-weight:600;}
  .learn{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;}
  .learn li{display:flex;gap:8px;font-size:13.5px;}
  .learn li .check{width:16px;height:16px;font-size:9px;margin-top:2px;}
  .contact-mini{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px;font-size:13px;color:var(--charcoal-soft);}
  .contact-mini b{color:var(--charcoal);user-select:all;}
  /* holiday projects showcase */
  .showcase{margin-top:24px;padding:0;}
  .sc-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-bottom:12px;}
  .sc-head h2{font-size:18px;}
  .sc-head p{font-size:13px;color:var(--charcoal-soft);max-width:560px;}
  .sc-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;}
  .sc-card{margin:0;background:var(--white);border-radius:14px;overflow:hidden;box-shadow:var(--shadow-sm);border:2px solid transparent;min-width:0;scroll-margin-top:90px;}
  .sc-card.on{border-color:var(--red);}
  .sc-card img{width:100%;aspect-ratio:4/3;max-width:100%;object-fit:cover;}
  .sc-card figcaption{padding:7px 10px 9px;font-family:var(--display);font-weight:600;font-size:14px;}
  .sc-card,.slide img.zoom{cursor:zoom-in;}
  .sc-card{transition:transform .2s;} .sc-card:hover{transform:translateY(-3px);}
  /* lightbox: tap a photo to see it large */
  .lb{position:fixed;inset:0;z-index:200;background:rgba(20,15,12,.92);display:flex;align-items:center;justify-content:center;padding:56px 64px;}
  .lb[hidden]{display:none;}
  .lb figure{margin:0;max-width:min(1100px,100%);max-height:100%;display:flex;flex-direction:column;align-items:center;gap:12px;}
  .lb img{max-width:100%;max-height:calc(100vh - 190px);border-radius:14px;object-fit:contain;box-shadow:0 20px 60px rgba(0,0,0,.5);}
  .lb figcaption{color:#fff;text-align:center;font-size:14.5px;line-height:1.45;max-width:640px;}
  .lb figcaption b{display:block;font-family:var(--display);font-size:19px;margin-bottom:2px;}
  .lb figcaption small{display:block;color:var(--gold);font-weight:600;margin-bottom:4px;}
  .lb button{position:absolute;border:none;cursor:pointer;background:rgba(255,255,255,.14);color:#fff;width:46px;height:46px;border-radius:50%;font-size:22px;line-height:1;display:flex;align-items:center;justify-content:center;}
  .lb button:hover{background:rgba(255,255,255,.28);}
  .lb .lb-x{top:14px;right:14px;} .lb .lb-p{left:12px;top:50%;transform:translateY(-50%);} .lb .lb-n{right:12px;top:50%;transform:translateY(-50%);}
  .lb .lb-c{position:absolute;top:24px;left:22px;color:rgba(255,255,255,.7);font-size:13px;font-weight:600;}
  @media(max-width:640px){.lb{padding:60px 10px 20px;}.lb img{max-height:calc(100vh - 230px);}.lb .lb-p,.lb .lb-n{top:auto;bottom:14px;transform:none;}.lb .lb-p{left:calc(50% - 56px);}.lb .lb-n{right:calc(50% - 56px);}}
  body.lb-open{overflow:hidden;}
  @media(max-width:860px){.sc-row{display:flex;overflow-x:auto;margin:0 -18px;padding:4px 18px 10px;scrollbar-width:none;}.sc-row::-webkit-scrollbar{display:none;}.sc-card{flex:0 0 36%;}}
  /* project options / how projects work */
  .pblock{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:28px;align-items:start;}
  .pblock.single{grid-template-columns:1fr;}
  .pblock .card{display:flex;flex-direction:column;gap:12px;}
  .pblock .card > p{font-size:13.5px;color:var(--charcoal-soft);}
  .how4{display:grid;grid-template-columns:1fr 1fr;gap:12px;}
  .how4 div{background:var(--cream);border-radius:14px;padding:12px 14px;}
  .how4 b{display:flex;align-items:center;gap:8px;font-family:var(--display);font-weight:600;font-size:15px;margin-bottom:3px;}
  .how4 b i{flex:0 0 26px;height:26px;border-radius:50%;background:var(--red);color:var(--white);font-style:normal;font-size:13px;display:flex;align-items:center;justify-content:center;}
  .how4 span{font-size:13px;color:var(--charcoal-soft);line-height:1.45;}
  .how4 strong{color:var(--charcoal);}
  .ideas{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;}
  .idea{background:var(--cream);border-radius:12px;padding:10px 12px;border-left:4px solid var(--gold);}
  .idea b{display:block;font-family:var(--display);font-weight:600;font-size:14.5px;}
  .idea span{font-size:12px;color:var(--charcoal-soft);line-height:1.35;display:block;margin-top:2px;}
  .pnote{display:flex;gap:10px;align-items:flex-start;background:rgba(224,168,62,.16);border-radius:12px;padding:10px 12px;font-size:13px;color:var(--charcoal);}
  .pnote::before{content:'!';flex:0 0 20px;height:20px;border-radius:50%;background:var(--gold);color:var(--charcoal);font-weight:800;font-size:12px;display:flex;align-items:center;justify-content:center;}
  .sizebadge{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;background:var(--charcoal);color:var(--white);border-radius:12px;padding:8px 14px;font-family:var(--display);font-weight:600;font-size:15px;}
  .sizebadge small{font-family:var(--body);font-size:11.5px;font-weight:600;color:var(--gold-light);}
  .pblock .btn{align-self:flex-start;padding:12px 20px;font-size:14.5px;}
  @media(max-width:860px){.pblock{grid-template-columns:1fr;}}
  /* idea collage (Craft Together): a light mosaic of options, not individual product pages */
  .pblock.stack{grid-template-columns:1fr;}
  .pblock.stack .how4{grid-template-columns:repeat(4,1fr);}
  .collage-wrap{position:relative;max-height:430px;overflow:hidden;transition:max-height .5s var(--ease);}
  .collage-wrap.open{max-height:none;}
  .collage-wrap:not(.open)::after{content:'';position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(rgba(255,255,255,0),var(--white));pointer-events:none;}
  .collage{columns:6 140px;column-gap:10px;}
  .collage img{display:block;width:100%;height:auto;margin:0 0 10px;break-inside:avoid;-webkit-column-break-inside:avoid;border-radius:12px;border:1px solid var(--cream-dark);background:#fff;padding:6px;color:transparent;font-size:0;}
  /* no loading="lazy" here: Safari skips lazy images inside CSS columns, which showed the alt text instead of the photo */
  .collage-more{align-self:center!important;background:none;border:2px solid var(--cream-dark);border-radius:100px;padding:9px 18px;font-weight:700;font-size:14px;color:var(--charcoal);cursor:pointer;}
  .collage-more:hover{border-color:var(--red);color:var(--red);}
  @media(max-width:860px){.pblock.stack .how4{grid-template-columns:1fr 1fr;}.collage{columns:3 100px;}.collage-wrap{max-height:520px;}}
  @media(max-width:640px){.how4{grid-template-columns:1fr;}.ideas{grid-template-columns:1fr 1fr;}.pblock .btn{width:100%;}}
  header.nav{background:rgba(251,243,236,.94);backdrop-filter:blur(10px);box-shadow:0 6px 24px -14px rgba(36,28,24,.25);}
  @media(max-width:980px){.facts{grid-template-columns:repeat(2,1fr);}}
  @media(max-width:860px){.pd-grid,.strip{grid-template-columns:1fr;gap:22px;}.media{position:static;}}
  @media(max-width:640px){
    .pd{padding:84px 0 30px;}
    .lists,.learn{grid-template-columns:1fr;}
    .buy .btn{width:100%;}
    .thumbs button{width:62px;height:46px;}
    .pick{padding:5px 12px 5px 5px;font-size:13.5px;} .pick img{width:34px;height:34px;}
  }
</style>'''

BODY = '''
<main class="pd" id="top">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="index.html#experiences">Experiences</a><span>/</span><span id="crumbName"></span></nav>
    <div class="picker" id="picker" hidden></div>
    <div class="pd-grid">
      <div class="media">
        <div class="stage">
          <div class="track" id="track"></div>
          <button class="nav-btn nb-prev" type="button" aria-label="Previous">&lsaquo;</button>
          <button class="nav-btn nb-next" type="button" aria-label="Next">&rsaquo;</button>
          <span class="count" id="count"></span>
        </div>
        <div class="thumbs" id="thumbs"></div>
      </div>
      <div class="info">
        <span class="tag" id="tag"></span>
        <h1 id="title"></h1>
        <p class="sub" id="sub" hidden></p>
        <p class="lede" id="lede"></p>
        <dl class="facts" id="facts"></dl>
        <div class="buy">
          <div class="p"><strong id="price"></strong><span id="priceNote"></span></div>
          <a class="btn btn-primary" id="book" href="#"></a>
          <p class="alt" id="alt"></p>
        </div>
        <div class="lists">
          <div><h3>What's included</h3><ul id="inc"></ul></div>
          <div><h3>What to bring</h3><ul id="bring"></ul></div>
        </div>
      </div>
    </div>
    <div class="pblock" id="pblock" hidden></div>
    <div class="strip">
      <div class="card"><h2 id="stripTitle"></h2><div id="stripBody"></div></div>
      <div class="card"><h2 id="sideTitle"></h2><div id="sideBody"></div></div>
    </div>
      <section class="showcase" id="showcase" hidden></section>
  </div>
</main>
'''

SCRIPT = r'''<script>
/* ================= PAGE CONTENT — edit in Website Mockups/_gen_workshop_pages.py, then re-run ================= */
const PAGE = __PAGE__;
const BOOK_EMAIL="henkvds17@gmail.com";
const mail=(sub,body)=>`mailto:${BOOK_EMAIL}?subject=${encodeURIComponent(sub)}&body=${encodeURIComponent(body)}`;
/* Wix gallery photos load from your Wix media library; if one can't load, a local studio photo shows instead. */
const wixImg=(id,w=1200,h=900)=>`https://static.wixstatic.com/media/${id}/v1/fill/w_${w},h_${h},al_c,q_80,enc_auto/${id}`;
const src=(p,w,h)=>typeof p==='string'?p:(p.wix?wixImg(p.wix,w,h):p.local);
const fb=p=>typeof p==='string'?'':`onerror="this.onerror=null;this.src='${p.local}'"`;
const alt=p=>typeof p==='string'?'':(p.alt||'');
const embed=v=>v.host==='youtube'?`https://www.youtube-nocookie.com/embed/${v.id}?autoplay=1&rel=0`:`https://player.vimeo.com/video/${v.id}?autoplay=1`;
const $=(q,el=document)=>el.querySelector(q);
const check='<span class="check">&#10003;</span>';
const li=a=>a.map(x=>`<li>${check}<span>${x}</span></li>`).join('');

// lightbox: opens photos large (project cards and the main photo viewer)
const lb=document.createElement('div'); lb.className='lb'; lb.hidden=true; lb.setAttribute('role','dialog'); lb.setAttribute('aria-modal','true'); lb.setAttribute('aria-label','Photo viewer');
lb.innerHTML='<span class="lb-c"></span><figure><img alt=""><figcaption></figcaption></figure><button class="lb-p" type="button" aria-label="Previous photo">&#8249;</button><button class="lb-n" type="button" aria-label="Next photo">&#8250;</button><button class="lb-x" type="button" aria-label="Close">&#10005;</button>';
document.body.appendChild(lb);
let lbList=[], lbI=0, lbLast=null;
const lbShow=()=>{const it=lbList[lbI]; lb.querySelector('img').src=it.src; lb.querySelector('img').alt=it.title||it.text||'';
  lb.querySelector('figcaption').innerHTML=(it.title?`<b>${it.title}</b>`:'')+(it.level?`<small>${it.level}</small>`:'')+(it.text&&it.title?it.text:'');
  const many=lbList.length>1; lb.querySelector('.lb-p').hidden=!many; lb.querySelector('.lb-n').hidden=!many; lb.querySelector('.lb-c').textContent=many?`${lbI+1} / ${lbList.length}`:'';};
function lightbox(list,i){lbList=list; lbI=i||0; lbLast=document.activeElement; lbShow(); lb.hidden=false; document.body.classList.add('lb-open'); lb.querySelector('.lb-x').focus();}
const lbClose=()=>{lb.hidden=true; document.body.classList.remove('lb-open'); if(lbLast&&lbLast.focus) lbLast.focus();};
const lbStep=d=>{lbI=(lbI+d+lbList.length)%lbList.length; lbShow();};
lb.querySelector('.lb-x').onclick=lbClose; lb.querySelector('.lb-p').onclick=()=>lbStep(-1); lb.querySelector('.lb-n').onclick=()=>lbStep(1);
lb.onclick=e=>{if(e.target===lb||e.target.tagName==='FIGURE') lbClose();};
addEventListener('keydown',e=>{if(lb.hidden)return; if(e.key==='Escape')lbClose(); if(e.key==='ArrowLeft')lbStep(-1); if(e.key==='ArrowRight')lbStep(1);});
let lbX=null; lb.addEventListener('touchstart',e=>{lbX=e.touches[0].clientX;},{passive:true});
lb.addEventListener('touchend',e=>{if(lbX===null)return; const dx=e.changedTouches[0].clientX-lbX; if(Math.abs(dx)>50) lbStep(dx<0?1:-1); lbX=null;});

function render(proj){
  const photos = proj ? proj.photos : PAGE.photos;
  const items = photos.map(p=>({type:'img',p})).concat(PAGE.video.id?[{type:'video'}]:[]); // video slide only shows once a video id is added
  $('#track').innerHTML = items.map((it,i)=>it.type==='img'
    ? `<div class="slide"><img class="zoom" data-i="${i}" src="${src(it.p)}" ${fb(it.p)} alt="${proj&&i===0?proj.name+' — the finished project':alt(it.p)||PAGE.name+' at Prowell WoodSkills'}" ${i?'loading="lazy"':''}></div>`
    : `<div class="slide" id="vslide"><button class="vposter" type="button" aria-label="Play video"><img src="${src(PAGE.videoPoster)}" ${fb(PAGE.videoPoster)} alt=""><span class="play">&#9658;</span><span class="vl">${PAGE.videoLabel}</span>${PAGE.video.id?'':'<span class="soon">Video coming soon</span>'}</button></div>`).join('');
  $('#thumbs').innerHTML = items.map((it,i)=>it.type==='img'
    ? `<button type="button" aria-label="Photo ${i+1}"><img src="${src(it.p,200,150)}" ${fb(it.p)} alt=""></button>`
    : `<button type="button" class="vt" aria-label="Video"><img src="${src(PAGE.videoPoster,200,150)}" ${fb(PAGE.videoPoster)} alt=""></button>`).join('');
  if(PAGE.video.id){ $('#vslide .vposter').onclick=()=>{$('#vslide').innerHTML=`<iframe src="${embed(PAGE.video)}" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="${PAGE.name} video"></iframe>`;}; }
  const track=$('#track'), th=[...$('#thumbs').children], n=items.length, prev=$('.nb-prev'), next=$('.nb-next');
  const idx=()=>Math.round(track.scrollLeft/track.clientWidth), go=i=>track.scrollTo({left:i*track.clientWidth});
  const sync=()=>{const i=idx();th.forEach((t,j)=>t.classList.toggle('on',j===i));prev.disabled=i===0;next.disabled=i===n-1;$('#count').textContent=i===n-1?'Video':`${i+1} / ${n-1}`;};
  th.forEach((t,i)=>t.onclick=()=>go(i)); prev.onclick=()=>go(Math.max(0,idx()-1)); next.onclick=()=>go(Math.min(n-1,idx()+1));
  track.onscroll=()=>requestAnimationFrame(sync); track.scrollLeft=0; sync();
  track.querySelectorAll('img.zoom').forEach(im=>im.onclick=()=>lightbox(photos.map(p=>({src:src(p,1600,1200),title:proj?proj.name:'',text:alt(p)})),+im.dataset.i));

  if(proj){
    $('#sub').hidden=false; $('#sub').textContent=`${proj.name} · ${proj.level}`;
    $('#lede').textContent=proj.blurb;
    $('#stripTitle').textContent=`What they'll learn building the ${proj.name}`;
    $('#stripBody').innerHTML=`<ul class="learn">${li(proj.learn)}</ul>`;
    document.querySelectorAll('.pick').forEach(b=>b.classList.toggle('on',b.dataset.id===proj.id));

  }
}

// static parts
document.title=`${PAGE.name} · Prowell WoodSkills`;
$('#crumbName').textContent=PAGE.name; $('#tag').textContent=PAGE.tag; $('#title').innerHTML=PAGE.titleHtml;
$('#lede').textContent=PAGE.lede||'';
$('#facts').innerHTML=PAGE.facts.map(([k,v])=>`<div><dt>${k}</dt><dd>${v}</dd></div>`).join('');
$('#price').textContent=PAGE.price; $('#priceNote').textContent=PAGE.priceNote;
const book=$('#book'); book.textContent=PAGE.bookLabel;
if(PAGE.bookHref){book.href=PAGE.bookHref;} else {book.href=mail(PAGE.mailSubject,PAGE.waMsg);}
$('#alt').innerHTML=PAGE.altHtml||'';
$('#inc').innerHTML=li(PAGE.included); $('#bring').innerHTML=li(PAGE.bring);
$('#sideTitle').textContent=PAGE.sideTitle;
$('#sideBody').innerHTML=PAGE.sideSteps?`<div class="steps">${PAGE.sideSteps.map((d,i)=>`<div><b><i>${i+1}</i>${d[0]}</b><span>${d[1]}</span></div>`).join('')}</div>`:`<div class="chips2">${PAGE.perfectFor.map(x=>`<span>${x}</span>`).join('')}</div>`;
if(PAGE.learnAll){
  $('#stripTitle').textContent=PAGE.learnTitle;
  $('#stripBody').innerHTML=`<ul class="learn">${li(PAGE.learnAll)}</ul>`;
} else {
  $('#stripTitle').textContent=PAGE.dayTitle;
  $('#stripBody').innerHTML=`<div class="steps">${PAGE.day.map((d,i)=>`<div><b><i>${i+1}</i>${d[0]}</b><span>${d[1]}</span></div>`).join('')}</div>`;
}
render(null);
// projects showcase (the experience stays the same; the project is what they take home)
if(PAGE.projects){
  const sc=$('#showcase'); sc.hidden=false;
  sc.innerHTML=`<div class="sc-head"><h2>${PAGE.projectsTitle}</h2>${PAGE.projectsIntro?`<p>${PAGE.projectsIntro}</p>`:''}</div>
    <div class="sc-row">${PAGE.projects.map(p=>`<figure class="sc-card" id="${p.id}" tabindex="0" role="button" aria-label="View ${p.name} photo larger"><img src="${p.photos[0]}" alt="${p.name}" loading="lazy"><figcaption>${p.name}</figcaption></figure>`).join('')}</div>`;
  const hl=()=>{const el=location.hash&&document.getElementById(location.hash.slice(1));
    document.querySelectorAll('.sc-card').forEach(c=>c.classList.toggle('on',c===el));
    if(el&&el.classList.contains('sc-card')){el.scrollIntoView({block:'center',inline:'center'});}};
  hl(); addEventListener('hashchange',hl);
  const cards=[...document.querySelectorAll('.sc-card')], plist=PAGE.projects.map(p=>({src:p.photos[0],title:p.name,level:p.level,text:p.blurb}));
  cards.forEach((c,i)=>{c.onclick=()=>lightbox(plist,i); c.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();lightbox(plist,i);}};});
}
// project options / how projects work
if(PAGE.projectsBlock){
  const P=PAGE.projectsBlock, pb=$('#pblock'); pb.hidden=false; if(!P.how) pb.classList.add('single');
  const body=P.collage
    ? `<div class="collage-wrap" id="collageWrap"><div class="collage">${P.collage.map(c=>`<img src="images/craft-ideas/${c[0]}.webp" alt="${c[1]}" title="${c[1]}"${c[2]?` width="${c[2]}" height="${c[3]}"`:''} decoding="async" onerror="this.remove()">`).join('')}</div></div><button class="collage-more" type="button" id="collageMore">See all ${P.collage.length} ideas</button>`
    : `<div class="ideas">${P.ideas.map(i=>`<div class="idea"><b>${i[0]}</b><span>${i[1]}</span></div>`).join('')}</div>`;
  const ideas=`<div class="card"><h2>${P.ideasTitle}</h2>${P.ideasIntro?`<p>${P.ideasIntro}</p>`:''}${body}${P.note?`<div class="pnote">${P.note}</div>`:''}</div>`;
  const how=P.how?`<div class="card"><h2>${P.how.title}</h2>${P.how.size?`<span class="sizebadge">${P.how.size}</span>`:''}<div class="how4">${P.how.steps.map((st,i)=>`<div><b><i>${i+1}</i>${st[0]}</b><span>${st[1]}</span></div>`).join('')}</div></div>`:'';
  pb.innerHTML=how+ideas;
  if(P.collage){ pb.classList.add('stack'); const w=$('#collageWrap'), b=$('#collageMore');
    b.onclick=()=>{const o=w.classList.toggle('open'); b.textContent=o?'Show fewer ideas':`See all ${P.collage.length} ideas`; if(!o) w.scrollIntoView({block:'nearest'});}; }
}
// nav (header stays solid on these pages)
const menu=$('#mobileMenu'), hb=$('#hamburgerBtn'); $('#siteNav').classList.add('scrolled');
hb.onclick=()=>{const o=menu.classList.toggle('open');document.body.classList.toggle('menu-open',o);hb.setAttribute('aria-expanded',o);};
menu.querySelectorAll('a').forEach(a=>a.onclick=()=>{menu.classList.remove('open');document.body.classList.remove('menu-open');});
</script>'''

L = lambda n: f'images/studio/studio-{n}.webp'
SP = lambda ns: [L(n) for n in ns]

PAGES = {
 'holiday-projects.html': dict(
   name='Kids Holiday Experience', tag='Kids · ages 8–16 · school holidays',
   titleHtml='Kids Holiday <em>Experience</em>',
   lede="School holidays, but you still have to work? Don't let them spend the day at home on video games. Give your kids something meaningful to do: three hours of healthy, hands-on fun in our professional woodworking studio, where they learn real skills, use real tools safely and come home proud of something they built themselves.",
   photos=SP([12,13,3,9,16,4,22]),
   learnTitle="What every child learns",
   learnAll=['Using real hand tools safely','Measuring and marking accurately','Cutting straight and square','Gluing, clamping or screwing joints','Sanding and finishing','Following a plan from start to finish'],
   projectsTitle='Projects available these holidays',
   projectsIntro='',
   facts=[['Duration','1 day · 3 hrs'],['Ages','8–16'],['Group','Max 8 kids'],['Level','Beginner']],
   price='R370', priceNote='per child, per project. All materials included.',
   bookLabel='See dates & book', bookHref='index.html#calendar',
   altHtml='One-day experiences in the school holidays. Pick a date on the calendar.',
   included=['All timber, glue and hardware','Tools and safety gear at every bench','Step-by-step guidance from start to finish','A finished project to take home','A certificate of completion'],
   bring=['Closed shoes','Clothes that can take wood dust','A water bottle','A snack'],
   sideTitle='How the day works',
   sideSteps=[['Introduction to woodworking','The wood, the tools, how to use them safely, and the safety gear.'],
              ['Start building','Hands-on: measure, cut and assemble, with help at every step.'],
              ['Break time','Snack time, play, and a go at some of the tools they like.'],
              ['Finish & take it home','Sand, finish, and leave with the project and a certificate.']],
   videoLabel='Watch a holiday experience', video={'host':'youtube','id':''}, videoPoster=L(13),
   projects=[
     dict(id='book-stand', name='Book Stand', level='Hand tools & glue',
       blurb='An angled stand that holds a recipe book, reading book or tablet. It teaches how to cut angles and build something that stands up straight.',
       learn=['Measuring and marking angles','Cutting accurate angles in a mitre box','Gluing a stable support','Clamping while the glue sets','Sanding edges and corners'],
       photos=['images/projects/book-stand.webp']+SP([9,5,21])),
     dict(id='offcut-box', name='Offcut Box', level='Hand tools & glue',
       blurb='A sturdy little box with grip handles on the ends, made to hold pencils, toys or workshop offcuts. Building a square box is a real woodworking milestone.',
       learn=['Building a square box','Making four sides fit together','Gluing and clamping a box','Adding handles','Sanding a box inside and out'],
       photos=['images/projects/offcut-box.webp']+SP([17,18,20])),
     dict(id='key-rack', name='Key Rack', level='Drill & screws · best for 12+',
       blurb='A wall-mounted key rack with brass hooks. Kids step up to a cordless drill and screws to build something that hangs by the front door for years.',
       learn=['Using a cordless drill safely','Pre-drilling and screwing joints','Fitting brass hooks','Building a frame','Finishing with wood oil'],
       photos=['images/projects/key-rack.webp']+SP([13,14,7])),
     dict(id='coat-hook', name='Coat Rack', level='Drill & screws · best for 12+',
       blurb='A wall rail with wooden pegs for hats, coats and school bags. A bigger, stronger build that uses a drill and screws, and finally gives the school bag a home.',
       learn=['Measuring and spacing pegs evenly','Drilling and screwing pegs to a rail','Making strong joints that carry weight','Sanding and finishing with wood oil','Planning a project from start to finish'],
       photos=['images/projects/coat-hook.webp']+SP([10,2,24])),
     dict(id='serving-tray', name='Serving Tray', level='Hand & power tools',
       blurb='A solid serving tray with cut-out handles on both ends, big enough for tea, snacks or breakfast in bed. Kids use real power tools, with supervision, to shape the handles and build a tray the family will use every day.',
       learn=['Measuring and marking a frame','Cutting handle slots with power tools, safely and under supervision','Building a square frame around a base','Gluing and fixing strong corners','Sanding the handles smooth and finishing'],
       photos=['images/projects/serving-tray.webp']+SP([12,17,9])),
     dict(id='christmas-decor', name='Christmas Decor Set', level='Hand tools & glue',
       blurb='A Christmas set to take home: a wooden cross with a rope hanger and a little tea-light house. A festive build for the December holidays that makes a lovely handmade gift.',
       learn=['Measuring and marking accurately','Cutting straight with a pull saw and mitre box','Cutting the angled roof pieces','Gluing and clamping small parts','Sanding and finishing for display'],
       photos=['images/projects/christmas-decor.webp']+SP([13,22,5])),
   ]),
 'kids-birthday-party.html': dict(
   name='Kids Birthday Party', tag='Kids · ages 8–16 · booked by request',
   titleHtml='The party where they <em>build their own gift.</em>',
   lede="You choose one project for the party, and every guest builds it from start to finish at their own workbench, with real tools. Then it's cake time at the birthday table. They go home proud, with something they made themselves.",
   facts=[['Duration','3 hours'],['Ages','8–16'],['Guests','Up to 8 kids'],['Studio','All yours']],
   price='R2,900', priceNote='Flat rate for the party, up to 8 kids (about R363 per child).',
   bookLabel='Request booking', waMsg=WA['WA_PARTY'], mailSubject='Kids Birthday Party booking request',
   altHtml='Booked by request: tell us your preferred date and we will confirm it.',
   included=['Exclusive use of the studio','A bench, tools and safety gear for every guest','All timber and hardware','A finished project for every guest','A birthday table for cake and drinks','Music throughout'],
   bring=['Closed shoes for every child','Clothes that can take wood dust','Birthday cake, drinks and extras','Or add a decorated cake for R300'],
   dayTitle='How the party works',
   day=[['Welcome & safety','Safety gear on and a quick, friendly briefing.'],['Same project, together','The whole group builds the project you chose when booking, side by side.'],['Build it','Their own bench, guided from first cut to final sanding.'],['Cake time','Birthday table, candles, and every guest takes their project home.']],
   sideTitle='Perfect for', perfectFor=['Birthdays (ages 8–16)','Kids who love making things','A party they will remember','A gift that lasts'],
   projectsBlock=dict(
     ideasTitle='Choose the party project',
     ideasIntro='Pick one project for the whole group when you book. Everyone builds the same one, like these party favourites:',
     ideas=[['Phone Stand','Holds a phone upright for videos and calls.'],['Name Sign','Their own name, cut, sanded and decorated.'],['Pencil Holder','A chunky holder for the desk or art table.'],['Toy Car','A wooden car with wheels that really roll.'],['Treasure Box','A small box with a lid for special things.'],['Bookends','A pair to keep their favourite books standing.']],
     note='Tell us your choice when you book, at least 2 days before the party, so we can prepare the timber. These are examples while we finalise our party project list; special requests are welcome.'),
   videoLabel='Watch a party in action', video={'host':'youtube','id':''}, videoPoster={'local':L(16)},
   photos=[
     {'wix':'48e650_784ace91e4b743058e09c1dcc53023b2~mv2.jpg','local':L(23),'alt':'Kids at a woodworking birthday party'},
     {'wix':'48e650_98de089ab11244cf90b152a8406e4543~mv2.jpg','local':L(16),'alt':'Party guest with their finished project'},
     {'wix':'48e650_86a478257090409793df6dc54d2b878d~mv2.jpg','local':L(3),'alt':'Birthday party builders in the studio'},
     {'wix':'48e650_294e5bfb8a5a4f129b4d18eb6bfb13ee~mv2.jpg','local':L(9),'alt':'Kids building at their own workbenches'},
     {'wix':'48e650_f76fd946f1394ccfb474b63981ed4089~mv2.jpg','local':L(8),'alt':'Proud party guests with their projects'},
     {'wix':'48e650_ee3a199aac484e5b9beeea69aab7ced1~mv2.jpg','local':L(12),'alt':'Sanding a project at a birthday party'}]),
 # ---- DRAFT pages (Henk 14 Dec 2026): live on the site but hidden (no card, no menu link, noindex). Plans in henk-brain Prowell WoodSkills/Services/ ----
 'bachelor-build.html': dict(
   name='Bachelor Build', tag='Bachelor parties · groups of 5–8 · booked by request',
   titleHtml='Before the big day, <em>build something with the guys.</em>',
   lede="A bachelor morning the guys will actually remember. Two or three hours in our professional woodworking studio in Paarl: real tools, a bit of friendly competition and plenty of banter, with a facilitator guiding the way. Every one of you walks out with something he made, and the groom leaves with a piece signed by the whole crew.",
   facts=[['Duration','2 or 3 hours'],['Group','5 to 8 guys'],['When','Saturdays'],['Skill','No experience needed']],
   price='R550', priceNote='Per person for the 3-hour session, groups of 5 to 8. All materials included. Ask us about the 2-hour session.',
   bookLabel='Request booking', mailSubject='Bachelor Build booking request', navMail='Bachelor Build booking request',
   waMsg="""Hi Henk! My name is [your name] and I'd like to book a Bachelor Build at Prowell WoodSkills.

Preferred date (Saturday): [day and date]
Preferred start time: [e.g. 09:00]
Group size: [5 to 8 guys]
Groom's name and wedding date: [for branding his piece]
Our 3 project choices (if decided): [1. ...  2. ...  3. ...]

Please let me know if that date is available. Thank you!""",
   altHtml='Booked by request on Saturdays. Tell us the date and we will confirm it.',
   included=['A facilitator guiding the group','All tools, safety gear and timber','A finished piece for every guy','A keepsake for the groom, signed by the crew','Coffee and tea','Music and the big screen'],
   bring=['Closed shoes','Clothes that can get dusty','A clear head: drinks come out after tools down','Your crew of 5 to 8'],
   dayTitle='How the morning works',
   day=[['Coffee & safety','Aprons on and a quick safety briefing. The groom gets the Foreman apron.'],
        ['Build it, guided','Each guy builds one of the 3 projects the groom picked: a quick build in 2 hours or a signature build in 3.'],
        ["The Groom's Challenge",'Straightest saw cut and fewest hammer hits, live on the big screen. Losers sweep.'],
        ["Sign the groom's piece",'Everyone brands his name and one line of marriage advice into it.'],
        ['Tools down, then drinks','Group photo, then drinks at the table once the last cut is done.']],
   sideTitle='Perfect for', perfectFor=['Bachelor parties','The groom and his groomsmen','A Saturday morning before the evening plans','Guys who like tools','First-timers welcome'],
   projectsBlock=dict(
     how=dict(title='How the projects work',
       steps=[['The groom picks 3','From the project menu below or your own idea (a photo works).'],
              ['Quick or signature','<strong>Quick builds</strong> fit a 2-hour session; <strong>signature builds</strong> need 3 hours.'],
              ['Send them 2 days before','So we can prepare the timber and the branding iron.'],
              ['Choose on the day','Each guy builds <strong>any one</strong> of the 3. The crew gift is built together.']]),
     ideasTitle='The project menu',
     ideasIntro='Made for the braai, the bar and the garage. Every piece can be branded with initials or the wedding date.',
     ideas=[['Bottle Opener','Quick build, 2 h. Wall-mounted pine board, cast-iron opener and a magnet that catches the caps.'],
            ['Coaster Set','Quick build, 2 h. Four hardwood coasters, initials branded in, oiled.'],
            ['Bottle Balancer','Quick build, 2 h. A hardwood holder that balances one bottle of wine or beer at an angle.'],
            ['Phone Stand','Quick build, 2 h. Angled pine stand for the braai area, garage or desk.'],
            ['Beer Caddy','Signature build, 3 h. Six-bottle pine carrier with a rope or dowel handle and a built-in opener.'],
            ['Braai Spice Box','Signature build, 3 h. Pine box with a sliding lid and dividers for salt and spices.'],
            ['Braai Board','Signature build, 3 h. Hardwood serving board with a handle, oiled and branded.'],
            ['Whisky Flight Board','Signature build, 3 h. Hardwood board that holds 3 or 4 tasting glasses.'],
            ['Valet Tray','Signature build, 3 h. Hardwood tray for watch, wallet and keys, with corner joints.'],
            ["Groom's Keepsake Box",'Crew gift, 3 h. A box for the rings, cufflinks or speech; every guy brands his name on the lid.'],
            ['Advice Braai Board','Crew gift, 2 or 3 h. One big braai board; every guy brands one line of marriage advice into it.'],
            ["Groom's Bench",'Crew gift, 3 h, on request. A garden bench: every guy makes and signs one slat. Extra timber cost.']],
     note='Got your own idea? Send a photo when you book and we will tell you if it fits the 2 or 3 hours.'),
   videoLabel='Watch a group in action', video={'host':'youtube','id':''}, videoPoster={'local':L(18)},
   photos=SP([18,14,22,21,12,10]),
   draft=dict(note="<b>Draft, not linked yet.</b> Working name <b>Bachelor Build</b> (other options: The Groom's Crew, Stag Build). Runs as Craft Together behind the scenes. New 15 Dec: project menu with quick builds (2 h), signature builds (3 h) and crew gifts for the groom; 2-hour price still to set. Lines marked <span class=\"opt\">Optional</span> are extras you have not picked yet.",
     optional=['Saturdays','2 or 3 hours','A keepsake for the groom, signed by the crew','A clear head: drinks come out after tools down',"The Groom's Challenge","Sign the groom's piece",'Tools down, then drinks',"Groom's Keepsake Box"])),
 'corporate-team-build.html': {'name': 'Build the Table', 'tag': 'Company teams · up to 15 people · booked by request', 'titleHtml': 'Your team builds it. <em>Your office keeps it.</em>', 'lede': 'One real piece of furniture, built by your whole team in one day. Together you turn solid hardwood into a modern reception coffee table: charred, inlaid, oiled and branded with your logo. Everyone gets a role, every crew depends on the others, and it only comes together if the team does. Then it goes back to your office, where it stays as the story everyone tells.', 'facts': [['Duration', 'Half day'], ['Team', 'Up to 15'], ['Wood', 'Solid hardwood'], ['Skill', 'No experience needed']], 'price': 'Quote on request', 'priceNote': 'A base price for the furniture piece plus a price per person.', 'bookLabel': 'Request a quote', 'waMsg': "Hi Henk! My name is [your name] from [company] and I'd like a quote for a Build the Table team session at Prowell WoodSkills.\n\nPreferred date: [day and date]\nTeam size: [up to 15 people]\nOccasion: [e.g. year-end function, team day, new team kick-off]\nAnything special: [e.g. logo to brand, colour of the office]\n\nThank you!", 'mailSubject': 'Build the Table team building quote request', 'altHtml': "Weekdays, by request. Tell us your team size and preferred date and we'll send a quote.", 'included': ['A solid hardwood coffee table for your office', 'Your company logo branded into the table', 'A facilitator plus the big-screen build guide', 'All tools, safety gear and finishes', 'Coffee, tea and snacks', 'Time-lapse video and team photo of your build'], 'bring': ['Closed shoes', 'Clothes that can get dusty', "Your logo (we'll make the branding iron)", 'Your team: up to 15 people'], 'dayTitle': 'How the day works', 'day': [['Welcome & briefing', "Coffee, a safety briefing and the reveal of what you're building, on the big screen."], ['Form your crews', 'The team splits into the Base, Top and Finish crews, plus one Foreman who holds the blueprint.'], ['Build against the clock', "Timed rounds with a live countdown and crew progress on the big screen. Every part has to fit the other crews' work."], ['Assembly & reveal', 'The crews bring their parts together, everyone signs the underside, and you brand it with your logo. Time-lapse and team photo to end.']], 'sideTitle': 'Perfect for', 'perfectFor': ['Year-end functions', 'Team days', 'New team kick-offs', 'Management teams', 'Client or partner events', 'Teams who are tired of the usual wine farm'], 'projectsBlock': {'how': {'title': 'How your team works together', 'steps': [['The Foreman', 'Only one person sees the full blueprint. They have to lead and communicate it.'], ['Base crew', 'Cuts and joins the legs and frame, then chars the base with fire (shou sugi ban).'], ['Top crew', 'Glues up the hardwood top and inlays the butterfly keys.'], ['Finish crew', 'Builds the lower shelf, sands, oils and brands your logo.']]}, 'ideasTitle': 'What your team builds', 'ideasIntro': 'A modern reception coffee table that looks at home in any office: warm hardwood, a dark base and details people ask about.', 'ideas': [['Solid hardwood top', 'Oak or iroko that lasts 20+ years, not a craft project.'], ['Charred black base', 'The Japanese shou sugi ban technique, done with a blowtorch.'], ['Butterfly keys', 'Classic inlays across the top, a signature detail.'], ['Lower shelf', 'Space for magazines, plants or your company book.'], ['Your logo, branded', 'Burned into the wood with your own branding iron.'], ['Signed by the team', 'Every name on the underside, where it stays.']]}, 'videoLabel': 'Watch a team build', 'video': {'host': 'youtube', 'id': ''}, 'videoPoster': {'local': 'images/studio/studio-22.webp'}, 'photos': [{'wix': '48e650_b68e59e45776478094483cdcecd335ad~mv2.jpeg', 'local': 'images/studio/studio-14.webp', 'alt': 'A team working at the benches'}, {'wix': '48e650_9f2eca3bc2d54f14a915642eea8a9cc0~mv2.jpeg', 'local': 'images/studio/studio-22.webp', 'alt': 'The studio set up for a group'}, {'wix': '48e650_711ef977c1274b488065b27ba9c9aa5a~mv2.jpeg', 'local': 'images/studio/studio-21.webp', 'alt': 'Finished wooden projects'}, {'wix': '48e650_e86667be730249f9bc20a22f4810ceba~mv2.jpeg', 'local': 'images/studio/studio-12.webp', 'alt': 'Sanding a project'}, {'wix': '48e650_c536967e20044ac5b79e1b51b19a9474~mv2.jpeg', 'local': 'images/studio/studio-18.webp', 'alt': 'Group working at the benches'}, {'wix': '48e650_895e6e7a88dc48058d115c00134fa486~mv2.jpeg', 'local': 'images/studio/studio-10.webp', 'alt': 'Tools and benches in the studio'}, {'wix': '48e650_395dcf55cd4d4737b867572f8c2bc2ff~mv2.jpeg', 'local': 'images/studio/studio-5.webp', 'alt': 'Projects taking shape'}], 'navMail': 'Build the Table team building quote request', 'draft': {'note': '<b>Draft, not linked yet.</b> Working name <b>Build the Table</b> (other options: Team Table Build, The Office Piece). Still to set: prices, half day or full day, wood species. Plan: henk-brain Prowell WoodSkills/Services/corporate-team-building.md', 'optional': []}},
 'woodworking-101.html': dict(
   name='First Cut', tag='Adults · complete beginners · 4-hour workshop',
   titleHtml='Never used a saw? <em>Start here.</em>',
   lede="A dense, hands-on introduction to woodworking for adults. In four hours you learn all the basic tools and techniques one by one, each with a short demo on the big screen, and you practise every step on your own small lidded box. Every topic ends with a quick quiz, so the principles stick. You leave with the box, a cheat sheet and the confidence to start your own projects at home.",
   facts=[['Duration','4 hours'],['Level','Complete beginner'],['Group','Small group'],['You make','A lidded box']],
   price='2027', priceNote='Dates and price to be announced. Ask us and we will tell you first.',
   bookLabel='Ask for a date', mailSubject='First Cut workshop enquiry', navMail='First Cut workshop enquiry',
   waMsg="""Hi Henk! My name is [your name] and I'm interested in the First Cut woodworking workshop at Prowell WoodSkills.

Number of people: [1 or more]
Days that suit me: [e.g. Saturday mornings]

Please let me know when the next one runs. Thank you!""",
   altHtml='For adults with no woodworking experience. Small groups, so everyone gets hands-on time.',
   included=['Your own bench, tools and safety gear','All timber, glue, screws and finish','Short demo videos on the big screen','Quick quizzes after every topic, so it sticks','A finished lidded box to take home','A take-home cheat sheet','Coffee and tea'],
   bring=['Closed shoes','Clothes that can get dusty','Your questions, lots of them'],
   learnTitle='What you will learn, hands-on',
   learnAll=['Workshop safety and good habits','Wood basics: grain, softwood and hardwood, ply and MDF','Measuring and marking accurately','Sawing by hand: crosscut, rip and the pull saw','Planing an edge and a chamfer','Chiselling: paring and chopping safely','Drilling, countersinking and pocket screws','Basic joints: butt, dowel and pocket screw','Gluing, clamping and checking for square','Sanding in the right grit order','Finishing: oil, wax or varnish'],
   sideTitle='How the morning works',
   sideSteps=[['Safety & wood','A quick safety briefing and how to read the wood.'],
              ['Measure, saw & plane','Mark and cut the parts of your box, then true the edges.'],
              ['Chisel, drill & join','Pare the joints clean, pilot holes, pocket screws, glue and clamps.'],
              ['Sand, finish & next steps','Sand, oil, a photo with your box, and where to go from here.']],
   projectsBlock=dict(
     ideasTitle='Also shown on the day',
     ideasIntro='Demonstrated and on your cheat sheet, so you know what to try next:',
     ideas=[['Power tools','What the table saw, mitre saw, jigsaw, router and sander do.'],
            ['Sharpening','How to hone a chisel or plane iron.'],
            ['Wood movement','Why wood swells and shrinks, and how to plan for it.'],
            ['Buying timber','What to look for at the timber yard.'],
            ['A starter tool kit','The few tools worth buying first for home.']]),
   videoLabel='Watch a workshop', video={'host':'youtube','id':''}, videoPoster={'local':L(12)},
   photos=SP([12,13,9,17,5,21]),
   draft=dict(note="<b>Draft, not linked yet.</b> Working names <b>First Cut</b> (other options: Woodworking from Zero, Sawdust Starter). Wood maintenance has its own draft page: wood-maintenance.html. Still to set: price, group size, day and time. Suggested project: a small lidded box. Plan: henk-brain Prowell WoodSkills/woodworking-101-2027.md", optional=[])),

 'wood-maintenance.html': dict(
   name='Fix & Finish', tag='Adults · wood maintenance · 3-hour workshop',
   titleHtml='Look after the wood <em>you already have.</em>',
   lede="A practical 3-hour wood maintenance workshop for anyone who has to care for woodwork: the kitchen at home, or the teak and varnish on a boat. You learn to read the damage, choose the right finish and do the common repairs yourself, hands-on on practice pieces with a short demo on the big screen for every topic. Every topic ends with a quick quiz, so the principles stick.",
   facts=[['Duration','3 hours'],['Level','No experience needed'],['Group','Small group'],['For','Kitchens & boats']],
   price='2027', priceNote='Dates and price to be announced. Ask us and we will tell you first.',
   bookLabel='Ask for a date', mailSubject='Fix & Finish workshop enquiry', navMail='Fix and Finish workshop enquiry',
   waMsg="""Hi Henk! My name is [your name] and I'm interested in the Fix & Finish wood maintenance workshop at Prowell WoodSkills.

Number of people: [1 or more]
Mainly for: [my kitchen / boat woodwork / both]
Days that suit me: [e.g. Saturday mornings]

Please let me know when the next one runs. Thank you!""",
   altHtml='For homeowners, and for anyone heading off to work on boats and yachts.',
   included=['Practice pieces, tools and safety gear','All finishes, fillers and edging','Short demo videos on the big screen','Quick quizzes after every topic, so it sticks','A maintenance calendar and cheat sheet to take home','Coffee and tea'],
   bring=['Closed shoes','Clothes that can get dirty','Photos of the wood you want to fix (optional)'],
   learnTitle='What you will learn, hands-on',
   learnAll=['Safe use of finishes, chemicals and oily rags','Reading the damage: sun, salt, water, wear','Cleaning and sanding before you refinish','Choosing oil, varnish, wax or lacquer','Adjusting cupboard doors and drawer runners','Oiling and caring for wooden worktops','Fixing swollen edges and ironing on edging','Hiding scratches and lifting dents','Teak care: clean, oil or leave it grey','Marine varnish and small boat repairs'],
   sideTitle='How the morning works',
   sideSteps=[['Safety & diagnosis','Chemicals, rags and reading what went wrong.'],
              ['Prep & finishes','Clean, sand and choose the right finish.'],
              ['Kitchen fixes','Doors, drawers, edges, worktops and scratches.'],
              ['Boat woodwork','Teak, oil, varnish and small repairs.']],
   projectsBlock=dict(
     how=dict(title='Who it is for',
       steps=[['Your kitchen','Sagging doors, sticky drawers, a dry worktop or a swollen edge near the sink.'],
              ['Boats and yachts','Heading off to crew or work on a yacht and need to look after the teak and varnish.']]),
     ideasTitle='Practice pieces you work on',
     ideasIntro='Everyone works on the same practice pieces, so you can make mistakes here and not at home:',
     ideas=[['Door & drawer rig','A cupboard door on a hinge and a drawer on runners.'],
            ['Teak panel','Clean, oil and compare it with a bare half.'],
            ['Varnish sample','Sand between coats and lay a thin coat.'],
            ['Damaged board','A swollen edge, scratches and a dent to repair.']]),
   videoLabel='Watch a workshop', video={'host':'youtube','id':''}, videoPoster={'local':L(9)},
   photos=SP([9,5,17,21,12,13]),
   draft=dict(note="<b>Draft, not linked yet.</b> Working name <b>Fix & Finish</b> (other options: Care & Repair, Wood Rescue). Still to set: price, group size, day and time, one mixed workshop or kitchen and boat versions. Plan: henk-brain Prowell WoodSkills/wood-maintenance-2027.md", optional=[])),
 'craft-together.html': dict(
   name='Craft Together', tag='Families, friends & teams · groups of 5–8 · booked by request',
   titleHtml='Skip the wine farm. <em>Build something together.</em>',
   lede="Round up your family, friends or team for a session you will all be talking about. Craft Together is a social, hands-on group outing: the music is on, the coffee is flowing, and everyone gets stuck in with real tools, side by side, with a facilitator guiding the way. There is plenty of laughter, a bit of friendly competition, and three hours later every one of you walks out with something you made yourself.",
   facts=[['Duration','3 hours'],['Group','5 to 8 people'],['When','Weekdays'],['Skill','All levels']],
   price='R550', priceNote='Per person, for groups of 5 to 8. All materials included.',
   bookLabel='Request booking', waMsg=WA['WA_CRAFT'], mailSubject='Craft Together booking request',
   altHtml='Groups only, on weekdays. Tell us your preferred date and we will confirm it.',
   included=['A facilitator guiding your group','All tools and equipment','Timber and hardware for your project','A finished project to take home','Free coffee and tea','Music and a social atmosphere'],
   bring=['Closed shoes','Comfortable clothes that can get dusty','Something to drink and a snack','Your group of 5 to 8 people'],
   dayTitle='How the session works',
   day=[['Coffee & welcome','Meet your facilitator and get a quick safety briefing.'],['Plan & design','Each guest picks one of the 3 projects, plans and designs it, and selects their own timber and materials.'],['Build it, guided','Measure, cut, join and finish with real tools.'],['Take it home','Group photo, and your finished piece goes home with you.']],
   sideTitle='Perfect for', perfectFor=['Family outings','Friends celebrating','Team building','Visitors to the Winelands','Birthdays and get-togethers','All levels, first-timers welcome'],
   projectsBlock=dict(
     how=dict(title='How the projects work', size='Max size 20 × 20 × 20 cm <small>per project</small>',
       steps=[['Pick 3 projects','From our ideas or your own (a photo works).'],
              ['Keep it small','Max <strong>20 × 20 × 20 cm</strong>, so everyone can finish in three hours.'],
              ['Send them 2 days before','So we can prepare the timber.'],
              ['Choose on the day','Each person builds <strong>any one</strong> of the 3.']]),
     ideasTitle='Project ideas to get you started',
     ideasIntro='A few ideas of what groups build. Pick from these or bring your own idea: a photo is enough.',
     # Idea collage: drop more photos into images/craft-ideas/ and add [file name without .webp, short description, width, height] here (width/height optional).
     collage=[["tealight-steps", "Stepped tea-light holder", 330, 235], ["toothbrush-holder", "Toothbrush holder", 240, 400], ["tic-tac-toe", "Tic-tac-toe board", 245, 215], ["cable-organiser", "Cable organiser", 190, 195], ["desk-organiser", "Desk organiser", 286, 320], ["soap-dish", "Soap dish", 335, 325], ["ply-candles", "Plywood candle holders", 220, 275], ["curtain-tieback", "Curtain tie-back", 235, 480], ["glasses-stand", "Glasses stand", 277, 255], ["wine-holder", "Wine and glass holder", 305, 270], ["wine-caddy", "Wine glass caddy", 300, 195], ["toothbrush-stand", "Toothbrush and toothpaste stand", 275, 385], ["hanging-frame", "Hanging photo frame", 307, 310], ["napkin-holder", "Napkin holder", 265, 225], ["christmas-trees", "Wooden Christmas trees", 320, 385], ["toilet-roll-holder", "Toilet roll holder", 310, 185], ["toothpick-house", "Toothpick house", 215, 285], ["magazine-holder", "Magazine holder", 395, 375], ["paper-roll-holder", "Paper roll holder", 315, 245], ["house-tealights", "House tea-light holders", 385, 335], ["photo-frame", "Photo frame", 290, 305]],
     note='Not sure if your idea will work? Include a photo when you book and we will confirm it fits the 20 × 20 × 20 cm size and the 3-hour session.',),
   videoLabel='Watch a group in action', video={'host':'youtube','id':''}, videoPoster={'local':L(22)},
   photos=[
     {'wix':'48e650_b68e59e45776478094483cdcecd335ad~mv2.jpeg','local':L(14),'alt':'A group working on projects at Craft Together'},
     {'wix':'48e650_9f2eca3bc2d54f14a915642eea8a9cc0~mv2.jpeg','local':L(22),'alt':'The studio set up for a group'},
     {'wix':'48e650_711ef977c1274b488065b27ba9c9aa5a~mv2.jpeg','local':L(21),'alt':'Finished wooden projects'},
     {'wix':'48e650_e86667be730249f9bc20a22f4810ceba~mv2.jpeg','local':L(12),'alt':'Sanding a project'},
     {'wix':'48e650_c536967e20044ac5b79e1b51b19a9474~mv2.jpeg','local':L(18),'alt':'Group working at the benches'},
     {'wix':'48e650_895e6e7a88dc48058d115c00134fa486~mv2.jpeg','local':L(10),'alt':'Tools and benches in the studio'},
     {'wix':'48e650_395dcf55cd4d4737b867572f8c2bc2ff~mv2.jpeg','local':L(5),'alt':'Projects taking shape'}]),
}

# Meta click-event script: kept at the end of every page (copied from craft-together.html so a re-run keeps it)
_ct = open('craft-together.html').read()
PIXEL = _ct[_ct.index('<!-- Meta Pixel click events -->'):].rstrip('\n') if '<!-- Meta Pixel click events -->' in _ct else ''
# DRAFT pages (hidden, not linked from the home page or menus): noindex + a "draft" bar + 'Optional' pills; remove `draft` from the page entry when Henk approves it.
DRAFT_CSS = '<style>.pv-bar{position:relative;z-index:5;background:var(--charcoal);color:var(--white);border-radius:14px;padding:12px 16px;margin:0 0 16px;font-size:13.5px;line-height:1.45}.pv-bar b{color:var(--gold-light)}.opt{display:inline-block;margin-left:6px;font-size:10px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;background:var(--gold);color:var(--charcoal);border-radius:100px;padding:2px 8px;vertical-align:middle}</style>'
DRAFT_JS = '''<script>
(function(){var D=PAGE.draft; if(!D)return; var w=document.querySelector('main .wrap'); if(!w)return;
  var b=document.createElement('div'); b.className='pv-bar'; b.innerHTML=D.note; w.insertBefore(b,w.firstChild);
  var m=D.optional||[]; document.querySelectorAll('dd, li span, .steps b, .idea b, .how4 b').forEach(function(el){
    var t=el.textContent.replace(/^\\d+/,'').trim(); if(m.indexOf(t)>-1){var o=document.createElement('span');o.className='opt';o.textContent='Optional';el.appendChild(o);}});
})();
</script>'''
for fname, d in PAGES.items():
    if ONLY and fname not in ONLY: continue
    if isinstance(d.get('videoPoster'), str): pass
    hb = re.sub(r'<title>.*?</title>', f"<title>{d['name']} · Prowell WoodSkills</title>", headbits)
    desc = (d.get('lede') or 'The woodworking projects kids build at the Prowell WoodSkills Kids Holiday Experience in Paarl.')[:155]
    hb = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', hb)
    hdr = header
    if d.get('navMail'):  # request-only pages: nav CTA emails a request, not a holiday spot
        hdr = hdr.replace('<a class="btn btn-primary" href="index.html#calendar">Book a holiday spot</a>', '<a class="btn btn-primary" href="mailto:henkvds17@gmail.com?subject=' + d['navMail'].replace(' ', '%20') + '">Request a date</a>')
    if fname == 'craft-together.html':  # group page: nav CTA requests a date by email, not a holiday spot
        hdr = hdr.replace('<a class="btn btn-primary" href="index.html#calendar">Book a holiday spot</a>', '<a class="btn btn-primary" href="mailto:henkvds17@gmail.com?subject=Craft%20Together%20booking%20request&body=Hi%20Henk%2C%0A%0AI%20would%20like%20to%20book%3A%0ADate%3A%0ATime%3A%0AGroup%20size%3A%0A%0AMy%20name%3A%0A">Request a date</a>')
    if d.get('draft'):
        hb = hb.replace('<title>', '<meta name="robots" content="noindex, nofollow">\n<title>', 1)
    page = top + hb + style + '\n' + CSS + ('\n' + DRAFT_CSS if d.get('draft') else '') + '\n' + hdr + BODY + footer + '\n' + SCRIPT.replace('__PAGE__', json.dumps(d, ensure_ascii=False, indent=1)) + '\n'
    if d.get('draft'): page += DRAFT_JS + '\n'
    if PIXEL: page += '\n' + PIXEL + '\n'
    open(fname, 'w').write(page)
    print(fname, len(page))
