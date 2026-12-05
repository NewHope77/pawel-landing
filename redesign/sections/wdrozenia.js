  // wdrożenia: każda scena (i schemat w oknie szczegółów) przechodzi przez kroki .cs-k1…, tylko gdy jest na ekranie i karta przeglądarki jest widoczna
  (function(){
    const sec=document.getElementById('wdrozenia'); if(!sec||RM) return;   // RM: CSS pokazuje stan końcowy
    // one stepper: el gets cumulative .cs-k1…cs-kn; tl[0] = pause before step 1, last number = how long the result is held before the loop restarts
    function stepper(el,tl){
      const n=tl.length-1; let k=0, t=0, on=false, vis=false, due=0, left=250;   // first run starts almost at once
      const set=m=>{for(let i=1;i<=n;i++) el.classList.toggle('cs-k'+i,i<=m)};
      const wait=ms=>{due=performance.now()+ms; t=setTimeout(tick,ms)};
      const tick=()=>{if(k<n){k++; set(k)} else {k=0; set(0)} wait(tl[k])};
      // a short trip off screen resumes the same step with the time it still had, instead of starting the delay again
      const start=()=>{if(on) return; on=true; el.classList.remove('is-off'); wait(Math.max(60,left))};
      const stop=()=>{if(on){left=due-performance.now(); clearTimeout(t)} on=false; el.classList.add('is-off')};
      return {sync(){vis&&!document.hidden?start():stop()}, see(v){vis=v; this.sync()}, stop};
    }
    // card scenes
    const TL={s1:[700,1300,1300,1200,3600], s2:[600,900,1700,900,1000,3600], s3:[600,900,800,800,1300,1100,1000,3400],
              s4:[600,700,900,1000,700,900,1000,700,900,3400], s5:[900,1700,1600,1400,1700,3000], s6:[700,1300,1600,1500,3400]};
    const ctl=new Map();
    sec.querySelectorAll('.cs-scene[data-cs]').forEach(sc=>{
      const tl=TL[sc.dataset.cs]; if(!tl) return;
      sc.classList.add('cs-live','is-off'); ctl.set(sc,stepper(sc,tl));
    });
    const io=new IntersectionObserver(es=>es.forEach(e=>{const c=ctl.get(e.target); if(c) c.see(e.isIntersecting)}),{threshold:.2});
    ctl.forEach((c,sc)=>io.observe(sc));
    // detail window: the flow diagram runs only while its window is open and the diagram is in view
    let dlg=null;
    const kill=()=>{if(!dlg) return; dlg.c.stop(); dlg.io.disconnect(); dlg=null};
    document.addEventListener('dt:open',e=>{
      kill();
      const st=e.detail&&e.detail.body&&e.detail.body.querySelector('.cs-dstage[data-cx]'); if(!st) return;
      const n=+st.dataset.cx||5, c=stepper(st,[500,...Array(n-1).fill(1700),4200]);
      st.classList.add('cs-dlive','is-off');
      const dio=new IntersectionObserver(es=>c.see(es[es.length-1].isIntersecting),{threshold:.15});
      dio.observe(st); dlg={c,io:dio};
    });
    document.addEventListener('dt:close',kill);
    document.addEventListener('visibilitychange',()=>{ctl.forEach(c=>c.sync()); if(dlg) dlg.c.sync()});
  })();
