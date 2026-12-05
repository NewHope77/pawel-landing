  // jak pracujemy: the progress line fills when the steps come into view; the pulse sleeps off screen
  (function(){
    const line=document.getElementById('pcLine'); if(!line) return;
    const steps=[...line.querySelectorAll('.pc-step')], mq=matchMedia('(max-width:1099px)');
    // vertical layout: the track ends at the centre of the last node
    const fit=()=>{const last=steps[steps.length-1]; if(!last) return; const n=last.querySelector('.pc-node');
      line.style.setProperty('--pc-tb', mq.matches&&n ? (line.offsetHeight-(last.offsetTop+n.offsetTop+n.offsetHeight/2))+'px' : '')};   /* offsets ignore the reveal transform */
    fit(); addEventListener('resize',fit); addEventListener('load',fit);
    if(RM){line.classList.add('pc-on'); return}
    new IntersectionObserver(es=>es.forEach(e=>{line.classList.toggle('is-off',!e.isIntersecting); if(e.isIntersecting&&e.intersectionRatio>=.1) line.classList.add('pc-on')}),{threshold:[0,.1]}).observe(line);
  })();
