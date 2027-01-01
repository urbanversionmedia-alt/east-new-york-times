// Shared site menu: phone toggle and "you are here" highlight.
(function () {
  var menu = document.querySelector('.site-menu');
  if (!menu) return;
  var button = menu.querySelector('.site-menu-toggle');
  var links = menu.querySelector('.site-menu-links');
  function setOpen(open) {
    links.classList.toggle('is-open', open);
    button.setAttribute('aria-expanded', String(open));
    button.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  }
  button.addEventListener('click', function () { setOpen(button.getAttribute('aria-expanded') !== 'true'); });
  links.addEventListener('click', function (event) { if (event.target.closest('a')) setOpen(false); });
  menu.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && button.getAttribute('aria-expanded') === 'true') { setOpen(false); button.focus(); }
  });
  function mark() {
    var path = location.pathname.replace(/index\.html$/, '');
    var hash = location.hash.toLowerCase();
    var here = path;
    if (path === '/') {
      here = { '#opinion': '/#opinion', '#letters': '/#opinion', '#events': '/#events', '#stories': '/stories/', '#articles': '/stories/', '#about': '/about/' }[hash] || '/';
    } else if (path === '/how-to-request-street-conaming-cb5/') {
      here = '/honorary-street-names/';
    }
    links.querySelectorAll('a').forEach(function (a) {
      if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
    });
  }
  window.addEventListener('hashchange', mark);
  mark();
})();
