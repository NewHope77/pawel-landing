  // integracje: ściana aplikacji (filtr kategorii z animacją FLIP) ; każdy kafelek prowadzi na stronę aplikacji
  (function(){
    const sec=document.getElementById('integracje'); if(!sec) return;
    const wallw=sec.querySelector('.int-wallw'), wall=sec.querySelector('.int-wall'), cells=[...wall.children],
      chips=[...sec.querySelectorAll('.int-chip')], rail=sec.querySelector('.int-chips'),
      EASE='cubic-bezier(.19,1,.22,1)', phone=matchMedia('(max-width:699px)');

    // ---------- układ: co druga kolumna pół kafelka niżej; na szerokim ekranie ściana trzyma wysokość przy filtrowaniu ----------
    let f='all', q='';
    const qIn=sec.querySelector('.int-q'), none=sec.querySelector('.int-none');
    const hit=c=>!q||c.dataset.q.includes(q)||c.textContent.toLowerCase().includes(q);
    const vis=()=>cells.filter(c=>!c.hidden);
    function layout(){
      const cols=+getComputedStyle(wall).getPropertyValue('--cols')||3;
      vis().forEach((c,i)=>c.classList.toggle('int-dn',(i%cols)%2===1));
      if(cols>=10){
        const t=vis()[0]; if(!t) return;
        const rows=Math.ceil(cells.length/cols), cs=getComputedStyle(wall), gap=parseFloat(cs.rowGap)||0;
        wall.style.minHeight=(rows*t.offsetHeight+(rows-1)*gap+parseFloat(cs.paddingBottom))+'px';
      } else wall.style.minHeight='';
    }
    let rz=0; addEventListener('resize',()=>{if(!rz) rz=requestAnimationFrame(()=>{rz=0; layout()})});
    layout();

    // ---------- filtr: znikające gasną, potem pozostałe płynnie przesuwają się na nowe miejsca (FLIP), nowe wchodzą kaskadą ----------
    let fT=0;
    function filter(k,force){
      if(k===f&&!force) return; f=k; clearTimeout(fT);
      chips.forEach(c=>c.setAttribute('aria-pressed',c.dataset.f===k?'true':'false'));
      const want=c=>(k==='all'||c.dataset.cat===k)&&hit(c);
      if(none) none.hidden=cells.some(want);
      if(RM){cells.forEach(c=>{c.hidden=!want(c); c.classList.remove('int-out')}); layout(); return}
      const leaving=cells.filter(c=>!c.hidden&&!want(c));
      leaving.forEach(c=>c.classList.add('int-out'));
      fT=setTimeout(()=>{
        const first=new Map(); vis().forEach(c=>{if(!c.classList.contains('int-out')) first.set(c,c.getBoundingClientRect())});
        cells.forEach(c=>{c.getAnimations().forEach(a=>a.cancel()); const w=want(c); c.hidden=!w; if(w) c.classList.remove('int-out')});
        layout();
        let n=0;
        vis().forEach(c=>{
          const a=first.get(c), b=c.getBoundingClientRect();
          if(a){const dx=a.left-b.left, dy=a.top-b.top; if(Math.abs(dx)+Math.abs(dy)>1) c.animate([{transform:`translate(${dx}px,${dy}px)`},{transform:'none'}],{duration:620,easing:EASE})}
          else c.animate([{opacity:0,transform:'scale(.8)'},{opacity:1,transform:'none'}],{duration:560,delay:60+n++*40,easing:EASE,fill:'backwards'});
        });
      },leaving.length?210:0);
    }
    // wyszukiwarka (strona wszystkich integracji): filtr od razu, bez animacji przy każdym znaku
    if(qIn){ let qT=0; qIn.addEventListener('input',()=>{ clearTimeout(qT); qT=setTimeout(()=>{ q=qIn.value.trim().toLowerCase(); filter(f,true) },120) }) }
    chips.forEach(c=>c.addEventListener('click',()=>{
      filter(c.dataset.f);
      if(phone.matches&&rail.scrollWidth>rail.clientWidth)   // aktywny chip wjeżdża w widok (tylko w poziomie)
        rail.scrollTo({left:Math.max(0,c.offsetLeft-(rail.clientWidth-c.offsetWidth)/2),behavior:RM?'auto':'smooth'});
    }));

    // ---------- pływanie kafelków śpi poza ekranem; po wejściu kaskady zostają tylko czasy hover ----------
    if(!RM){
      wall.classList.add('is-off');
      let ready=false;
      new IntersectionObserver(es=>es.forEach(e=>{
        wall.classList.toggle('is-off',!e.isIntersecting);
        if(e.isIntersecting&&!ready){ready=true; setTimeout(()=>wallw.classList.add('int-ready'),1700)}
      }),{rootMargin:'120px'}).observe(wall);
    }

  })();
