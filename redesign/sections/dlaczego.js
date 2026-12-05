  // dlaczego my: the small mock UIs play while they are on screen
  (function(){
    const sec=document.getElementById('dlaczego'); if(!sec||typeof apWatch!=='function') return;
    apWatch([...sec.querySelectorAll('.ap-sc')]);
  })();
