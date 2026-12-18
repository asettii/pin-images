// Paw Club cheat-sheet pin renderer (1000 x 1900, tall).
// Usage: node tiny-paw-cheatsheet.js pins.json outdir   -> one PNG + one HTML per pin
// Layouts: checklist, schedule, safelist. Colours and type follow the Tiny Paw Club design system.
const fs = require('fs'), path = require('path');
const font = f => fs.readFileSync(path.join(__dirname, 'node_modules/@fontsource-variable', f)).toString('base64');
const FONTS = `@font-face{font-family:Fraunces;src:url(data:font/woff2;base64,${font('fraunces/files/fraunces-latin-full-normal.woff2')}) format('woff2');font-weight:100 900}
@font-face{font-family:Nunito;src:url(data:font/woff2;base64,${font('nunito/files/nunito-latin-wght-normal.woff2')}) format('woff2');font-weight:200 1000}`;

const C = { surface:'#fff9f3', card:'#f6ecdf', line:'#e7d7c5', ink:'#3e2c22', muted:'#7a6153', terra:'#b95549', terraDeep:'#9c4136',
  sage:'#a9bfa1', sageDeep:'#4e6a4a', brown:'#8a5a3b', honey:'#e3a948', blush:'#f2b8a8' };
// category -> label fill, label text, accent used for headings and markers
const CAT = {
  kitten: { label:'Kitten care', fill:C.terra, text:C.surface, accent:C.terraDeep, art:'kitten' },
  puppy:  { label:'Puppy care', fill:C.sage, text:C.ink, accent:C.sageDeep, art:'puppy' },
  safety: { label:'Pet safety', fill:C.honey, text:C.ink, accent:C.brown, art:'bowl' },
  treats: { label:'Dog treat recipes', fill:C.brown, text:C.surface, accent:C.brown, art:'biscuits' },
  dogcare: { label:'Dog care', fill:C.sage, text:C.ink, accent:C.sageDeep, art:'puppy' },
  training:{ label:'Dog training', fill:C.sageDeep, text:C.surface, accent:C.sageDeep, art:'puppy' },
  names:   { label:'Pet names', fill:C.blush, text:C.ink, accent:C.terraDeep, art:'kitten' },
  diy:     { label:'DIY & enrichment', fill:C.honey, text:C.ink, accent:C.brown, art:'yarn' },
  christmas:{ label:'Christmas with pets', fill:C.terraDeep, text:C.surface, accent:C.terraDeep, art:'tree' } };
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
// *word* in a title gets the blush highlight
const phone = s => esc(s).replace(/(\(\d{3}\) \d{3}-\d{4})/g,'<span style="white-space:nowrap">$1</span>');
const title = s => esc(s).replace(/\*(.+?)\*/g, '<span class="hl">$1</span>');

const ART = {
 kitten:`<svg viewBox="0 0 220 220"><path d="M48 92L58 26L104 64Z" fill="${C.terra}" stroke="${C.terra}" stroke-width="12" stroke-linejoin="round"/><path d="M172 92L162 26L116 64Z" fill="${C.terra}" stroke="${C.terra}" stroke-width="12" stroke-linejoin="round"/><path d="M62 74L66 46L86 62Z" fill="${C.blush}"/><path d="M158 74L154 46L134 62Z" fill="${C.blush}"/><ellipse cx="110" cy="124" rx="78" ry="70" fill="${C.terra}"/><ellipse cx="82" cy="118" rx="9" ry="11" fill="${C.ink}"/><ellipse cx="138" cy="118" rx="9" ry="11" fill="${C.ink}"/><circle cx="85" cy="114" r="3" fill="${C.surface}"/><circle cx="141" cy="114" r="3" fill="${C.surface}"/><path d="M101 140H119L110 150Z" fill="${C.ink}" stroke="${C.ink}" stroke-width="4" stroke-linejoin="round"/><ellipse cx="62" cy="146" rx="13" ry="7" fill="${C.blush}"/><ellipse cx="158" cy="146" rx="13" ry="7" fill="${C.blush}"/><g stroke="${C.surface}" stroke-width="3" stroke-linecap="round"><path d="M26 136L56 140M28 154L56 150M194 136L164 140M192 154L164 150"/></g></svg>`,
 puppy:`<svg viewBox="0 0 220 220"><ellipse cx="110" cy="120" rx="74" ry="72" fill="${C.brown}"/><path d="M50 72C24 70 14 110 22 146C28 170 48 172 56 154C64 132 66 100 66 82Z" fill="${C.terraDeep}"/><path d="M170 72C196 70 206 110 198 146C192 170 172 172 164 154C156 132 154 100 154 82Z" fill="${C.terraDeep}"/><ellipse cx="110" cy="150" rx="40" ry="32" fill="${C.surface}"/><ellipse cx="84" cy="112" rx="9" ry="11" fill="${C.ink}"/><ellipse cx="136" cy="112" rx="9" ry="11" fill="${C.ink}"/><circle cx="87" cy="108" r="3" fill="${C.surface}"/><circle cx="139" cy="108" r="3" fill="${C.surface}"/><ellipse cx="110" cy="138" rx="13" ry="9" fill="${C.ink}"/><path d="M110 147V160M98 162Q110 170 122 162" stroke="${C.ink}" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="66" cy="140" rx="11" ry="6" fill="${C.blush}"/><ellipse cx="154" cy="140" rx="11" ry="6" fill="${C.blush}"/></svg>`,
 biscuits:`<svg viewBox="0 0 220 220"><g transform="rotate(-18 110 110)"><path d="M52 92a20 20 0 1 1 26-24h64a20 20 0 1 1 26 24a20 20 0 1 1-26 24H78a20 20 0 1 1-26-24Z" fill="${C.brown}"/><g fill="${C.terraDeep}"><circle cx="96" cy="88" r="3.5"/><circle cx="112" cy="98" r="3.5"/><circle cx="126" cy="86" r="3.5"/></g></g><g transform="rotate(14 110 150)"><path d="M62 152a18 18 0 1 1 23-22h50a18 18 0 1 1 23 22a18 18 0 1 1-23 22H85a18 18 0 1 1-23-22Z" fill="${C.honey}"/><g fill="${C.brown}"><circle cx="100" cy="148" r="3.2"/><circle cx="116" cy="156" r="3.2"/><circle cx="128" cy="146" r="3.2"/></g></g></svg>`,
 yarn:`<svg viewBox="0 0 220 220"><circle cx="110" cy="112" r="74" fill="${C.terra}"/><g fill="none" stroke="${C.blush}" stroke-width="7" stroke-linecap="round"><path d="M52 80Q110 120 170 72"/><path d="M40 112Q110 150 182 110"/><path d="M52 148Q110 178 168 150"/><path d="M84 44Q130 110 92 182"/></g><path d="M176 150Q206 176 186 200Q170 214 150 204" fill="none" stroke="${C.terra}" stroke-width="7" stroke-linecap="round"/></svg>`,
 tree:`<svg viewBox="0 0 220 220"><path d="M110 24L52 104H82L40 162H180L138 104H168Z" fill="${C.sageDeep}" stroke="${C.sageDeep}" stroke-width="8" stroke-linejoin="round"/><rect x="96" y="162" width="28" height="34" rx="4" fill="${C.brown}"/><path d="M110 8l6 13 14 2-10 10 2 14-12-7-12 7 2-14-10-10 14-2z" fill="${C.honey}"/><g><circle cx="88" cy="96" r="9" fill="${C.terra}"/><circle cx="132" cy="122" r="9" fill="${C.honey}"/><circle cx="76" cy="146" r="9" fill="${C.blush}"/><circle cx="146" cy="150" r="9" fill="${C.terra}"/><circle cx="112" cy="70" r="8" fill="${C.blush}"/></g></svg>`,
 bowl:`<svg viewBox="0 0 220 220"><ellipse cx="110" cy="92" rx="58" ry="56" fill="${C.brown}"/><path d="M62 52C40 50 32 84 38 110C42 128 58 130 64 116C70 98 72 74 72 62Z" fill="${C.terraDeep}"/><path d="M158 52C180 50 188 84 182 110C178 128 162 130 156 116C150 98 148 74 148 62Z" fill="${C.terraDeep}"/><ellipse cx="110" cy="116" rx="31" ry="24" fill="${C.surface}"/><ellipse cx="90" cy="86" rx="7" ry="9" fill="${C.ink}"/><ellipse cx="130" cy="86" rx="7" ry="9" fill="${C.ink}"/><ellipse cx="110" cy="106" rx="10" ry="7" fill="${C.ink}"/><path d="M40 160H180L166 204H54Z" fill="${C.sage}"/><rect x="32" y="150" width="156" height="18" rx="9" fill="${C.sageDeep}"/><path d="M84 142a8 8 0 1 1 10-10h32a8 8 0 1 1 10 10a8 8 0 1 1-10 10H94a8 8 0 1 1-10-10Z" fill="${C.surface}" stroke="${C.line}" stroke-width="2"/></svg>` };

const MARK = `<svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="58" fill="${C.surface}"/><g fill="${C.terra}"><ellipse cx="37" cy="50" rx="8" ry="11" transform="rotate(-22 37 50)"/><ellipse cx="51" cy="36" rx="8" ry="11" transform="rotate(-7 51 36)"/><ellipse cx="69" cy="36" rx="8" ry="11" transform="rotate(7 69 36)"/><ellipse cx="83" cy="50" rx="8" ry="11" transform="rotate(22 83 50)"/><path d="M60 95C44 83 37 75 37 66C37 58 43 53 50 53C55 53 58 56 60 59C62 56 65 53 70 53C77 53 83 58 83 66C83 75 76 83 60 95Z"/></g></svg>`;
const ICON = {
 yes:`<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="${C.sageDeep}"/><path d="M11 21l6 6 12-13" stroke="${C.surface}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
 no:`<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="${C.terra}"/><path d="M13 13l14 14M27 13L13 27" stroke="${C.surface}" stroke-width="5" stroke-linecap="round"/></svg>`,
 careful:`<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="${C.honey}"/><path d="M20 10v13" stroke="${C.ink}" stroke-width="5" stroke-linecap="round"/><circle cx="20" cy="30" r="3.2" fill="${C.ink}"/></svg>` };

const CSS = `${FONTS}
*{box-sizing:border-box;margin:0}
body{background:${C.surface}}
.pin{width:1000px;height:1900px;background:${C.surface};color:${C.ink};font-family:Nunito,sans-serif;position:relative;overflow:hidden;display:flex;flex-direction:column}
.head{position:relative;padding:60px 64px 0;min-height:400px}
.pill{display:inline-block;font-weight:800;font-size:26px;letter-spacing:.02em;padding:10px 24px;border-radius:999px}
.art{position:absolute;top:44px;right:44px;width:230px;height:230px}
.art svg{width:100%;height:100%}
h1{font-family:Fraunces,serif;font-weight:700;font-variation-settings:"opsz" 72,"SOFT" 100;font-size:84px;line-height:.98;letter-spacing:-.02em;margin-top:28px;max-width:650px}
h1 .wide{display:block;max-width:none}
.hl{box-shadow:inset 0 -.26em 0 ${C.blush}}
.sub{font-size:31px;line-height:1.3;color:${C.muted};margin-top:20px;max-width:860px;font-weight:600}
.body{flex:1;padding:30px 64px 30px;display:flex;flex-direction:column;gap:20px;min-height:0}
.panel{background:${C.card};border:2px solid ${C.line};border-radius:20px;box-shadow:0 4px 0 ${C.line};padding:22px 26px}
.panel h3{font-family:Fraunces,serif;font-weight:700;font-variation-settings:"opsz" 36,"SOFT" 100;font-size:33px;line-height:1.1;margin-bottom:10px}
.foot{height:150px;background:${C.terra};color:${C.surface};display:flex;align-items:center;gap:22px;padding:0 56px}
.foot svg{width:88px;height:88px;flex:none}
.brand{font-family:Fraunces,serif;font-weight:700;font-variation-settings:"opsz" 48,"SOFT" 100;font-size:42px;line-height:1}
.url{margin-left:auto;text-align:right;font-weight:800;font-size:27px;line-height:1.25}
.url b{display:block;font-size:34px}
/* checklist */
.cols{display:grid;grid-template-columns:1fr 1fr;gap:20px;flex:1;min-height:0}
.col{display:flex;flex-direction:column;gap:20px}
.col .panel{flex:1}
.ck{list-style:none;padding:0}
.ck li{display:flex;align-items:center;gap:14px;font-size:29px;line-height:1.22;font-weight:600;padding:8px 0}
.box{width:28px;height:28px;border:3.5px solid var(--acc);border-radius:7px;flex:none;background:${C.surface}}
/* schedule */
.row{display:grid;grid-template-columns:200px 1fr;gap:20px;align-items:stretch;flex:1;min-height:0}
.age{border-radius:20px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;font-family:Fraunces,serif;font-weight:700;font-variation-settings:"opsz" 48,"SOFT" 100;font-size:40px;line-height:1}
.age small{font-family:Nunito,sans-serif;font-size:24px;font-weight:800;margin-top:6px}
.row .panel{padding:16px 24px;display:flex;flex-direction:column;justify-content:center}
.pts{list-style:none;padding:0}
.pts li{font-size:28px;line-height:1.28;font-weight:600;padding:3px 0 3px 26px;position:relative}
.pts li::before{content:"";position:absolute;left:0;top:13px;width:12px;height:12px;border-radius:50%;background:var(--acc)}
.pts b{font-weight:900}
/* safelist */
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px;flex:1;min-height:0}
.two .panel{display:flex;flex-direction:column}
.it{list-style:none;padding:0}
.it li{display:flex;gap:14px;align-items:flex-start;font-size:29px;line-height:1.2;font-weight:700;padding:10px 0}
.it li svg{width:36px;height:36px;flex:none;margin-top:-2px}
.it li span small{display:block;font-size:21px;font-weight:600;color:${C.muted};margin-top:2px}
.wide-panel .it{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4px 18px}
.note{font-size:25px;line-height:1.3;font-weight:700;color:${C.ink};text-align:center;padding:0 10px}
/* recipe */
.chips{display:flex;gap:14px;flex-wrap:wrap}
.chip{background:${C.card};border:2px solid ${C.line};border-radius:999px;padding:10px 22px;font-size:25px;font-weight:800}
.chip b{color:${C.brown}}
.ing{list-style:none;padding:0}
.ing li{display:flex;gap:16px;align-items:center;font-size:31px;line-height:1.25;font-weight:700;padding:8px 0}
.ing li i{font-style:normal;flex:none;width:46px;height:46px;border-radius:50%;background:${C.honey};display:flex;align-items:center;justify-content:center;font-family:Fraunces,serif;font-weight:700;font-size:26px}
.steps{list-style:none;padding:0;counter-reset:s}
.steps li{counter-increment:s;position:relative;padding:11px 0 11px 58px;font-size:29px;line-height:1.28;font-weight:600}
.steps li::before{content:counter(s);position:absolute;left:0;top:6px;width:40px;height:40px;border-radius:50%;background:${C.brown};color:${C.surface};font-weight:900;font-size:23px;display:flex;align-items:center;justify-content:center}
.steps b{font-weight:900}
/* names */
.ng{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px 18px;list-style:none;padding:0}
.ng li{font-size:30px;font-weight:700;line-height:1.3;padding:5px 0 5px 30px;position:relative}
.ng li::before{content:"";position:absolute;left:4px;top:19px;width:12px;height:12px;border-radius:50%;background:var(--acc)}
.names .panel{flex:1;display:flex;flex-direction:column;justify-content:center}
/* tips */
.tips{display:flex;flex-direction:column;gap:16px;flex:1;min-height:0}
.tip{display:grid;grid-template-columns:64px 1fr;gap:20px;align-items:center;flex:1;background:${C.card};border:2px solid ${C.line};border-radius:20px;box-shadow:0 4px 0 ${C.line};padding:14px 24px}
.tip i{font-style:normal;width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:Fraunces,serif;font-weight:700;font-size:30px}
.tip b{display:block;font-family:Fraunces,serif;font-weight:700;font-variation-settings:"opsz" 36,"SOFT" 100;font-size:31px;line-height:1.12}
.tip span{display:block;font-size:25px;line-height:1.28;font-weight:600;color:${C.muted};margin-top:3px}
/* tall-format spacing */
.col .panel,.two .panel{display:flex;flex-direction:column}
.ck,.it{flex:1;display:flex;flex-direction:column;justify-content:space-evenly}
.ck li{font-size:33px;padding:6px 0}
.box{width:32px;height:32px}
.it li{font-size:33px}
.it li svg{width:40px;height:40px}
.it li span small{font-size:23px}
.wide-panel .it{display:grid}
.panel h3{font-size:38px}
.ing li{font-size:34px}
.ing li i{width:54px;height:54px;font-size:28px}
.steps{flex:1;display:flex;flex-direction:column;justify-content:space-evenly}
.steps li{font-size:33px}
.steps li::before{width:46px;height:46px;font-size:26px;top:10px}
.chip{font-size:29px;padding:12px 26px}
.ng li{font-size:34px}
.pts li{font-size:32px;padding:5px 0 5px 28px}
.pts li::before{top:19px}
`;

const head = p => { const c = CAT[p.category];
  return `<div class="head"><span class="pill" style="background:${c.fill};color:${c.text}">${esc(c.label)}</span><div class="art">${ART[p.art||c.art]}</div>
<h1>${title(p.title)}</h1>${p.subtitle?`<p class="sub">${esc(p.subtitle)}</p>`:''}</div>`; };
const foot = p => `<div class="foot">${MARK}<div class="brand">Paw Club</div><div class="url">${esc(p.cta||'Full guide on the blog')}<b>puppycuteness.com</b></div></div>`;

const layouts = {
 names: p => { const c = CAT[p.category];
   return `<div class="body names" style="--acc:${c.accent}">${p.groups.map(g=>`<div class="panel"><h3 style="color:${c.accent}">${esc(g.name)}</h3><ul class="ng">${g.items.map(n=>`<li>${esc(n)}</li>`).join('')}</ul></div>`).join('')}${p.note?`<p class="note">${esc(p.note)}</p>`:''}</div>`; },
 tips: p => { const c = CAT[p.category];
   return `<div class="body"><div class="tips">${p.tips.map((t,i)=>`<div class="tip"><i style="background:${c.fill};color:${c.text}">${p.marks?esc(p.marks[i]):i+1}</i><div><b>${esc(t[0])}</b><span>${esc(t[1])}</span></div></div>`).join('')}</div>${p.note?`<p class="note">${phone(p.note)}</p>`:''}</div>`; },
 checklist: p => { const c = CAT[p.category]; const half = Math.ceil(p.groups.length/2);
   const panel = g => `<div class="panel"><h3 style="color:${c.accent}">${esc(g.name)}</h3><ul class="ck">${g.items.map(i=>`<li><span class="box"></span>${esc(i)}</li>`).join('')}</ul></div>`;
   return `<div class="body" style="--acc:${c.accent}"><div class="cols"><div class="col">${p.groups.slice(0,half).map(panel).join('')}</div><div class="col">${p.groups.slice(half).map(panel).join('')}</div></div></div>`; },
 schedule: p => { const c = CAT[p.category];
   return `<div class="body" style="--acc:${c.accent}">${p.rows.map(r=>`<div class="row"><div class="age" style="background:${c.fill};color:${c.text}">${esc(r.age)}<small>${esc(r.unit||'')}</small></div><div class="panel"><ul class="pts">${r.points.map(x=>`<li>${esc(x).replace(/\*(.+?)\*/g,'<b>$1</b>')}</li>`).join('')}</ul></div></div>`).join('')}${p.note?`<p class="note">${esc(p.note)}</p>`:''}</div>`; },
 recipe: p => `<div class="body"><div class="chips">${p.chips.map(c=>`<span class="chip">${esc(c[0])} <b>${esc(c[1])}</b></span>`).join('')}</div>
<div class="panel"><h3 style="color:${C.brown}">${esc(p.ingTitle||'You need')}</h3><ul class="ing">${p.ingredients.map(i=>`<li><i>${esc(i[0])}</i><span>${esc(i[1])}</span></li>`).join('')}</ul></div>
<div class="panel" style="flex:1;display:flex;flex-direction:column"><h3 style="color:${C.brown}">${esc(p.stepsTitle||'How to make them')}</h3><ol class="steps">${p.steps.map(x=>`<li>${esc(x).replace(/\*(.+?)\*/g,'<b>$1</b>')}</li>`).join('')}</ol></div>${p.note?`<p class="note">${phone(p.note)}</p>`:''}</div>`,
 safelist: p => { const li = (k,i) => `<li>${ICON[k]}<span>${esc(i.name)}${i.tip?`<small>${esc(i.tip)}</small>`:''}</span></li>`;
   return `<div class="body"><div class="two"><div class="panel"><h3 style="color:${C.sageDeep}">${esc(p.safeTitle)}</h3><ul class="it">${p.safe.map(i=>li('yes',i)).join('')}</ul></div><div class="panel"><h3 style="color:${C.terraDeep}">${esc(p.neverTitle)}</h3><ul class="it">${p.never.map(i=>li('no',i)).join('')}</ul></div></div>
<div class="panel wide-panel"><h3 style="color:${C.brown}">${esc(p.carefulTitle)}</h3><ul class="it">${p.careful.map(i=>li('careful',i)).join('')}</ul></div>${p.note?`<p class="note">${phone(p.note)}</p>`:''}</div>`; } };

const page = p => `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body><div class="pin">${head(p)}${layouts[p.layout](p)}${foot(p)}</div></body></html>`;

module.exports = { page, CSS, C };
if (require.main === module) (async () => {
  const [, , input, out = 'out'] = process.argv; const pins = JSON.parse(fs.readFileSync(input, 'utf8'));
  fs.mkdirSync(out, { recursive: true });
  const { chromium } = require('playwright'); const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1000, height: 1900 } });
  for (const p of pins) {
    const html = page(p); fs.writeFileSync(path.join(out, p.file + '.html'), html);
    await pg.setContent(html, { waitUntil: 'load' }); await pg.evaluate(() => document.fonts.ready);
    const over = await pg.evaluate(() => { const b = document.querySelector('.body'); return b.scrollHeight > b.clientHeight + 1 ? b.scrollHeight - b.clientHeight : 0; });
    if (over) console.warn(p.file, 'content overflows by', over, 'px');
    await pg.screenshot({ path: path.join(out, p.file + '.png') }); console.log('rendered', p.file);
  }
  await b.close();
})();
