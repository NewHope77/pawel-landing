  (function(){
    const sec=document.getElementById('rozwiazania'); if(!sec) return;

    // ---- silnik scen: wspólny dla sceny w zakładkach i dla okien szczegółów ----
    // krok k (czasy w data-t, ms): data-s=k pokazuje, data-e=k chowa, data-o=k włącza stan, data-cur~=k przesuwa kursor,
    // data-tap~=k klika, data-fly=k przenosi element na miejsce .data-dst; .sol-cnt[data-at=k] liczy od data-from
    const times=sc=>(sc.dataset.t||'').split(' ').filter(Boolean).map(Number);
    const shown=e=>e.offsetParent!==null&&e.offsetWidth>0;
    function pos(el,sc){let x=0,y=0,e=el; while(e&&e!==sc){x+=e.offsetLeft; y+=e.offsetTop; const p=e.offsetParent; if(p&&p!==sc){x+=p.clientLeft; y+=p.clientTop} e=p} return [x,y]}
    const fmt=(e,v)=>String(v).replace(/\B(?=(\d{3})+(?!\d))/g,e._p);
    function prep(sc){
      if(sc._prep) return; sc._prep=1;
      // impulsy na krawędziach przepływu: kopie aktywnych krawędzi (krok wcześniej niż ich zapalenie)
      sc.querySelectorAll('.sol-ea').forEach(p=>['sol-pg','sol-pz'].forEach(c=>{const q=p.cloneNode(); q.setAttribute('class',c); q.setAttribute('data-s',p.dataset.o-1); q.setAttribute('pathLength',100); q.removeAttribute('data-o'); p.parentNode.appendChild(q)}));
      sc._cnt=[...sc.querySelectorAll('.sol-cnt')];
      sc._cnt.forEach(e=>{const t=e.textContent; e._t=t; e._n=+t.replace(/\D/g,''); e._p=(t.match(/\d(\D)\d{3}/)||[0,' '])[1]});
      sc._cur=sc.querySelector('.sol-cur');
    }
    function count(e){const a=+e.dataset.from||0, b=e._n, t0=performance.now();
      (function k(n){const p=Math.min((n-t0)/1100,1); e.textContent=p<1?fmt(e,Math.round(a+(b-a)*(1-Math.pow(1-p,3)))):e._t;
        if(p<1) e._r=requestAnimationFrame(k); else {e._r=0; e.classList.add('sol-bump')}})(t0)}
    function step(sc,k,still){
      const q=s=>sc.querySelectorAll(s);
      sc.classList.add('sol-s'+k);
      q('[data-s="'+k+'"]').forEach(e=>e.classList.add('sol-in'));
      q('[data-e="'+k+'"]').forEach(e=>e.classList.add('sol-gone'));
      q('[data-o="'+k+'"]').forEach(e=>e.classList.add('sol-on'));
      q('[data-fly="'+k+'"]').forEach(e=>{const d=sc.querySelector('.'+e.dataset.dst); if(!d||!shown(e)) return; const a=pos(e,sc), b=pos(d,sc);
        e.style.setProperty('--fx',(b[0]-a[0])+'px'); e.style.setProperty('--fy',(b[1]-a[1])+'px')});
      if(still) return;
      q('.sol-cnt[data-at="'+k+'"]').forEach(count);
      const c=sc._cur; if(!c) return;
      const t=[...q('[data-cur~="'+k+'"]')].find(shown);
      if(t){const p=pos(t,sc); c.style.setProperty('--x',Math.round(p[0]+t.offsetWidth*.5)+'px'); c.style.setProperty('--y',Math.round(p[1]+t.offsetHeight*.6)+'px'); c.classList.add('sol-on')}
      const tp=[...q('[data-tap~="'+k+'"]')];
      if(tp.some(shown)){tp.forEach(e=>{e.classList.remove('sol-tap'); void e.offsetWidth; e.classList.add('sol-tap')}); c.classList.remove('sol-press'); void c.offsetWidth; c.classList.add('sol-press')}
    }
    function reset(sc){
      sc.classList.add('sol-rs');
      for(let k=1;k<13;k++) sc.classList.remove('sol-s'+k);
      sc.querySelectorAll('.sol-in,.sol-gone,.sol-on,.sol-bump,.sol-tap,.sol-press').forEach(e=>e.classList.remove('sol-in','sol-gone','sol-on','sol-bump','sol-tap','sol-press'));
      sc.querySelectorAll('[data-fly]').forEach(e=>{e.style.removeProperty('--fx'); e.style.removeProperty('--fy')});
      sc._cnt.forEach(e=>{if(e._r){cancelAnimationFrame(e._r); e._r=0} e.textContent=fmt(e,+e.dataset.from||0)});
      if(sc._cur){sc._cur.style.setProperty('--x',Math.round(sc.clientWidth*.78)+'px'); sc._cur.style.setProperty('--y',Math.round(sc.clientHeight*.96)+'px')}
      sc.classList.remove('sol-out'); void sc.offsetWidth; sc.classList.remove('sol-rs');
    }
    function still(sc){prep(sc); sc.classList.add('sol-rs'); const n=times(sc).length; for(let k=1;k<=n;k++) step(sc,k,true)}
    // odtwarzacz jednej sceny: get() = bieżąca scena, loop(sc) = długość pętli w ms (0 = bez pętli), ok() = czy wolno grać
    function player(get,loop,ok){
      const r={T:[],t0:0,done:0};
      r.stop=()=>{r.T.forEach(clearTimeout); r.T=[]; const sc=get(); if(sc&&sc._cnt) sc._cnt.forEach(e=>{if(e._r){cancelAnimationFrame(e._r); e._r=0; e.textContent=e._t}})};
      r.sched=()=>{ // plan pozostałych kroków od chwili t0 (po krótkiej przerwie scena idzie dalej, nie od nowa)
        const sc=get(), ts=times(sc), el=performance.now()-r.t0;
        ts.forEach((t,k)=>{if(k>=r.done) r.T.push(setTimeout(()=>{step(sc,k+1); r.done=k+1},Math.max(0,t-el)))});
        const L=loop(sc); if(L&&ts.length) r.T.push(setTimeout(()=>{sc.classList.add('sol-out'); r.T.push(setTimeout(r.play,450))},Math.max(0,L-450-el)));
      };
      r.play=()=>{r.stop(); const sc=get(); prep(sc); reset(sc); r.done=0; r.t0=performance.now(); if(ok()) r.sched()};
      r.resume=gap=>{if(gap<3000){r.t0+=gap; r.sched()} else r.play()};
      return r;
    }

    // ---- zakładki ----
    const ui=sec.querySelector('.sol-ui'), bar=sec.querySelector('.sol-tabs'), tabs=[...bar.querySelectorAll('[role="tab"]')],
      pans=tabs.map(t=>document.getElementById(t.getAttribute('aria-controls'))), scs=[...sec.querySelectorAll('.sol-screen>.sol-sc')],
      stage=sec.querySelector('.sol-stage'), wide=matchMedia('(min-width:1024px)'), LOOP=9000;
    let cur=0, auto=!RM, vis=false, hid=0;
    const P=player(()=>scs[cur],()=>auto?0:LOOP,()=>vis&&!document.hidden);
    const run=()=>{ui.classList.remove('sol-run'); if(auto&&vis&&!document.hidden){void ui.offsetWidth; ui.classList.add('sol-run')}};

    function pill(i){ // na telefonie aktywna zakładka wjeżdża w widok (tylko w poziomie)
      if(wide.matches) return; const t=tabs[i];
      bar.scrollTo({left:Math.max(0,t.offsetLeft-(bar.clientWidth-t.offsetWidth)/2),behavior:RM?'auto':'smooth'});
    }
    function select(i,user,focus){
      const was=auto, same=i===cur;
      if(user&&auto){auto=false; ui.classList.remove('sol-run'); ui.classList.add('sol-man')}
      if(!same) P.stop();
      cur=i;
      tabs.forEach((t,k)=>{t.setAttribute('aria-selected',k===i?'true':'false'); t.tabIndex=k===i?0:-1});
      pans.forEach((p,k)=>{p.hidden=k!==i});
      if(!same){const p=pans[i]; p.classList.remove('sol-enter'); void p.offsetWidth; p.classList.add('sol-enter')}
      scs.forEach((s,k)=>s.classList.toggle('is-on',k===i));
      if(focus) tabs[i].focus({preventScroll:true});
      pill(i);
      if(!RM&&(!same||was)) P.play();
    }
    tabs.forEach((t,k)=>t.addEventListener('click',()=>select(k,true)));
    bar.addEventListener('keydown',e=>{
      const i=tabs.indexOf(e.target), n=tabs.length; if(i<0) return;
      const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];
      const j=d?(i+d+n)%n:e.key==='Home'?0:e.key==='End'?n-1:-1; if(j<0) return;
      e.preventDefault(); select(j,true,true);
    });
    bar.addEventListener('animationend',e=>{if(e.animationName==='solProg'&&auto) select((cur+1)%tabs.length)});
    const ori=()=>bar.setAttribute('aria-orientation',wide.matches?'vertical':'horizontal'); ori();
    wide.addEventListener&&wide.addEventListener('change',ori);
    // czytasz karty — pasek postępu czeka
    const pn=sec.querySelector('.sol-panels');
    pn.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse') ui.classList.add('sol-hold')});
    pn.addEventListener('pointerleave',()=>ui.classList.remove('sol-hold'));

    if(RM){ui.classList.add('sol-man'); scs.forEach(still)}
    else{
      // sceny i auto-przełączanie działają tylko, gdy scena jest na ekranie i karta przeglądarki jest widoczna
      ui.classList.add('is-off');
      new IntersectionObserver(es=>es.forEach(e=>{const v=e.isIntersecting&&e.intersectionRatio>=.3; if(v===vis) return; vis=v; ui.classList.toggle('is-off',!v); v?P.play():P.stop(); run()}),{threshold:[0,.3]}).observe(stage);
      document.addEventListener('visibilitychange',()=>{
        if(document.hidden){hid=performance.now(); P.stop(); ui.classList.add('is-off'); return}
        if(!vis) return; ui.classList.remove('is-off'); const gap=performance.now()-hid;
        if(gap<3000) P.resume(gap); else {P.play(); run()}
      });
    }

    // ---- okna szczegółów: ta sama scena z treścią danej usługi, w pętli, tylko gdy okno jest otwarte ----
    let D=null, Dsc=null, Dhid=0;
    document.addEventListener('dt:open',e=>{
      if(D){D.stop(); D=null}
      const sc=e.detail.body.querySelector('.sol-dts>.sol-sc'); Dsc=sc; if(!sc) return;
      sc.classList.add('is-on');
      if(RM){still(sc); return}
      D=player(()=>Dsc,s=>{const t=times(s); return t[t.length-1]+2800},()=>!document.hidden);
      requestAnimationFrame(()=>{if(D) D.play()});
    });
    document.addEventListener('dt:close',()=>{if(D){D.stop(); D=null} Dsc=null});
    document.addEventListener('visibilitychange',()=>{if(!D) return; if(document.hidden){Dhid=performance.now(); D.stop()} else D.resume(performance.now()-Dhid)});
  })();
