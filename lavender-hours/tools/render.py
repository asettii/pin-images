import asyncio, html, sys, re
sys.path.insert(0, '/home/claude/lh/w3')
from data import P
from playwright.async_api import async_playwright

F = 'file:///home/claude/lh/node_modules/@fontsource'
CSS = f"""
@font-face{{font-family:DMS;src:url({F}/dm-serif-display/files/dm-serif-display-latin-400-normal.woff2)}}
@font-face{{font-family:DMS;font-style:italic;src:url({F}/dm-serif-display/files/dm-serif-display-latin-400-italic.woff2)}}
@font-face{{font-family:Out;font-weight:400;src:url({F}/outfit/files/outfit-latin-400-normal.woff2)}}
@font-face{{font-family:Out;font-weight:500;src:url({F}/outfit/files/outfit-latin-500-normal.woff2)}}
@font-face{{font-family:Out;font-weight:600;src:url({F}/outfit/files/outfit-latin-600-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1000px;height:1500px}}
.pin{{width:1000px;height:1500px;position:relative;overflow:hidden;font-family:Out;color:#3B2547;display:flex;flex-direction:column;padding:96px 80px 72px}}
.pin>*{{position:relative;z-index:1}} .blob{{position:absolute!important;z-index:0!important;border-radius:50%}}
.kk{{font-weight:600;font-size:25px;letter-spacing:6px;text-transform:uppercase;display:flex;align-items:center;gap:16px}}
.kk:before{{content:"";width:16px;height:16px;border-radius:50%;background:#F2B8C6}}
h1{{font-family:DMS;font-weight:400;font-size:96px;line-height:1.02;margin-top:26px;letter-spacing:-1px}}
.card{{background:#FBF8F4;border-radius:36px;padding:38px 46px;margin-top:48px;flex:1;display:flex;flex-direction:column;justify-content:center}}
.li{{display:flex;gap:22px;align-items:baseline;padding:16px 0;border-bottom:2px dashed #E6DDF0;font-size:36px;line-height:1.25}}
.li:last-child{{border:none}}
.li b{{font-family:DMS;font-weight:400;color:#A77DC2;min-width:50px;font-size:40px}}
.sm .li{{font-size:31px;padding:12px 0}} .sm .li b{{font-size:34px}} .xs .li{{font-size:28px;padding:9px 0}} .xs .li b{{font-size:30px}}
.two{{display:grid;grid-template-columns:1fr 1fr;column-gap:34px}} .two .li{{font-size:31px;padding:20px 0;white-space:nowrap}} .two .li b{{font-size:31px;min-width:40px}}
.ck{{display:flex;gap:24px;align-items:center;padding:17px 0;font-size:36px}}
.box{{width:40px;height:40px;border:3.5px solid #3B2547;border-radius:50%;flex:0 0 40px}}
.foot{{margin-top:34px;display:flex;justify-content:space-between;align-items:center;font-size:25px;font-weight:500;letter-spacing:1px}}
.foot .b{{font-family:DMS;font-size:34px;letter-spacing:0}}
.q{{font-family:DMS;font-size:116px;line-height:1.05;margin:auto 0}}
.words{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;margin-top:56px;flex:1}}
.words div{{border-radius:28px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:DMS;padding:12px;line-height:1.1}}
.sw{{display:grid;grid-template-columns:1fr 50px 1fr;align-items:center;padding:23px 0;border-bottom:2px dashed #E6DDF0;font-size:34px;line-height:1.2}}
.sw:last-child{{border:none}} .sw .o{{color:#8C7699;text-decoration:line-through;text-decoration-color:#F2B8C6;text-decoration-thickness:3px}} .sw .a{{color:#A77DC2;font-size:34px;text-align:center}} .sw .n{{font-weight:500}}
.tr{{display:grid;align-items:center}}
.tr .d{{font-weight:600;text-align:center;color:#A77DC2}} .tr .h{{font-weight:500}}
.tr .c{{border:3px solid #3B2547;border-radius:50%;margin:auto}}
.ch{{display:grid;gap:12px;flex:1;margin-top:44px}}
.ch div{{background:#FBF8F4;border-radius:20px;padding:12px 12px;display:flex;flex-direction:column;justify-content:flex-start;font-size:22px;line-height:1.15;font-weight:500}}
.ch div b{{font-family:DMS;font-weight:400;font-size:30px;color:#A77DC2;margin-bottom:4px}}
.hl .li{{font-size:35px;line-height:1.3}}
mark{{background:linear-gradient(transparent 38%,#F2B8C6 38%,#F2B8C6 88%,transparent 88%);color:inherit;padding:0 4px}}
mark.l{{background:linear-gradient(transparent 38%,#D7C6E8 38%,#D7C6E8 88%,transparent 88%)}}
.mm{{position:relative;flex:1;margin-top:40px}}
.mm .ctr{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:290px;height:290px;border-radius:50%;background:#3B2547;color:#FBF8F4;display:flex;align-items:center;justify-content:center;text-align:center;font-family:DMS;font-size:52px;line-height:1.05;padding:30px}}
.mm .br{{position:absolute;width:330px;transform:translate(-50%,-50%);background:#FBF8F4;border-radius:26px;padding:22px 24px;text-align:center;font-size:30px;line-height:1.2;font-weight:500}}
.mm .br small{{display:block;font-weight:400;font-size:23px;color:#7A6488;margin-top:6px}}
.mm svg{{position:absolute;left:0;top:0}}
.pr{{flex:1;display:flex;flex-direction:column;margin-top:40px}}
.pr .num{{font-family:DMS;font-size:150px;color:#A77DC2;line-height:1}}
.pr .qq{{font-family:DMS;font-size:78px;line-height:1.08;margin-top:18px}}
.pr .lines{{margin-top:auto;background:#FBF8F4;border-radius:32px;padding:40px 46px 20px}}
.pr .lines div{{border-bottom:2.5px solid #D7C6E8;height:66px}}
"""
e = html.escape


def foot(c='#3B2547'):
    return f'<div class="foot" style="color:{c}"><span class="b">Lavender Hours</span><span>Save for later</span></div>'


def head(p, extra=''):
    return f'<div class="kk">{e(p["kicker"])}</div><h1 style="{extra}">{e(p["head"])}</h1>'


def mark(t):
    t = e(t)
    return re.sub(r'\[\[(.+?)\]\]', r'<mark>\1</mark>', re.sub(r'\{\{(.+?)\}\}', r'<mark class="l">\1</mark>', t))


def body(p):
    k = p['kind']
    hs = f'font-size:{p["hsize"]}px' if p.get('hsize') else ''
    if k == 'list':
        if p.get('cols') == 2:
            h = (len(p['items']) + 1) // 2
            col = lambda a, o: ''.join(f'<div class="li"><b>{i+1+o:02d}</b>{e(t)}</div>' for i, t in enumerate(a))
            inner = f'<div class="two"><div>{col(p["items"][:h],0)}</div><div>{col(p["items"][h:],h)}</div></div>'
        else:
            cls = 'xs' if len(p['items']) > 12 else 'sm' if len(p['items']) > 10 else ''
            inner = f'<div class="{cls}">' + ''.join(f'<div class="li"><b>{i+1:02d}</b>{e(t)}</div>' for i, t in enumerate(p['items'])) + '</div>'
        return '#E6DDF0', f'<div class="blob" style="width:560px;height:560px;background:#D7C6E8;right:-220px;top:-240px"></div>{head(p,hs)}<div class="card">{inner}</div>{foot()}'
    if k == 'highlight':
        inner = '<div class="hl">' + ''.join(f'<div class="li"><b>{i+1:02d}</b><span>{mark(t)}</span></div>' for i, t in enumerate(p['items'])) + '</div>'
        return '#FBF8F4', f'<div class="blob" style="width:520px;height:520px;background:#E6DDF0;right:-200px;top:-220px"></div>{head(p,hs)}<div class="card" style="background:#F4EEF8">{inner}</div>{foot()}'
    if k == 'check':
        inner = ''.join(f'<div class="ck"><div class="box"></div>{e(t)}</div>' for t in p['items'])
        bg, card, blob = ('#F7E3E8', '#FFFAF9', '#F2B8C6') if p.get('alt_bg') else ('#FBF8F4', '#EFE7F6', '#E6DDF0')
        return bg, f'<div class="blob" style="width:520px;height:520px;background:{blob};right:-200px;top:-220px"></div>{head(p,hs)}<div class="card" style="background:{card}">{inner}</div>{foot()}'
    if k == 'quote':
        fs = p.get('qsize', 116)
        return '#3B2547', f'<div class="blob" style="width:760px;height:760px;background:#4C3259;right:-280px;bottom:-240px"></div><div class="kk" style="color:#E6DDF0">{e(p["kicker"])}</div><div class="q" style="color:#FBF8F4;font-size:{fs}px">{e(p["head"])}</div>{foot("#E6DDF0")}'
    if k == 'words':
        cols = [('#E6DDF0', '#3B2547'), ('#3B2547', '#FBF8F4'), ('#F2B8C6', '#3B2547')]
        mx = max(len(w) for w in p['items'])
        fs = 56 if mx <= 9 else 44 if mx <= 13 else 38
        t = ''.join(f'<div style="background:{cols[i%3][0]};color:{cols[i%3][1]};font-size:{fs}px">{e(w)}</div>' for i, w in enumerate(p['items']))
        return '#FBF8F4', f'{head(p,hs)}<div class="words">{t}</div>{foot()}'
    if k == 'swap':
        inner = ''.join(f'<div class="sw"><span class="o">{e(a)}</span><span class="a">→</span><span class="n">{e(b)}</span></div>' for a, b in p['items'])
        return '#E6DDF0', f'<div class="blob" style="width:560px;height:560px;background:#D7C6E8;right:-220px;top:-240px"></div>{head(p,hs)}<div class="card">{inner}</div>{foot()}'
    if k == 'tracker31':
        def block(a, b):
            n = b - a + 1
            cols = f'grid-template-columns:210px repeat({n},1fr);row-gap:14px'
            d = ''.join(f'<div class="d" style="font-size:19px">{x}</div>' for x in range(a, b + 1))
            rows = ''.join(f'<div class="h" style="font-size:25px">{e(h)}</div>' + '<div class="c" style="width:27px;height:27px;border-width:2.5px"></div>' * n for h in p['items'])
            return f'<div class="tr" style="{cols}"><div style="font-family:DMS;font-size:30px;color:#A77DC2">Days {a}–{b}</div>{d}{rows}</div>'
        note = p.get('note', 'Fill one circle at a time')
        return '#FBF8F4', f'<div class="blob" style="width:520px;height:520px;background:#E6DDF0;right:-200px;top:-220px"></div>{head(p,hs)}<div class="card" style="background:#EFE7F6;padding:34px 30px;gap:34px">{block(1,16)}{block(17,31)}<div style="font-size:27px;color:#7A6488">{e(note)}</div></div>{foot()}'
    if k == 'tracker':
        n = 7
        days = [str(i + 1) for i in range(31)] if n == 31 else list('MTWTFSS')
        lab, cs, fsd, fsh, gap = (230, 17, 15, 27, 22) if n == 31 else (290, 50, 30, 34, 34)
        cols = f'grid-template-columns:{lab}px repeat({n},1fr);row-gap:{gap}px'
        d = ''.join(f'<div class="d" style="font-size:{fsd}px">{x}</div>' for x in days)
        rows = ''.join(f'<div class="h" style="font-size:{fsh}px">{e(h)}</div>' + f'<div class="c" style="width:{cs}px;height:{cs}px;border-width:{2 if n==31 else 3.5}px"></div>' * n for h in p['items'])
        note = p.get('note', 'Fill one circle at a time')
        return '#FBF8F4', f'<div class="blob" style="width:520px;height:520px;background:#E6DDF0;right:-200px;top:-220px"></div>{head(p,hs)}<div class="card" style="background:#EFE7F6;padding:38px 34px"><div class="tr" style="{cols}"><div></div>{d}{rows}</div><div style="margin-top:44px;font-size:29px;color:#7A6488">{e(note)}</div></div>{foot()}'
    if k == 'challenge':
        n = len(p['items'])
        c = 3 if n <= 12 else 5
        r = (n + c - 1) // c
        fs = 30 if n <= 12 else 21
        lab = p.get('labels') or [f'Day {i+1}' for i in range(n)]
        cells = ''.join(f'<div style="font-size:{fs}px"><b style="font-size:{fs+8}px">{e(lab[i])}</b>{e(t)}</div>' for i, t in enumerate(p['items']))
        return '#E6DDF0', f'<div class="blob" style="width:560px;height:560px;background:#D7C6E8;right:-220px;top:-240px"></div>{head(p,hs)}<div class="ch" style="grid-template-columns:repeat({c},1fr);grid-template-rows:repeat({r},1fr)">{cells}</div>{foot()}'
    if k == 'mindmap':
        br = p['items']
        import math
        W, H = 840, 900
        cx, cy = W / 2, H / 2
        n = len(br)
        pos = []
        for i in range(n):
            a = -math.pi / 2 + i * 2 * math.pi / n
            pos.append((cx + 300 * math.cos(a), cy + 330 * math.sin(a)))
        lines = ''.join(f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="#C9A7D9" stroke-width="4" stroke-dasharray="10 10"/>' for x, y in pos)
        boxes = ''.join(f'<div class="br" style="left:{x:.0f}px;top:{y:.0f}px">{e(b[0])}' + (f'<small>{e(b[1])}</small>' if len(b) > 1 and b[1] else '') + '</div>' for (x, y), b in zip(pos, br))
        return '#E6DDF0', f'{head(p,hs)}<div class="mm" style="width:{W}px;height:{H}px;flex:none"><svg width="{W}" height="{H}">{lines}</svg><div class="ctr">{e(p["center"])}</div>{boxes}</div>{foot()}'
    if k == 'prompt':
        lines = '<div></div>' * 6
        return '#E6DDF0', f'<div class="blob" style="width:560px;height:560px;background:#D7C6E8;right:-220px;top:-240px"></div><div class="kk">{e(p["kicker"])}</div><div class="pr"><div class="num">#{p["num"]}</div><div class="qq" style="font-size:{p.get('psize',78)}px">{e(p["head"])}</div><div class="lines">{lines}</div></div>{foot()}'
    raise ValueError(k)


async def main(only=None):
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={'width': 1000, 'height': 1500})
        for i, p in enumerate(P):
            p['file'] = f'lh-w3-{i+1:02d}-{p["slug"]}.png'
            if only and (i + 1) not in only:
                continue
            bg, inner = body(p)
            open('/home/claude/lh/w3/tmp.html', 'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="pin" style="background:{bg}">{inner}</div></body></html>')
            await pg.goto('file:///home/claude/lh/w3/tmp.html')
            await pg.wait_for_timeout(300)
            # overflow check
            ov = await pg.evaluate("()=>{const p=document.querySelector('.pin');const f=document.querySelector('.foot');return f.getBoundingClientRect().bottom>1500-40}")
            if ov:
                print('OVERFLOW', i + 1, p['slug'])
            await pg.screenshot(path='/home/claude/lh/w3/pins/' + p['file'])
        await b.close()

if __name__ == '__main__':
    only = set(int(x) for x in sys.argv[1:]) or None
    asyncio.run(main(only))
    for p in P:
        k = p['kw']
        assert p['title'].lower().startswith(k), ('title', p['slug'])
        assert p['desc'].lower().startswith(k), ('desc', p['slug'])
        assert k in p['alt'].lower(), ('alt', p['slug'])
        assert len(p['title']) <= 100 and len(p['desc']) <= 500, p['slug']
    print('ok', len(P))
