  // cennik: moduły z ceną startową, waluta, suma i wycena na WhatsApp
  (function(){
    const sec=document.getElementById('cennik'); if(!sec||!sec.querySelector('.pr-build')) return;
    const lang=(root.lang||'pl').slice(0,2), loc={en:'en-GB',pl:'pl-PL',uk:'uk-UA'}[lang]||'pl-PL';
    const CUR={pln:'PLN',eur:'EUR',usd:'USD'};
    let cur=lang==='en'?'eur':'pln';
    try{const c=localStorage.getItem('pw-cur'); if(CUR[c]) cur=c}catch(e){}
    const grp=(v,s)=>String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g,s);
    const fmt=v=>cur!=='pln'?new Intl.NumberFormat(loc,{style:'currency',currency:CUR[cur],maximumFractionDigits:0}).format(v)
      :lang==='en'?grp(v,',')+'\u00a0PLN':grp(v,'\u00a0')+(lang==='uk'?'\u00a0зл':'\u00a0zł');
    const chks=[...sec.querySelectorAll('.pr-chk')], picked=sec.querySelector('.pr-picked'), empty=sec.querySelector('.pr-empty');
    const tot=sec.querySelector('.pr-total'), mtot=sec.querySelector('.pr-mtotal'), mrow=sec.querySelector('.pr-tot-m');
    const bar=sec.querySelector('.pr-bar'), barN=sec.querySelector('.pr-bar-n'), barT=sec.querySelector('.pr-bar-t');
    const send=sec.querySelector('.pr-send'), msg=sec.querySelector('.pr-msg').textContent.trim(), totL=sec.querySelector('.pr-tot>span').textContent.trim();
    const odL=sec.querySelector('.pr-od').textContent.trim(), perL=(sec.querySelector('.pr-per')||{textContent:''}).textContent.trim();
    sec.querySelectorAll('.pr-c').forEach(c=>c.remove());
    const ods=[...sec.querySelectorAll('.pr-tot .pr-od,.pr-bar .pr-od')];
    function paint(){
      sec.querySelectorAll('.pr-n').forEach(n=>{n.textContent=fmt(+n.dataset[cur])});
      sec.querySelectorAll('.pr-cur button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cur===cur));
      update();
    }
    function update(){
      let one=0, mon=0, est=false; const lines=[]; picked.textContent='';
      chks.filter(c=>c.checked).forEach(c=>{
        const v=+c.dataset[cur], lab=c.nextElementSibling, name=lab.querySelector('.pr-name').textContent.trim();
        const txt=lab.querySelector('.pr-txt'), monthly=c.hasAttribute('data-monthly'), fixed=c.hasAttribute('data-fixed');
        if(monthly) mon+=v; else one+=v;
        if(!fixed) est=true;                       /* fixed website prices have no "od" */
        const price=txt?txt.textContent.trim():(fixed?'':odL+' ')+fmt(v)+(monthly?' '+perL:'');
        const li=document.createElement('li'), s=document.createElement('span'), b=document.createElement('b');
        s.textContent=name; b.textContent=price; li.append(s,b); picked.appendChild(li);
        lines.push('- '+name+' ('+price+')');
      });
      const n=lines.length;
      ods.forEach(o=>o.hidden=!est);
      empty.hidden=n>0; tot.textContent=fmt(one); mtot.textContent=fmt(mon); mrow.hidden=!mon;
      barN.textContent=n; barT.textContent=fmt(one); bar.classList.toggle('on',n>0);
      let t=msg+'\n'+lines.join('\n'); if(n) t+='\n'+totL+': '+(est?odL+' ':'')+fmt(one)+(mon?' + '+fmt(mon)+' '+perL:'');
      send.href='https://wa.me/48500864204'+(n?'?text='+encodeURIComponent(t):'');
    }
    sec.querySelectorAll('.pr-cur button').forEach(b=>b.addEventListener('click',()=>{cur=b.dataset.cur; try{localStorage.setItem('pw-cur',cur)}catch(e){} paint()}));
    chks.forEach(c=>c.addEventListener('change',update));
    paint();
  })();
