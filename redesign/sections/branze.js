  // branże: mapa 3D (czysty CSS 3D) — powolny obrót, przeciąganie z bezwładnością, wybór branży → panel
  (function(){
    const sec=document.getElementById('branze'); if(!sec) return;
    const map=sec.querySelector('.br-map'), stage=sec.querySelector('.br-stage'), plane=sec.querySelector('.br-plane'),
      slab=sec.querySelector('.br-slab'), world=sec.querySelector('.br-world'), bar=sec.querySelector('.br-chips'),
      inds=[...sec.querySelectorAll('.br-ind')], sols=[...sec.querySelectorAll('.br-sol')], tabs=[...bar.querySelectorAll('[role="tab"]')],
      pans=tabs.map(t=>document.getElementById(t.getAttribute('aria-controls'))), lns=[...sec.querySelectorAll('.br-ln')],
      pls=[...sec.querySelectorAll('.br-pl')], sps=[...sec.querySelectorAll('.br-sp')], shs=[...sec.querySelectorAll('.br-sh[data-i]')];
    const num=(el,p)=>parseFloat(el.style.getPropertyValue(p))||0;
    const LIFT={i:18, s:8, c:20}, AUTO=RM?0:4.2, TMIN=44, TMAX=64, D2R=Math.PI/180;
    const nodes=[...sec.querySelectorAll('.br-n')].map(el=>{const kind=el.classList.contains('br-ind')?'i':el.classList.contains('br-sol')?'s':'c';
      return {el, kind, x:num(el,'--x'), y:num(el,'--y'), z:LIFT[kind], zt:LIFT[kind], stem:el.querySelector('.br-stem'), pos:kind==='c'?null:el.querySelector('.br-pos'), hw:0, ph:0, nx:0, ny:null}});
    const indNode=inds.map(b=>nodes.find(n=>n.el===b));
    const ang=inds.map(b=>Math.atan2(num(b,'--x'),-num(b,'--y'))/D2R);      // 0° = back of the plane, clockwise
    const front=i=>180-ang[i];                                               // spin that brings industry i to the front
    const wrap=a=>((a%360)+540)%360-180;
    let LIFT_SEL=36, CORE=0, spin=front(0), tilt=54, T0=54, R=200, P=840, W=400, v=0, target=null, aspd=0, resume=0, drag=null, raf=0, rt=0, vis=false, last=0, cur=0, hover=false, dragEnd=-1e4;

    function measure(){
      const cs=getComputedStyle(stage), D=plane.offsetWidth||400, t=parseFloat(cs.getPropertyValue('--tilt'))||54;
      R=D/2; P=parseFloat(cs.perspective)||D*2.1; W=stage.clientWidth||D; LIFT_SEL=D<480?26:36; CORE=sec.querySelector('.br-core-t').offsetWidth?sec.querySelector('.br-core .br-pill').offsetWidth/2+8:0;   // half-width of the core label (0 when hidden)
      indNode.forEach((n,k)=>{n.zt=k===cur?LIFT_SEL:LIFT.i});
      if(t!==T0){tilt+=t-T0; T0=t}                                           // phones use a flatter default tilt
      nodes.forEach(n=>{if(n.pos){const b=n.pos.firstElementChild; n.hw=b.offsetWidth/2; n.ph=b.offsetHeight; n.ny=null}});
    }
    function render(){
      const s=spin*D2R, t=tilt*D2R, cs=Math.cos(s), sn=Math.sin(s), ct=Math.cos(t), st=Math.sin(t),
        base='rotateX('+tilt.toFixed(2)+'deg) rotateZ('+spin.toFixed(2)+'deg)', back=' rotateZ('+(-spin).toFixed(2)+'deg) rotateX('+(-tilt).toFixed(2)+'deg)';
      plane.style.transform=base; world.style.transform=base; slab.style.transform=base+' translateZ(-12px)';
      for(const n of nodes){
        // depth toward the viewer after spin+tilt → scale that cancels the perspective (labels keep one size)
        const px=n.x*R, py=n.y*R, zz=(px*sn+py*cs)*st+n.z*ct, k=(P-zz)/P;
        n.el.style.transform='translate3d('+px.toFixed(1)+'px,'+py.toFixed(1)+'px,'+n.z.toFixed(1)+'px)'+back+' scale('+k.toFixed(4)+')';
        if(n.stem){const L=Math.round(n.z*st/k*2)/2; if(L!==n.L){n.L=L; n.stem.style.transform='scaleY('+(L/100)+')'}}
        if(n.kind==='i'){  // a label near the left/right edge slides inward so it never leaves the stage
          const X=(px*cs-py*sn)/k, over=Math.abs(X)+n.hw-(W/2-8), nx=over>0?Math.round(-Math.sign(X)*over):0;
          if(nx!==n.nx){n.nx=nx; n.pos.style.transform=nx?'translateX('+nx+'px)':''}
        } else if(n.pos){  // solution label: below its pin at the back, above it at the front (towards the core); at the sides it only steps aside from the core label
          const f=Math.max(0,Math.min(1,((px*sn+py*cs)/(Math.hypot(px,py)||1)+.4)/.8)), e=f*f*(3-2*f), X=(px*cs-py*sn)/k,
            ny=Math.round(6-(12+n.ph)*e), nx=Math.round(Math.sign(X)*Math.max(0,CORE-(Math.abs(X)-n.hw))*(1-(2*e-1)*(2*e-1)));
          if(ny!==n.ny||nx!==n.nx){n.ny=ny; n.nx=nx; n.pos.style.transform='translate('+nx+'px,'+ny+'px)'}
        }
      }
    }
    const live=()=>vis&&!document.hidden;
    function kick(){calm=false; if(!raf&&live()){last=0; raf=requestAnimationFrame(tick)}}
    let calm=false;
    function tick(now){
      raf=0;
      if(calm&&last&&now-last<30){raf=requestAnimationFrame(tick); return}     // slow idle spin is drawn at ~30 fps: half the work, still smooth
      const dt=last?Math.min(.05,(now-last)/1000):1/60; last=now; let busy=false, settle=false;
      if(drag&&drag.on) busy=settle=true;
      else if(target!==null){const d=wrap(target-spin); if(Math.abs(d)<.05){spin+=d; target=null} else {spin+=d*(1-Math.exp(-dt*4.2)); busy=settle=true}}
      else if(Math.abs(v)>.6){spin+=v*dt; v*=Math.exp(-dt*2.4); busy=settle=true}
      else if(AUTO){
        v=0; const now2=performance.now();
        if(now2<resume){aspd=0; clearTimeout(rt); rt=setTimeout(kick,resume-now2+20)}
        else{const goal=hover?0:AUTO; aspd+=(goal-aspd)*(1-Math.exp(-dt*(hover?3:.9))); if(goal||Math.abs(aspd)>.02){spin+=aspd*dt; busy=true}}
      }
      for(const n of nodes){const d=n.zt-n.z; if(Math.abs(d)>.05){n.z+=RM?d:d*(1-Math.exp(-dt*7)); busy=settle=true} else n.z=n.zt}
      spin=((spin%360)+360)%360; calm=!settle&&Math.abs(aspd)<AUTO*1.01&&!hover;
      render();
      if(busy&&live()) raf=requestAnimationFrame(tick);
    }

    // ---- selection: chips (tabs), map nodes, panel ----
    function select(i,o){
      o=o||{}; const same=i===cur; cur=i;
      tabs.forEach((t,k)=>{t.setAttribute('aria-selected',k===i?'true':'false'); t.tabIndex=k===i?0:-1});
      pans.forEach((p,k)=>p.classList.toggle('is-on',k===i));
      const rel=new Set(inds[i].dataset.sol.split(' '));
      inds.forEach((b,k)=>{b.classList.toggle('is-sel',k===i); b.classList.toggle('is-dim',k!==i)});
      sols.forEach(s=>{const on=rel.has(s.dataset.s); s.classList.toggle('is-rel',on); s.classList.toggle('is-dim',!on)});
      lns.forEach(l=>l.classList.toggle('is-on',+l.dataset.i===i));
      if(!same){pls.forEach(l=>l.classList.remove('is-on')); void stage.offsetWidth}
      pls.forEach(l=>l.classList.toggle('is-on',+l.dataset.i===i));
      sps.forEach(l=>l.classList.toggle('is-on',rel.has(l.dataset.s)));
      shs.forEach(s=>s.classList.toggle('is-sel',+s.dataset.i===i));
      indNode.forEach((n,k)=>{n.zt=k===i?LIFT_SEL:LIFT.i; if(RM) n.z=n.zt});
      if(o.focus) tabs[i].focus({preventScroll:true});
      if(bar.scrollWidth>bar.clientWidth+2){const t=tabs[i]; bar.scrollTo({left:Math.max(0,t.offsetLeft-(bar.clientWidth-t.offsetWidth)/2),behavior:RM?'auto':'smooth'})}
      if(o.rotate!==false){if(RM){spin=front(i); target=null} else {target=front(i); v=0} resume=performance.now()+6500}
      render(); kick();
    }
    tabs.forEach((t,k)=>t.addEventListener('click',()=>select(k)));
    bar.addEventListener('keydown',e=>{
      const i=tabs.indexOf(e.target), n=tabs.length; if(i<0) return;
      const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];
      const j=d?(i+d+n)%n:e.key==='Home'?0:e.key==='End'?n-1:-1; if(j<0) return;
      e.preventDefault(); select(j,{focus:true});
    });
    // tags → tab with the same solution in #rozwiazania
    sec.querySelectorAll('.br-tag').forEach(a=>a.addEventListener('click',e=>{
      const t=document.querySelectorAll('#rozwiazania [role=tab]')[+a.dataset.s-1]; if(!t) return;
      e.preventDefault(); t.click();
      const box=document.querySelector('#rozwiazania .sol-ui')||document.getElementById('rozwiazania');
      let y=0; for(let el=box; el; el=el.offsetParent) y+=el.offsetTop;      // offsets ignore the reveal transform
      scrollTo({top:Math.max(0,y-96),behavior:RM?'auto':'smooth'});
    }));
    // ⟲ / ⟳ — one industry step (45°)
    sec.querySelectorAll('.br-rot').forEach(b=>b.addEventListener('click',()=>{
      const to=(target===null?spin:target)+45*(+b.dataset.d); v=0; resume=performance.now()+5000;
      if(RM){spin=to; target=null; render()} else {target=to; kick()}
    }));

    // ---- drag: horizontal = rotate, vertical (mouse) = tilt; touch keeps vertical page scroll (touch-action: pan-y) ----
    stage.addEventListener('mousedown',e=>e.preventDefault());               // no text selection, no focus inside the decorative scene
    stage.addEventListener('pointerdown',e=>{
      if(e.button>0||drag) return;
      drag={id:e.pointerId, x0:e.clientX, y0:e.clientY, s0:spin, t0:tilt, on:false, touch:e.pointerType!=='mouse', h:[]};
      addEventListener('pointermove',move,{passive:true}); addEventListener('pointerup',up); addEventListener('pointercancel',up);
    });
    function move(e){
      if(!drag||e.pointerId!==drag.id) return;
      let dx=e.clientX-drag.x0, dy=e.clientY-drag.y0;
      if(!drag.on){
        if(drag.touch?(Math.abs(dx)<9||Math.abs(dx)<Math.abs(dy)*1.2):Math.hypot(dx,dy)<6) return;
        drag.on=true; target=null; v=0; aspd=0; drag.x0=e.clientX; drag.y0=e.clientY; dx=dy=0; stage.classList.add('is-drag');
        try{stage.setPointerCapture(drag.id)}catch(_){}
      }
      spin=drag.s0-dx*(220/(2*R));
      if(!drag.touch) tilt=Math.min(TMAX,Math.max(TMIN,drag.t0-dy*.12));
      drag.h.push([e.timeStamp,spin]); if(drag.h.length>8) drag.h.shift();
      kick();
    }
    function up(e){
      if(!drag||e.pointerId!==drag.id) return;
      removeEventListener('pointermove',move); removeEventListener('pointerup',up); removeEventListener('pointercancel',up);
      if(drag.on){
        const h=drag.h, b=h[h.length-1], a=h.find(p=>b&&b[0]-p[0]<110)||b;
        v=(!RM&&e.type==='pointerup'&&a&&b&&b[0]>a[0]&&e.timeStamp-b[0]<90)?Math.max(-220,Math.min(220,(b[1]-a[1])/((b[0]-a[0])/1000))):0;
        stage.classList.remove('is-drag'); resume=performance.now()+2800; dragEnd=performance.now();
      }
      drag=null; kick();
    }
    stage.addEventListener('click',e=>{
      const b=e.target.closest('.br-ind'); if(!b||performance.now()-dragEnd<80) return;
      select(+b.dataset.i);
    });
    stage.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'){hover=true}});
    stage.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'){hover=false; kick()}});

    // ---- start, pause offscreen / hidden tab ----
    measure(); select(0,{rotate:false}); nodes.forEach(n=>n.z=n.zt); render();
    if('ResizeObserver' in window) new ResizeObserver(()=>{measure(); render()}).observe(stage); else addEventListener('resize',()=>{measure(); render()});
    if(document.fonts&&document.fonts.ready) document.fonts.ready.then(()=>{measure(); render()});
    map.classList.add('is-off');
    new IntersectionObserver(es=>es.forEach(e=>{vis=e.isIntersecting; map.classList.toggle('is-off',!vis); if(vis) kick(); else {cancelAnimationFrame(raf); raf=0}}),{rootMargin:'60px'}).observe(map);
    document.addEventListener('visibilitychange',()=>{if(document.hidden){cancelAnimationFrame(raf); raf=0} else kick()});
  })();
