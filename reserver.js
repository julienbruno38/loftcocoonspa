(function () {
  var a = document.getElementById('arrivee'), d = document.getElementById('depart'),
      b = document.getElementById('reserver-btn'), m = document.getElementById('message');
  if (!b) return;
  function iso(x) { return x.getFullYear() + '-' + ('0' + (x.getMonth() + 1)).slice(-2) + '-' + ('0' + x.getDate()).slice(-2); }
  function plus(s, n) { var p = s.split('-'); return iso(new Date(+p[0], p[1] - 1, +p[2] + n)); }
  var auj = iso(new Date());
  a.min = auj; d.min = plus(auj, 1);
  a.addEventListener('change', function () { if (a.value) { d.min = plus(a.value, 1); if (d.value && d.value <= a.value) d.value = ''; } maj(); });
  d.addEventListener('change', maj);
  function maj() {
    if (a.value >= auj && d.value > a.value) {
      var n = Math.round((Date.parse(d.value) - Date.parse(a.value)) / 864e5);
      m.textContent = n + (n > 1 ? ' nuits. ' : ' nuit. ') + 'Aucun montant n\u2019est d\u00e9bit\u00e9 avant la validation de votre demande.';
      return true;
    }
    m.textContent = ''; return false;
  }
  b.addEventListener('click', function () {
    if (!maj()) { m.textContent = 'Choisissez une date d\u2019arriv\u00e9e \u00e0 venir, puis une date de d\u00e9part plus tardive.'; return; }
    var v = document.getElementById('voyageurs'), id = b.getAttribute('data-loft');
    location.href = 'https://connect.superhote.com/website/6ac5ec0639903?checkin=' + a.value + '&checkout=' + d.value +
      '&adults=' + (v ? v.value : 2) + (id ? '&tab=rental&rentalId=' + id : '&tab=rentals');
  });
}());
