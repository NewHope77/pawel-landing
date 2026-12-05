  // Strony i SEO: sceny w oknach szczegółów (kroki = klasy .on, kursor jedzie do [data-click])
  (function(){
    const sec=document.getElementById('uslugi'); if(!sec) return;
    const po=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('is-off',!e.isIntersecting)),{rootMargin:'120px'});
    sec.querySelectorAll('.ws-gar').forEach(el=>po.observe(el));
    function scene(sc){
      const N=+sc.dataset.steps||1, ms=+sc.dataset.ms||1150, hold=+sc.dataset.hold||3800;
      const els=[...sc.querySelectorAll('[data-on]')], hits=[...sc.querySelectorAll('[data-click]')], cur=sc.querySelector('.ws-cur');
      let s=0, t=0, alive=true;
      const park=()=>{ if(!cur) return; cur.style.transition='none'; cur.style.transform='translate('+Math.round(sc.offsetWidth*.62)+'px,'+Math.round(sc.offsetHeight*.86)+'px)'; void cur.offsetWidth; cur.style.transition='' };
      function set(n){
        s=n;
        els.forEach(e=>{const a=+e.dataset.on, b=e.dataset.off?+e.dataset.off:1e9; e.classList.toggle('on',s>=a&&s<b)});
        const h=hits.find(e=>+e.dataset.click===s);
        if(h&&cur&&h.offsetParent!==null){
          const r=sc.getBoundingClientRect(), q=h.getBoundingClientRect(), k=(r.width/sc.offsetWidth)||1;
          cur.style.transform='translate('+Math.round((q.left-r.left+q.width*.55)/k)+'px,'+Math.round((q.top-r.top+q.height*.6)/k)+'px)';
          cur.classList.remove('tap'); void cur.offsetWidth; cur.classList.add('tap');
        }
      }
      function tick(){
        if(!alive) return;
        if(document.hidden){ t=setTimeout(tick,700); return }
        if(s<N){ set(s+1); t=setTimeout(tick,s===N?hold:ms); return }
        sc.classList.add('ws-fade');
        t=setTimeout(()=>{ if(!alive) return; set(0); park(); sc.classList.remove('ws-fade'); t=setTimeout(tick,900) },500);
      }
      set(0); park();
      if(RM){ set(N); return {stop(){}} }
      t=setTimeout(tick,700);
      return {stop(){ alive=false; clearTimeout(t) }};
    }
    let live=[];
    document.addEventListener('dt:open',e=>{ live.forEach(x=>x.stop()); live=[...e.detail.body.querySelectorAll('.ws-sc')].map(scene) });
    document.addEventListener('dt:close',()=>{ live.forEach(x=>x.stop()); live=[] });
  })();
