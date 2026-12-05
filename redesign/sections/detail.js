  // okno szczegółów: [data-detail="id szablonu"] otwiera okno z treścią <template id="…">
  (function(){
    const dt=document.getElementById('detail'); if(!dt) return;
    const win=dt.querySelector('.dt-win'), body=document.getElementById('dtBody'), crumb=document.getElementById('dtCrumb');
    let opener=null, openId=null;
    const focusables=()=>[...win.querySelectorAll('a[href],button:not([disabled]),input,textarea,select,[tabindex]:not([tabindex="-1"])')].filter(e=>e.offsetParent!==null);
    function open(id, from){
      const tpl=document.getElementById(id); if(!tpl) return;
      opener=from||document.activeElement; if(opener&&opener.matches&&!opener.matches('a[href],button,input,select,textarea,[tabindex]')) opener=opener.querySelector('.dt-more,button,a[href]')||opener; openId=id;
      body.textContent=''; body.appendChild(tpl.content.cloneNode(true));
      const cs=body.querySelector('.dt-crumb-src'); crumb.textContent=cs?cs.textContent.trim():''; if(cs) cs.remove();
      const h=body.querySelector('.dt-h,h2,h3'); if(h){h.id='dtTitle'}
      dt.hidden=false; root.classList.add('dt-lock'); win.scrollTop=0;
      requestAnimationFrame(()=>requestAnimationFrame(()=>dt.classList.add('in')));
      setTimeout(()=>win.focus({preventScroll:true}),60);
      document.dispatchEvent(new CustomEvent('dt:open',{detail:{id,body}}));
    }
    function close(){
      if(dt.hidden) return;
      dt.classList.remove('in'); root.classList.remove('dt-lock');
      document.dispatchEvent(new CustomEvent('dt:close',{detail:{id:openId,body}}));
      setTimeout(()=>{dt.hidden=true; body.textContent=''; openId=null},RM?0:380);
      if(opener&&opener.focus) opener.focus({preventScroll:true});
    }
    document.addEventListener('click',e=>{
      const t=e.target.closest('[data-detail]');
      if(t&&!dt.contains(t)){ if(e.target.closest('a[href]:not([data-detail])')) return; e.preventDefault(); open(t.dataset.detail,t); return }
      if(t&&dt.contains(t)){ e.preventDefault(); open(t.dataset.detail,opener); return }
      if(e.target.closest('[data-dt-close]')) close();
    });
    document.addEventListener('keydown',e=>{
      if(dt.hidden){ const t=e.target.closest&&e.target.closest('[data-detail]'); if(t&&(e.key==='Enter'||e.key===' ')&&t.tagName!=='BUTTON'&&t.tagName!=='A'){e.preventDefault();open(t.dataset.detail,t)} return }
      if(e.key==='Escape'){e.preventDefault();close()}
      if(e.key==='Tab'){const f=focusables(); if(!f.length) return; const a=f[0], z=f[f.length-1];
        if(e.shiftKey&&(document.activeElement===a||document.activeElement===win)){e.preventDefault();z.focus()} else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}
    });
    // close when a link inside the window jumps somewhere on the page
    body.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"],a[href*="/#"]'); if(a) close()});
    window.pwDetail={open,close};
  })();
