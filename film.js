(function () {
  var v = document.getElementById('film'), b = document.getElementById('film-btn');
  if (!v) return;
  var c = navigator.connection || {}, calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (calme || c.saveData || /(^|-)(2g|3g)$/.test(c.effectiveType || '')) return;
  var arret = false;
  function jouer() { var p = v.play(); if (p) p.catch(function () {}); }
  function lancer() {
    v.addEventListener('playing', function () { v.classList.add('pret'); b.hidden = false; }, { once: true });
    v.src = matchMedia('(max-width: 700px)').matches ? 'img/accueil-mobile.mp4' : 'img/accueil.mp4';
    v.muted = true; jouer();
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) {
      if (!e[0].isIntersecting) v.pause(); else if (!arret) jouer();
    }).observe(v);
  }
  b.addEventListener('click', function () {
    arret = !arret; if (arret) v.pause(); else jouer();
    b.textContent = arret ? 'Lecture' : 'Pause';
  });
  if (document.readyState === 'complete') lancer(); else addEventListener('load', lancer);
}());
