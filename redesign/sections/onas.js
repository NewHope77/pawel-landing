  // o nas: status board of our own automations plays while on screen
  (function(){
    const sec=document.getElementById('omnie'); if(!sec||typeof apWatch!=='function') return;
    apWatch([...sec.querySelectorAll('.ap-sc')]);
  })();
