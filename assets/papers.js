(function () {
  var root = document.querySelector('[data-ps]');
  if (!root) return;
  var imgs = [].slice.call(root.querySelectorAll('.ps-deck img'));
  var rows = [].slice.call(root.querySelectorAll('.ps-row'));
  var caps = [].slice.call(root.querySelectorAll('.ps-cap'));
  var stage = root.querySelector('.ps-stage');
  var n = imgs.length, cur = 0, timer = null, engaged = false, visible = false, paused = false;
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  var show = function (i) {
    cur = (i + n) % n;
    imgs.forEach(function (im, k) {
      var d = (k - cur + n) % n;
      im.dataset.pos = d < 3 ? d : d === n - 1 ? 'out' : 'x';
    });
    rows.forEach(function (r, k) { r.setAttribute('aria-pressed', k === cur ? 'true' : 'false'); });
    caps.forEach(function (c, k) { c.hidden = k !== cur; });
    stage.style.setProperty('--tint', rows[cur].dataset.t);
  };

  var tick = function () { if (visible && !paused && !engaged && !document.hidden) show(cur + 1); };
  var start = function () { if (!timer && !still) timer = setInterval(tick, 3400); };
  var stop = function () { clearInterval(timer); timer = null; };

  rows.forEach(function (r, k) {
    r.addEventListener('click', function () { engaged = true; stop(); show(k); });
  });
  root.querySelector('.ps-deck').addEventListener('click', function () { engaged = true; stop(); show(cur + 1); });
  root.addEventListener('mouseenter', function () { paused = true; });
  root.addEventListener('mouseleave', function () { paused = false; });
  root.addEventListener('focusin', function () { paused = true; });
  root.addEventListener('focusout', function () { paused = false; });

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }, { threshold: .35 }).observe(root);
  } else visible = true;
  start();
})();
