// Little Timo on the landing page. Sprites and animation come from
// assets/timo/timo.css (tools/timo/build.py); this file only decides what he does.
(function () {
  var els = Array.prototype.slice.call(document.querySelectorAll('.timo'));
  if (!els.length) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var sitters = els.filter(function (el) { return el.dataset.kind === 'sit'; });
  var hikers = els.filter(function (el) { return el.dataset.kind === 'hike'; });
  if (reduce) return;

  var POOL = ['wave', 'giggle', 'heart', 'boop', 'question', 'startle'];
  var last = {};
  var set = function (el, a) { if (el.dataset.a !== a) el.dataset.a = a; };
  var base = function (el) { set(el, el.dataset.base); };

  els.forEach(function (el) {
    el.addEventListener('animationend', function (ev) {
      if (ev.target === el && el.dataset.a !== el.dataset.base) base(el);
    });
    el.addEventListener('pointerdown', function () {
      if (napping.delete(el)) el.dataset.base = 'sit-idle';
      var k = el.dataset.kind;
      if (k === 'hike') { set(el, 'hike-wave'); return; }
      var pick;
      do { pick = POOL[Math.floor(Math.random() * POOL.length)]; } while (pick === last[el.dataset.id]);
      last[el.dataset.id] = pick;
      el.dataset.a = 'sit-' + pick;
    });
  });
  sitters.forEach(function (el, i) { el.dataset.id = 's' + i; });

  // Sitters drop in the first time they scroll into view.
  if ('IntersectionObserver' in window && el_animate()) {
    sitters.forEach(function (el) { el.classList.add('timo--wait'); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        io.unobserve(en.target);
        var el = en.target;
        el.classList.remove('timo--wait');
        el.animate([{ transform: 'translateY(-90px)', opacity: 0 }, { transform: 'none', opacity: 1 }],
          { duration: 650, easing: 'cubic-bezier(.34,1.56,.64,1)', delay: el.dataset.delay ? +el.dataset.delay : 0, fill: 'backwards' });
        setTimeout(function () { set(el, 'sit-wave'); }, 700 + (+el.dataset.delay || 0));
      });
    }, { threshold: .6 });
    sitters.forEach(function (el) { io.observe(el); });
  }
  function el_animate() { return typeof Element.prototype.animate === 'function'; }

  // After a quiet spell the sitters doze, as he does in the app, and wake on any activity.
  var napping = new Set(), lastActive = Date.now();
  var wake = function () {
    lastActive = Date.now();
    if (!napping.size) return;
    napping.forEach(function (el) { set(el, 'sit-wave'); el.dataset.base = 'sit-idle'; });
    napping.clear();
  };
  ['pointermove', 'pointerdown', 'keydown', 'scroll', 'touchstart'].forEach(function (ev) {
    window.addEventListener(ev, wake, { passive: true });
  });
  setInterval(function () {
    if (document.hidden || Date.now() - lastActive < 45000) return;
    sitters.forEach(function (el) {
      if (napping.has(el)) return;
      var r = el.getBoundingClientRect();
      if (r.bottom < 0 || r.top > window.innerHeight) return;
      el.dataset.base = 'sit-sleep';
      set(el, 'sit-sleep');
      napping.add(el);
    });
  }, 5000);

  // The hiker stays put while the trail scrolls past behind him, a far and a near layer at different speeds (parallax).
  // He faces the way the page is going, and stands still when it stops.
  var g = window.gsap, ST = window.ScrollTrigger;
  if (!g || !ST || !hikers.length) return;
  g.registerPlugin(ST);
  // Both hikes are driven by one scroll pass over their lane. The hiker faces the way the page is going,
  // walks while it moves and stands still when it stops; each hike supplies what changes with progress.
  var track = function (el, lane, apply, end) {
    var stop, facing = 1, pos = { p: 0 };
    g.to(pos, { p: 1, ease: 'none', onUpdate: function () { apply(pos.p); }, scrollTrigger: {
      trigger: lane, start: 'top 96%', end: end || 'top 8%', scrub: .25,
      onUpdate: function (self) {
        var v = self.getVelocity();
        if (Math.abs(v) < 25) return;
        var dir = v > 0 ? 1 : -1;
        if (dir !== facing) { facing = dir; g.set(el, { scaleX: dir }); }
        if (el.dataset.a !== 'hike-wave') set(el, 'hike-walk');
        clearTimeout(stop);
        stop = setTimeout(function () { if (el.dataset.a === 'hike-walk') base(el); }, 260);
      }
    } });
  };
  var pxScale = function (lane) { return parseFloat(getComputedStyle(lane).getPropertyValue('--s')) || 3; };

  // The forest trail: the hiker stays put while a far and a near layer of trees slide past (parallax).
  var NEAR = 600, FAR = 250;
  var forest = function (el, lane) {
    var near = lane.querySelector('.timo-near'), far = lane.querySelector('.timo-far');
    track(el, lane, function (p) {
      var s = pxScale(lane), snap = function (d) { return -Math.round(p * d / s) * s + 'px'; };
      if (near) near.style.backgroundPositionX = snap(NEAR);
      if (far) far.style.backgroundPositionX = snap(FAR);
    });
  };

  // The climb: up the mountain's trail to the summit, where he plants a flag and cheers.
  // The slope's numbers come from the CSS (tools/timo/build.py), which is also what the picture was drawn from.
  var climb = function (el, lane) {
    var st = lane.querySelector('.timo-stage'), top = false;
    var n = function (k) { return parseFloat(getComputedStyle(st).getPropertyValue(k)); };
    track(el, lane, function (p) {
      var s = pxScale(lane), f = n('--f'), t = n('--t'), r = n('--r'), x0 = n('--x0'), x1 = n('--x1');
      var x = Math.round(x0 + p * (x1 - x0));
      var y = x <= f ? 0 : x >= t ? r : Math.floor(r * (x - f) / (t - f) + .5);
      g.set(el, { x: (x - x0) * s, y: -y * s });
      var up = p > .985;
      if (up === top) return;
      top = up;
      if (up) { st.setAttribute('data-top', ''); set(el, 'hike-wave'); } else st.removeAttribute('data-top');
    }, 'top 40%');
  };
  // Created once landing.js has set up its pinned scenes (it does so when the fonts are ready): a trigger made
  // earlier would measure its start before the pins add their scroll length, and land thousands of pixels off.
  var setup = function () {
    hikers.forEach(function (el) {
      var lane = el.closest('.timo-lane');
      (lane.dataset.biome === 'climb' ? climb : forest)(el, lane);
    });
    ST.sort();
    ST.refresh();
  };
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(setup, setup); else setup();
  window.addEventListener('load', function () { ST.refresh(); });
})();
