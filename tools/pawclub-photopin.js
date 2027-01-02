// Paw Club photo pin: AI photo on top (title over a dark fade) + compact cheat sheet below. 1000 x 1900.
const fs=require('fs'),path=require('path');
const R=require(''+__dirname+'/pawclub-pins.js'); const {CSS,C}=R;
const src=fs.readFileSync(''+__dirname+'/pawclub-pins.js','utf8');
// reuse layouts + CAT by evaluating the module source pieces
const M={}; new Function('require','module','__dirname','M', src.replace("module.exports = { page, CSS, C };","M.layouts=layouts;M.CAT=CAT;M.foot=foot;M.esc=esc;M.title=title;M.C=C;").replace(/if \(require\.main === module\)[\s\S]*$/,''))(require,{},__dirname,M);
const trim=(p,k)=>{p=JSON.parse(JSON.stringify(p));const L=p.layout;
 if(L==='checklist'){p.groups=p.groups.slice(0,k>0?2:4);p.groups.forEach(g=>g.items=g.items.slice(0,[4,4,3,3][k]||3));}
 if(L==='schedule'){p.rows=p.rows.slice(0,[4,4,3,3][k]||3);p.rows.forEach(r=>r.points=r.points.slice(0,[2,2,2,1][k]||1));}
 if(L==='safelist'){p.safe=p.safe.slice(0,[4,4,3,3][k]||3);p.never=p.never.slice(0,[4,4,3,3][k]||3);p.careful=p.careful.slice(0,k>0?0:3);}
 if(L==='names'){if(p.subtitle){p.subtitle=p.subtitle.replace(/^\d+\s+/,'');p.subtitle=p.subtitle.charAt(0).toUpperCase()+p.subtitle.slice(1);}p.groups=p.groups.slice(0,[2,2,2,1][k]||1);p.groups.forEach(g=>g.items=g.items.slice(0,[9,9,6,9][k]||6));}
 if(L==='tips'){p.tips=p.tips.slice(0,[5,4,4,3][k]||3);}
 if(L==='recipe'){p.ingredients=p.ingredients.slice(0,[4,4,3,3][k]||3);p.steps=p.steps.slice(0,[5,4,4,3][k]||3);}
 if(k>=1) delete p.note; return p;};
const extra=`
.photo{position:relative;height:960px;flex:none;overflow:hidden}
body.ov,body.ov .pin{background:transparent!important}
body.ov .pin{background:linear-gradient(to bottom,transparent 960px,#fff9f3 960px)!important}
body.ov .photo img{visibility:hidden}
.photo img{width:100%;height:100%;object-fit:cover;object-position:50% 40%;display:block}
.photo .pill{position:absolute;top:44px;left:56px;box-shadow:0 4px 14px rgba(0,0,0,.18)}
.band{position:absolute;left:0;right:0;bottom:0;padding:150px 56px 38px;background:linear-gradient(to bottom,rgba(62,44,34,0),rgba(62,44,34,.78) 45%,rgba(62,44,34,.92))}
.band h1{color:${C.surface};font-size:86px;max-width:none;margin:0;line-height:1}
.band h1 .hl{box-shadow:inset 0 -.22em 0 ${C.terra}}
.band p{color:#f6ecdf;font-size:31px;font-weight:700;margin-top:14px;line-height:1.25}
.body{padding:28px 56px 22px;gap:16px}
.panel{padding:16px 22px}
.panel h3{font-size:32px!important;margin-bottom:4px}
.ck li,.it li,.ng li{font-size:29px!important;padding-top:3px!important;padding-bottom:3px!important}
.pts li{font-size:27px!important}
.steps li{font-size:28px!important;padding:6px 0 6px 56px!important}
.ing li{font-size:29px!important;padding:4px 0!important}
.tip b{font-size:29px!important}.tip span{font-size:23px!important}
.age{font-size:34px!important}
.it li span small{font-size:21px!important}
.note{font-size:23px}
`;
const html=(p,photo,ov)=>{const c=M.CAT[p.category];
 return `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}${extra}</style></head><body class="${ov?'ov':''}"><div class="pin">
<div class="photo"><img src="${photo}"><span class="pill" style="background:${c.fill};color:${c.text}">${M.esc(c.label)}</span>
<div class="band"><h1>${M.title(p.title)}</h1>${p.subtitle?`<p>${M.esc(p.subtitle)}</p>`:''}</div></div>
${M.layouts[p.layout](p)}${M.foot(p)}</div></body></html>`;};
module.exports={html,trim};
if(require.main===module)(async()=>{const [, , specFile, out='out', mode='']=process.argv; const OV=mode==='overlay'; const pins=JSON.parse(fs.readFileSync(specFile,'utf8'));
 fs.mkdirSync(out,{recursive:true}); const {chromium}=require('playwright'); const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1000,height:1900}});
 for(const p of pins){ const photo='data:image/jpeg;base64,'+fs.readFileSync(p.photo).toString('base64'); let k=0,over=1,h;
  while(k<5){ const t=trim(p,k); h=html(t,photo,OV); await pg.setContent(h,{waitUntil:'load'}); await pg.evaluate(()=>document.fonts.ready);
   over=await pg.evaluate(()=>{const b=document.querySelector('.body');const t=document.querySelector('.band h1');return Math.max(b.scrollHeight-b.clientHeight, t.getBoundingClientRect().top<120?999:0);}); if(over<=1) break; k++; }
  await pg.screenshot({path:path.join(out,p.file+'.png'),omitBackground:OV}); console.log(p.file,'level',k,over>1?'OVERFLOW '+over:'ok'); }
 await b.close();})();
