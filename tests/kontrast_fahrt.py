import asyncio,json
from playwright.async_api import async_playwright
U="file:///home/claude/website/v5/index.html";O="/home/claude/website/w719/c/"
import os;os.makedirs(O,exist_ok=True)
JS="""()=>{const L=c=>{const m=c.match(/\\d+(\\.\\d+)?/g).map(Number);const f=v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4;return .2126*f(m[0])+.7152*f(m[1])+.0722*f(m[2])};
const cr=(a,b)=>{const x=L(a),y=L(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const s=document.querySelector('.layers'),a=document.querySelector('.l-atmo'),bg=getComputedStyle(a).backgroundColor;
let worst=99;s.querySelectorAll('.ltext,.lfact span,.depth,.lexit a,.surf-text p').forEach(e=>{const r=e.getBoundingClientRect();if(r.bottom<80||r.top>innerHeight||!r.height)return;let o=1,n=e;while(n&&n.nodeType===1){o*=+getComputedStyle(n).opacity;n=n.parentElement}if(o<.5)return;worst=Math.min(worst,cr(getComputedStyle(e).color,bg))});
const t=document.querySelector('.top');return {y:scrollY,bg,ink:s.dataset.ink,act:s.dataset.active,dir:s.dataset.dir,seen:s.dataset.seen,worst:Math.round(worst*100)/100,top:getComputedStyle(t).backgroundColor,topc:getComputedStyle(t).color,anims:document.getAnimations().filter(x=>x.animationName&&x.animationName.startsWith('z-')).map(x=>x.animationName)}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for vp,tag in [({"width":1440,"height":900},"d"),({"width":390,"height":844},"m")]:
      ctx=await b.new_context(viewport=vp,is_mobile=tag=="m",has_touch=tag=="m");pg=await ctx.new_page()
      errs=[];pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:m.type=="error" and errs.append(m.text))
      await pg.goto(U);await pg.wait_for_timeout(800)
      H=await pg.evaluate("document.documentElement.scrollHeight");st=await pg.evaluate("document.querySelector('.layers').offsetTop");en=await pg.evaluate("(()=>{const r=document.querySelector('#oberflaeche');return r.offsetTop+r.offsetHeight+document.querySelector('.layers').offsetTop})()")
      res=[];worst=99;fails=[]
      for direction in ['down','up']:
        rng=range(st-900,en+200,40) if direction=='down' else range(en+200,st-900,-40)
        for y in rng:
          await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(30)
          r=await pg.evaluate(JS);r['d']=direction;res.append(r)
          if r['worst']<4.5:fails.append((direction,y,r['worst'],r['bg'],r['ink']))
          worst=min(worst,r['worst'])
      ups=[r for r in res if r['d']=='up' and r['anims']]
      print(tag,'worst',worst,'fails',len(fails),fails[:5],'up-anims',set(sum([r['anims'] for r in ups],[])),'errs',errs[:3],'overflow',await pg.evaluate("document.documentElement.scrollWidth>innerWidth"))
      json.dump(res,open(O+f'scan_{tag}.json','w'))
      # Bilder Kiefer->Auftauchen
      ko=await pg.evaluate("document.getElementById('s-kiefer').getBoundingClientRect().top+scrollY")
      for n,dy in enumerate([200,600,1000,1400,1800,2200]):
        await pg.evaluate(f"scrollTo(0,{ko+dy})");await pg.wait_for_timeout(250)
        await pg.screenshot(path=O+f"rise_{tag}_{n}.png")
      await ctx.close()
    await b.close()
asyncio.run(main())
