  // strona aplikacji (integrations/<slug>/): scena w hero i scenariusz grają tylko na ekranie
  (function(){
    const ax=document.querySelector('.ax'); if(!ax) return;
    apWatch([...ax.querySelectorAll('.ap-sc')]);
    const steps=ax.querySelector('.ax-steps');
    if(steps&&!RM){
      steps.insertAdjacentHTML('afterbegin','<span class="ax-line" aria-hidden="true"><i></i></span>');
      steps.classList.add('is-off');
      new IntersectionObserver(es=>es.forEach(e=>steps.classList.toggle('is-off',!e.isIntersecting)),{threshold:.2}).observe(steps);
    }
  })();
