  // ap-*: scene runner for the mock UIs of zespol / dlaczego / proces / onas (+ their detail windows).
  // .ap-sc[data-t="ms ms …"] gets .ap-run, then .ap-k1…kn at those times, holds, resets and loops.
  const apScene=el=>{
    const T=(el.dataset.t||'').split(' ').filter(Boolean).map(Number), hold=+(el.dataset.hold||3000);
    let tm=[], on=false;
    const clr=()=>{tm.forEach(clearTimeout); tm=[]};
    const reset=()=>{for(let i=1;i<=T.length;i++) el.classList.remove('ap-k'+i)};
    const cycle=()=>{reset(); T.forEach((t,i)=>tm.push(setTimeout(()=>el.classList.add('ap-k'+(i+1)),t))); tm.push(setTimeout(cycle,T[T.length-1]+hold))};
    return {
      start(){ if(on||RM||!T.length) return; on=true; el.classList.add('ap-snap','ap-run'); reset(); void el.offsetWidth; el.classList.remove('ap-snap'); cycle() },
      stop(){ if(!on) return; on=false; clr(); el.classList.add('ap-snap'); el.classList.remove('ap-run'); reset(); void el.offsetWidth; el.classList.remove('ap-snap') }
    };
  };
  const apWatch=els=>{
    if(!els.length||RM) return;
    const m=new Map(els.map(el=>[el,apScene(el)])), vis=new Set();
    const io=new IntersectionObserver(es=>es.forEach(e=>{
      const s=m.get(e.target); e.target.classList.toggle('is-off',!e.isIntersecting);
      if(e.isIntersecting){vis.add(e.target); if(!document.hidden) s.start()} else {vis.delete(e.target); s.stop()}
    }),{threshold:.25});
    els.forEach(el=>io.observe(el));
    document.addEventListener('visibilitychange',()=>m.forEach((s,el)=>{document.hidden?s.stop():(vis.has(el)&&s.start())}));
  };
  // scenes inside the shared detail window run while it is open
  (function(){
    let live=[];
    const stop=()=>{live.forEach(s=>s.stop()); live=[]};
    document.addEventListener('dt:open',e=>{stop(); const b=e.detail&&e.detail.body; if(!b) return; live=[...b.querySelectorAll('.ap-sc')].map(apScene); live.forEach(s=>s.start())});
    document.addEventListener('dt:close',stop);
    document.addEventListener('visibilitychange',()=>{if(document.hidden) live.forEach(s=>s.stop()); else live.forEach(s=>s.start())});
  })();

  // zespół: each specialisation finishes its task ("Gotowe ✓") and moves on to the next one
  (function(){
    const sec=document.getElementById('zespol'); if(!sec) return;
    const cards=[...sec.querySelectorAll('.zs-card')]; if(!cards.length||RM) return;
    const A=cards.map(c=>({box:c.querySelector('.zs-now'),li:[...c.querySelectorAll('.zs-tasks li')],i:0})).filter(a=>a.box&&a.li.length);
    const order=[2,5,0,7,3,6,1,4]; let k=0, tm=[], on=false, vis=false;
    const T=(f,ms)=>tm.push(setTimeout(f,ms));
    function step(){
      const a=A[order[k++%order.length]%A.length]; a.box.classList.add('zs-done');
      T(()=>a.box.classList.add('zs-sw'),1250);
      T(()=>{a.li[a.i].classList.remove('is-cur'); a.i=(a.i+1)%a.li.length; a.li[a.i].classList.add('is-cur'); a.box.classList.remove('zs-done','zs-sw')},1600);
      T(step,1900);
    }
    const start=()=>{if(on)return; on=true; T(step,700)};
    const stop=()=>{on=false; tm.forEach(clearTimeout); tm=[]; A.forEach(a=>a.box.classList.remove('zs-done','zs-sw'))};
    const grid=sec.querySelector('.zs-grid');
    new IntersectionObserver(es=>es.forEach(e=>{vis=e.isIntersecting; grid.classList.toggle('is-off',!vis); vis&&!document.hidden?start():stop()}),{threshold:.12}).observe(grid);
    document.addEventListener('visibilitychange',()=>{document.hidden?stop():(vis&&start())});
  })();
