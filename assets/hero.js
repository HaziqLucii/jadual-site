(function () {
  var root = document.querySelector('[data-hs]');
  if (!root) return;
  var scr = [].slice.call(root.querySelectorAll('[data-hscr]'));
  var btn = [].slice.call(root.querySelectorAll('[data-hbtn]'));
  var cur = 0, timer = null, engaged = false, paused = false, visible = true;
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  var show = function (i) {
    cur = (i + scr.length) % scr.length;
    scr.forEach(function (s, k) { s.style.opacity = k === cur ? 1 : 0; });
    btn.forEach(function (b, k) {
      b.setAttribute('aria-pressed', k === cur ? 'true' : 'false');
      b.style.background = k === cur ? '#FFE45C' : 'transparent';
    });
  };

  btn.forEach(function (b, k) {
    b.addEventListener('click', function () { engaged = true; clearInterval(timer); timer = null; show(k); });
  });
  root.addEventListener('mouseenter', function () { paused = true; });
  root.addEventListener('mouseleave', function () { paused = false; });

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }, { threshold: .4 }).observe(root);
  }
  if (!still) setTimeout(function () {
    if (engaged) return;
    timer = setInterval(function () { if (visible && !paused && !engaged && !document.hidden) show(cur + 1); }, 4200);
  }, 3500);
})();
