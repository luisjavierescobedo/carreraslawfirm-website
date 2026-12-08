/* Header menus (desktop dropdowns and mobile menu). Markup comes from scripts/build-chrome.py. */
(function () {
  function closeAll(except) {
    document.querySelectorAll('.sc-dd.is-open').forEach(function (dd) {
      if (dd !== except) {
        dd.classList.remove('is-open');
        var b = dd.querySelector('.sc-nav__btn');
        if (b) b.setAttribute('aria-expanded', 'false');
      }
    });
  }
  document.querySelectorAll('.sc-dd').forEach(function (dd) {
    var btn = dd.querySelector('.sc-nav__btn');
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      var open = !dd.classList.contains('is-open');
      closeAll(dd);
      dd.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.sc-dd')) closeAll(null);
  });

  var nav = document.getElementById('scMobileNav');
  var burger = document.querySelector('.sc-burger');
  function setNav(open) {
    if (!nav) return;
    nav.classList.toggle('is-open', open);
    document.documentElement.classList.toggle('sc-locked', open);
    if (burger) burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  if (burger) burger.addEventListener('click', function () { setNav(true); });
  if (nav) {
    var close = nav.querySelector('.sc-mnav__close');
    if (close) close.addEventListener('click', function () { setNav(false); });
    nav.querySelectorAll('button.sc-mnav__head').forEach(function (head) {
      head.addEventListener('click', function () {
        var item = head.closest('.sc-mnav__item');
        var open = item.classList.toggle('is-open');
        head.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    });
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { setNav(false); });
    });
  }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { closeAll(null); setNav(false); }
  });
})();
