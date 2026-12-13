{
  // Öffnungsstatus (Platzhalterzeiten, Mo=1 … Fr=5)
  const H={1:[8,18],2:[8,18],3:[8,18],4:[8,20],5:[8,14]};
  const names=['Sonntag','Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag'];
  const now=new Date(),d=now.getDay(),h=now.getHours()+now.getMinutes()/60,t=H[d];
  let open=false,txt;
  if(t&&h>=t[0]&&h<t[1]){open=true;txt='Heute geöffnet bis '+t[1]+' Uhr'}
  else if(t&&h<t[0]){txt='Öffnet heute um '+t[0]+' Uhr'}
  else{let n=1;while(!H[(d+n)%7]&&n<7)n++;const nd=(d+n)%7;txt='Geschlossen · öffnet '+(n===1?'morgen':names[nd])+' um '+H[nd][0]+' Uhr'}
  const root=document.documentElement;
  document.querySelectorAll('#open-status,[data-open-status]').forEach(el=>el.textContent=txt);
  if(open)document.querySelectorAll('.dot').forEach(el=>el.style.background='#3F7D4E');
  root.classList.toggle('closed',!open);
  document.querySelectorAll('[data-if-open]').forEach(el=>el.hidden=!open);
  document.querySelectorAll('[data-if-closed]').forEach(el=>el.hidden=open);
  document.querySelectorAll('.hours tr[data-d="'+(d===0?6:d)+'"]').forEach(r=>r.classList.add('today'));

  // Menüs: schließen bei Link, Escape, Klick außerhalb und wenn der Fokus sie verlässt
  const menus=[...document.querySelectorAll('details.menu,details.mega')];
  menus.forEach(m=>{
    m.addEventListener('click',e=>{if(e.target.closest('a'))m.open=false});
    m.addEventListener('focusout',e=>{if(m.open&&!m.contains(e.relatedTarget))m.open=false});
  });
  document.addEventListener('keydown',e=>{if(e.key==='Escape')menus.forEach(m=>{if(m.open){m.open=false;m.querySelector('summary').focus()}})});
  document.addEventListener('click',e=>menus.forEach(m=>{if(m.open&&!m.contains(e.target))m.open=false}));

  // Jury-Fassung (?jury) und vorgewählter Besuchsgrund (?grund=…)
  const q=new URLSearchParams(location.search);
  if(q.has('jury'))root.classList.add('jury');
  const g=q.get('grund');
  const press=(grp,b)=>grp.forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));
  const gb=[...document.querySelectorAll('[data-grund]')];
  gb.forEach(b=>{b.setAttribute('aria-pressed',b.dataset.grund===g?'true':'false');b.addEventListener('click',()=>press(gb,b))});
  document.querySelectorAll('[data-choice]').forEach(c=>{const bs=[...c.querySelectorAll('button')];bs.forEach(b=>b.addEventListener('click',()=>press(bs,b)))});

  // Lokale Navigation markiert den Abschnitt, in dem man liest
  const links=[...document.querySelectorAll('.localnav a[href^="#"]')];
  const map=new Map(links.map(a=>[a.getAttribute('href').slice(1),a]));
  const secs=[...map.keys()].map(id=>document.getElementById(id)).filter(Boolean);
  var io2=secs.length&&'IntersectionObserver'in window?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.removeAttribute('aria-current'));map.get(e.target.id)?.setAttribute('aria-current','true')}}),{rootMargin:'-40% 0px -55% 0px'}):null;
  if(io2)secs.forEach(s=>io2.observe(s));


  // Ladebild (W7.22): der Zahn taucht auf, einmal pro Sitzung, überspringbar, nie bei reduzierter Bewegung
  const intro=document.querySelector('.zs-intro');
  if(intro){let seen=null;try{seen=sessionStorage.getItem('zs-intro')}catch(e){}
    if(seen||matchMedia('(prefers-reduced-motion: reduce)').matches)intro.remove();
    else{try{sessionStorage.setItem('zs-intro','1')}catch(e){}
      intro.classList.add('run');const ib=intro.querySelector('.intro-mm b'),t0=performance.now(),D=1150;
      const tk=n=>{const q=Math.min(1,(n-t0)/D);ib.textContent=Math.round(20*(1-q*q*(3-2*q)));if(q<1&&intro.isConnected)requestAnimationFrame(tk)};requestAnimationFrame(tk);
      const ht=document.querySelector('.hero-tooth');const flyOK=ht&&getComputedStyle(ht).display!=='none';
      if(flyOK)document.documentElement.classList.add('ht-wait');
      const land=()=>{ // v25: Der Lade-Zahn fliegt an seinen Platz im Hero (FLIP), statt zu verschwinden
        const it=intro.querySelector('.intro-tooth');if(!flyOK||!it){document.documentElement.classList.remove('ht-wait');return}
        const a=it.querySelectorAll('path')[1].getBoundingClientRect(),b=ht.querySelector('.ht-line').getBoundingClientRect();
        const r0=it.getBoundingClientRect();const c=it.cloneNode(true);c.classList.remove('intro-tooth');c.classList.add('intro-fly');it.style.visibility='hidden';c.style.cssText=`position:fixed;left:${it.getBoundingClientRect().left}px;top:${it.getBoundingClientRect().top}px;width:${it.getBoundingClientRect().width}px;margin:0;z-index:201;animation:none;transform-origin:0 0`;
        document.body.appendChild(c);const s=b.width/a.width,dx=b.left-(a.left-it.getBoundingClientRect().left)*s-it.getBoundingClientRect().left,dy=b.top-(a.top-it.getBoundingClientRect().top)*s-it.getBoundingClientRect().top;
        const E='cubic-bezier(.77,0,.175,1)',T=900;
        c.animate([{transform:'none'},{transform:`translate(${dx}px,${dy}px) scale(${s})`}],{duration:T,easing:E,fill:'forwards'});
        c.querySelectorAll('path')[1].animate([{stroke:'#F2EFE8'},{stroke:'#1F1E1C'}],{duration:T,easing:E,fill:'forwards'});
        c.querySelector('.ip').animate([{fill:'#7A3B2E'},{fill:'#8C4A3E'}],{duration:T,easing:E,fill:'forwards'});
        setTimeout(()=>{document.documentElement.classList.remove('ht-wait');document.documentElement.classList.add('ht-landed');c.remove()},T+20)};
      const done=()=>{if(intro.classList.contains('out'))return;intro.classList.add('out');land();setTimeout(()=>intro.remove(),800)};
      setTimeout(done,1550);intro.addEventListener('click',done);['keydown','wheel','touchstart'].forEach(e=>addEventListener(e,done,{once:true,passive:true}))}}
  // v25: ruhiges Scrollen (Lenis) nur mit Maus/Trackpad und ohne reduzierte Bewegung
  if(window.Lenis&&!matchMedia('(prefers-reduced-motion: reduce)').matches&&matchMedia('(pointer:fine)').matches){
    const lenis=new Lenis({lerp:.12,anchors:true,autoRaf:true});window.zsLenis=lenis;}
  // Tiefenfahrt (W7.19c): Farbe und Zustand als Funktion der Scrollposition, in beide Richtungen gleich
  const sec=document.querySelector('.layers');
  if(sec){
    const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
    const gsvg=sec.querySelector('.g-svg');if(gsvg&&'ResizeObserver'in window)new ResizeObserver(e=>gsvg.style.setProperty('--h',e[0].contentRect.height+'px')).observe(sec.querySelector('.tooth'));
    const fig=sec.querySelector('.g-fig'),mm=document.getElementById('g-mm'),bar=sec.querySelector('.g-bar');
    const ls=[...sec.querySelectorAll('.layer')],surf=sec.querySelector('.surface'),rise=sec.querySelector('.rise'),atmo=sec.querySelector('.l-atmo');
    const top=document.querySelector('.top'),gauge=sec.querySelector('.gauge');
    const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
    const lin=v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4;
    const lum=c=>.2126*lin(c[0])+.7152*lin(c[1])+.0722*lin(c[2]);
    const cr=(a,b)=>{const x=lum(a),y=lum(b);return(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
    const INK={dark:[hx('#1E1D1B'),hx('#5C5954')],light:[hx('#F2EFE8'),hx('#E3D9CE')]};
    const ok=(c,k)=>INK[k].every(t=>cr(c,t)>=5.3);
    const inkOf=c=>cr(c,INK.dark[1])>=cr(c,INK.light[1])?'dark':'light';
    const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
    const segs={};
    const seg=(a,b)=>{const key=a+b;if(segs[key])return segs[key];const A=hx(a),B=hx(b),ia=inkOf(A),ib=inkOf(B);let t1=1,t2=0;
      if(ia!==ib){t1=0;for(let t=0;t<=1.0001;t+=.005){if(ok(mix(A,B,t),ia))t1=t;else break}t2=1;for(let t=1;t>=-.0001;t-=.005){if(ok(mix(A,B,t),ib))t2=t;else break}}
      return segs[key]={A,B,ia,ib,t1,t2,side:0}};
    // Lesesicher mischen: über den Helligkeitsbereich, in dem keine Schrift 4,5:1 erreicht, wird gesprungen (mit Hysterese)
    const at=(a,b,t)=>{const s=seg(a,b);if(s.ia===s.ib)return[mix(s.A,s.B,t),s.ia];
      const mid=(s.t1+s.t2)/2;let side=s.side;
      if(t<=Math.min(s.t1,mid))side=0;else if(t>=Math.max(s.t2,mid))side=1;else if(t<mid-.04)side=0;else if(t>mid+.04)side=1;
      s.side=side;return side?[mix(s.A,s.B,Math.max(t,s.t2)),s.ib]:[mix(s.A,s.B,Math.min(t,s.t1)),s.ia]};
    const COL=['#F2EFE8','#E9DEC9','#7A3B2E','#3B302A','#1E1D1B'];
    const RISE=[[0,'#1E1D1B'],[.3,'#3B302A'],[.55,'#6B5D50'],[.72,'#A8998A'],[.86,'#D6CAB5'],[.94,'#E9DEC9'],[1,'#F2EFE8']];
    let off=[],secTop=0,secBot=0,surfTop=1e9,riseTop=1e9,riseH=1,vh=innerHeight,hb=72;
    const measure=()=>{vh=innerHeight;const y=scrollY,b=el=>{const r=el.getBoundingClientRect();return[r.top+y,r.height]};
      off=ls.map(b);const r=b(sec);secTop=r[0];secBot=r[0]+r[1];if(surf)surfTop=b(surf)[0];if(rise){[riseTop,riseH]=b(rise)}hb=top?top.offsetHeight:72;run()};
    const colorAt=c=>{const w=reduce?0:vh*.3;let col=[hx(COL[0]),'dark'];col[1]=inkOf(col[0]);
      for(let i=1;i<off.length;i++){const s=off[i][0];if(c<s-w)return i===1?[hx(COL[0]),'dark']:col;
        if(c<=s+w){const u=w?(c-(s-w))/(2*w):(c<s?0:1),t=u*u*(3-2*u),q=seg(COL[i-1],COL[i]);const lo=Math.min(.34,q.ia!==q.ib?q.t1-.08:.34),hi=Math.max(.66,q.ia!==q.ib?q.t2+.06:.66),m=q.ia!==q.ib?(q.t1+q.t2)/2:.5;return[mix(q.A,q.B,t),q.ia!==q.ib?(t<m?q.ia:q.ib):q.ia,w&&t>lo&&t<hi?i:0,at(COL[i-1],COL[i],t)]}col=[hx(COL[i]),inkOf(hx(COL[i]))]}
      return col};
    const gradAt=p=>{for(let i=1;i<RISE.length;i++)if(p<=RISE[i][0]){const[a0,a]=RISE[i-1],[b0,b]=RISE[i];return at(a,b,(p-a0)/(b0-a0))}return[hx('#F2EFE8'),'dark']};
    const rgb=c=>'rgb('+c.map(Math.round).join(',')+')';
    const f=x=>(Math.round(x*10)/10).toLocaleString('de-DE',{minimumFractionDigits:1,maximumFractionDigits:1});
    const rmm=rise&&rise.querySelector('.rise-mm b');const ghost=sec.querySelector('.l-ghost');let pGi=0,pK=null,pZ='',pBand=false,pR=-1,pN=-1,pRI='',pMZ='';
    let tick=false,last='',inV=false,lastY=scrollY,dir='',seen=new Set(),pBg='',pInk='',pTop='',pTopInk='',pMm='',pV='';
    let hint=null;const hp=fig&&fig.querySelector('.g-hint');
    document.querySelectorAll('[data-layer][data-hint]').forEach(a=>a.addEventListener('click',()=>{if(a.dataset.layer&&a.dataset.hint)hint={k:a.dataset.layer,t:a.dataset.hint}}));
    const showHint=k=>{if(!hint||hint.k!==k||!fig)return;hp.textContent=hint.t;fig.dataset.hint=k;fig.classList.add('hinted');hint=null;const h=document.getElementById('t-'+k);if(h){h.setAttribute('tabindex','-1');h.focus({preventScroll:true})}};
    const set=k=>{if(k===last)return;if(last&&last!=='surface'){seen.add(last);sec.dataset.seen=[...seen].join(' ')}last=k;
      if(fig&&fig.dataset.hint&&fig.dataset.hint!==k){fig.classList.remove('hinted');delete fig.dataset.hint;hp.textContent=''}
      sec.dataset.active=k;if(k)setTimeout(()=>showHint(k),450)};
    const setTop=(bg,ink)=>{if(!top)return;if(bg!==pTop){top.style.backgroundColor=bg;pTop=bg}if(ink!==pTopInk){if(ink)top.dataset.ink=ink;else delete top.dataset.ink;pTopInk=ink}};
    const run=()=>{tick=false;const y=scrollY;
      if(y-lastY>24){dir='down';lastY=y}else if(lastY-y>24){dir='up';lastY=y}
      if(dir&&sec.dataset.dir!==dir)sec.dataset.dir=dir;
      if(!(y+vh>secTop&&y<secBot)){if(inV){inV=false;setTop('','');set('')}return}
      inV=true;const c=y+vh*.5;
      const ca=colorAt(c),[col,ink]=ca,bg=rgb(col),band=!!ca[2],bi=ca[2]||0,safe=ca[3]||ca;if(band!==pBand){if(band)sec.dataset.band='';else delete sec.dataset.band;pBand=band}if(bi&&bi!==pGi){pGi=bi;const nm=document.querySelector('#'+ls[bi].id+' .lname');if(ghost&&nm)ghost.textContent=nm.textContent}
      if(bg!==pBg){atmo.style.backgroundColor=bg;if(gauge)gauge.style.backgroundColor=bg;pBg=bg}
      if(ink!==pInk){sec.dataset.ink=ink;pInk=ink}
      const hy=y+hb;
      if(hy<secTop||hy>=riseTop+riseH)setTop('','');
      else if(hy>=riseTop){const[tc,tk]=gradAt((hy-riseTop)/riseH);setTop(rgb(tc),tk)}
      else setTop(rgb(safe[0]),safe[1]);
      let i=-1;for(let j=0;j<off.length;j++)if(c>=off[j][0])i=j;
      let k,txt,v,pr;
      if(c>=surfTop){k='surface';txt='über 20';v=20;pr=100}
      else if(i<0){k='';txt='0,0';v=0;pr=0}
      else{const L=ls[i],p=Math.min(1,Math.max(0,(c-off[i][0])/off[i][1])),a=+L.dataset.from,b=+L.dataset.to;k=L.id.slice(2);v=Math.min(20,a+(b-a)*p);txt=k==='kiefer'?'über 20':String(Math.round(v));pr=(i+p)/ls.length*100}
      if(txt!==pMm){mm.textContent=txt;pMm=txt}if(k!==pK){pK=k;const nm=k&&k!=='surface'?document.querySelector('#t-'+k+' .lname'):null;mm.parentElement.dataset.k=nm?' · '+nm.textContent:''}
      const vs=v.toFixed(2)+'|'+pr.toFixed(1);if(vs!==pV){gsvg&&gsvg.style.setProperty('--mm',v.toFixed(2));bar&&bar.style.setProperty('--p',pr.toFixed(1)+'%');pV=vs}
      // Kamerafahrt: je Schicht eine Station, dazwischen fließend, an die Scrollposition gekoppelt
      if(gsvg&&!reduce){const Z=[1,1.05,1.12,1.02,.96],w=vh*.3;let z=Z[0];for(let n=1;n<off.length;n++){const s=off[n][0];if(c>=s+w)z=Z[n];else if(c>s-w){const u=(c-(s-w))/(2*w),e=u*u*(3-2*u);z=Z[n-1]+(Z[n]-Z[n-1])*e;break}else break}
        if(c>=surfTop)z=Z[4];const zs=z.toFixed(3);if(zs!==pZ){gsvg.style.setProperty('--z',zs);pZ=zs}}
      set(k);
      if(rise){const p=Math.min(1,Math.max(0,(y-riseTop)/Math.max(1,riseH-vh))),fc=(y+vh*.3-riseTop)/riseH,mz=fc>.5&&fc<.76?'mid':fc<=.5?'light':'dark';if(mz!==pMZ){rise.dataset.mz=mz;pMZ=mz}
        if(p!==pR){pR=p;const n=f(20*(1-p));if(n!==pN){rmm.textContent=n;pN=n}
          rise.style.setProperty('--rp',p.toFixed(3));const ik=(y+vh*.5-riseTop)/riseH>.55?'dark':'light';if(ik!==pRI){rise.dataset.ink=ik;pRI=ik}}}};
    addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(run)}},{passive:true});
    addEventListener('resize',measure);addEventListener('pageshow',measure);addEventListener('hashchange',()=>requestAnimationFrame(run));
    if('ResizeObserver'in window)new ResizeObserver(()=>measure()).observe(sec);
    document.fonts&&document.fonts.ready.then(measure);
    sec.dataset.active='';measure();
  }
}
