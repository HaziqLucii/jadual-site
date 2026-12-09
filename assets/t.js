/* The page a friend opens from a Jadual timetable link. The timetable is read and drawn in the browser:
 * it sits after # in the address, so it is never sent to the site. Every piece of timetable text is set with
 * textContent, never innerHTML: the link is written by strangers. */
(function () {
  'use strict';
  var PKG = 'io.github.haziqlucii.jadual';
  var PLAY = 'https://play.google.com/store/apps/details?id=' + PKG + '&referrer=utm_source%3Dshare_link%26utm_medium%3Dpage';
  var PALETTE = ['#FFE45C','#FF94C2','#9FE8C8','#8EC5FF','#FFB070','#E8836F','#B5CF84','#5FC2B8','#3FECFE','#EED598','#E4BEF8','#FFAAB0','#F6B193','#8EA8FA','#DE91D5','#ACB05B'];
  var DAYS = {
    en: ['MON','TUE','WED','THU','FRI','SAT','SUN'],
    ms: ['ISN','SEL','RAB','KHA','JUM','SAB','AHD'],
    id: ['SEN','SEL','RAB','KAM','JUM','SAB','MIN']
  };
  var T = {
    en: {
      title: 'A friend shared their timetable on Jadual', kick: 'A friend shared their timetable',
      meta: function (s, c) { return plural(s, 'subject', 'subjects') + ' · ' + plural(c, 'class', 'classes'); },
      weeks: 'Weeks A and B', tabs: ['Week A', 'Week B'], chosen: 'chosen weeks',
      dates: 'Exams and dates', subjects: 'Subjects',
      open: 'Open in Jadual', play: 'Get it on Google Play', file: 'Download the file instead',
      desktop: 'Open this link on your Android phone to add the timetable to Jadual.',
      help: 'No Jadual yet? Install it, then tap this link again. Or open Jadual and choose Paste a timetable link when you set up.',
      privacy: 'Your browser shows this timetable. Jadual’s website never receives it. Anyone with this link can read it.',
      bad: 'This link is broken, cut short, or made by a newer version of Jadual. Ask your friend to send it again, or update Jadual.',
      empty: 'Open a timetable link to see it here.', grid: 'Week timetable',
      oth: {
        title: 'A friend shared their routine on Jadual', kick: 'A friend shared their routine',
        meta: function (s, c) { return plural(s, 'activity', 'activities') + ' · ' + plural(c, 'session', 'sessions'); },
        dates: 'Dates', subjects: 'Activities',
        privacy: 'Your browser shows this routine. Jadual’s website never receives it. Anyone with this link can read it.'
      }
    },
    ms: {
      title: 'Seorang rakan berkongsi jadualnya di Jadual', kick: 'Seorang rakan berkongsi jadualnya',
      meta: function (s, c) { return s + ' subjek · ' + c + ' kelas'; },
      weeks: 'Minggu A dan B', tabs: ['Minggu A', 'Minggu B'], chosen: 'minggu tertentu',
      dates: 'Peperiksaan dan tarikh', subjects: 'Subjek',
      open: 'Buka dalam Jadual', play: 'Dapatkan di Google Play', file: 'Atau muat turun fail',
      desktop: 'Buka pautan ini di telefon Android anda untuk menambahnya ke Jadual.',
      help: 'Belum ada aplikasi Jadual? Pasang dahulu, kemudian ketik pautan ini sekali lagi. Atau buka Jadual dan pilih Tampal pautan jadual semasa mula-mula guna.',
      privacy: 'Pelayar anda yang memaparkan jadual ini. Laman web Jadual tidak pernah menerimanya. Sesiapa yang ada pautan ini boleh melihatnya.',
      bad: 'Pautan ini rosak, terpotong atau dibuat dengan versi Jadual yang lebih baharu. Minta rakan anda hantar semula, atau kemas kini Jadual.',
      empty: 'Buka pautan jadual untuk melihatnya di sini.', grid: 'Jadual mingguan',
      oth: {
        title: 'Seorang rakan berkongsi rutinnya di Jadual', kick: 'Seorang rakan berkongsi rutinnya',
        meta: function (s, c) { return s + ' aktiviti · ' + c + ' sesi'; },
        dates: 'Tarikh', subjects: 'Aktiviti',
        privacy: 'Pelayar anda yang memaparkan rutin ini. Laman web Jadual tidak pernah menerimanya. Sesiapa yang ada pautan ini boleh melihatnya.'
      }
    },
    id: {
      title: 'Seorang teman membagikan jadwalnya di Jadual', kick: 'Seorang teman membagikan jadwalnya',
      meta: function (s, c) { return s + ' mata kuliah · ' + c + ' kelas'; },
      weeks: 'Minggu A dan B', tabs: ['Minggu A', 'Minggu B'], chosen: 'minggu tertentu',
      dates: 'Ujian dan tanggal', subjects: 'Mata kuliah',
      open: 'Buka di Jadual', play: 'Dapatkan di Google Play', file: 'Unduh file saja',
      desktop: 'Buka tautan ini di ponsel Android kamu untuk menambahkan jadwal ke Jadual.',
      help: 'Belum punya Jadual? Pasang dulu, lalu ketuk tautan ini lagi. Atau buka Jadual dan pilih Tempel tautan jadwal saat pertama kali dibuka.',
      privacy: 'Jadwal ini ditampilkan langsung di browser kamu. Situs Jadual tidak pernah menerima jadwalnya. Siapa pun yang punya tautan ini bisa membacanya.',
      bad: 'Tautan ini rusak, terpotong, atau dibuat dari versi Jadual yang lebih baru. Minta temanmu mengirim ulang, atau perbarui Jadual.',
      empty: 'Buka tautan jadwal untuk melihatnya di sini.', grid: 'Jadwal mingguan',
      oth: {
        title: 'Seorang teman membagikan rutinitasnya di Jadual', kick: 'Seorang teman membagikan rutinitasnya',
        meta: function (s, c) { return s + ' kegiatan · ' + c + ' sesi'; },
        dates: 'Tanggal', subjects: 'Kegiatan',
        privacy: 'Rutinitas ini ditampilkan langsung di browser kamu. Situs Jadual tidak pernah menerimanya. Siapa pun yang punya tautan ini bisa membacanya.'
      }
    }
  };
  function plural(n, one, many) { return n + ' ' + (n === 1 ? one : many); }
  /* The words for the open link: a weekly routine has activities and sessions, not subjects and classes. */
  function words() {
    var base = T[lang], out = {}, k;
    for (k in base) out[k] = base[k];
    if (model && model.semester.everyday) for (k in base.oth) out[k] = base.oth[k];
    return out;
  }

  var $ = function (id) { return document.getElementById(id); };
  var lang = pickLang(), model = null, week = 'a', payload = '', android = /Android/i.test(navigator.userAgent);

  function pickLang() {
    var l = ((navigator.languages && navigator.languages[0]) || navigator.language || 'en').toLowerCase();
    return l.indexOf('ms') === 0 ? 'ms' : (l.indexOf('id') === 0 || l.indexOf('in') === 0) ? 'id' : 'en';
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function clear(n) { while (n.firstChild) n.removeChild(n.firstChild); }
  function hhmm(m) { return (m < 600 ? '0' : '') + Math.floor(m / 60) + ':' + (m % 60 < 10 ? '0' : '') + (m % 60); }
  function initials(s) { return s.split(/\s+/).filter(Boolean).slice(0, 2).map(function (w) { return w.charAt(0).toUpperCase(); }).join(''); }

  function colourOf(h) {
    var custom = model.customColours ? model.customColours.split(',') : [];
    var c = h >= 8 && custom[h - 8] ? '#' + custom[h - 8] : PALETTE[h] || PALETTE[0];
    return /^#[0-9a-fA-F]{6}$/.test(c) ? c : PALETTE[0];
  }
  function textOn(hex) {
    var r = parseInt(hex.slice(1, 3), 16), g = parseInt(hex.slice(3, 5), 16), b = parseInt(hex.slice(5, 7), 16);
    return (0.299 * r + 0.587 * g + 0.114 * b) < 140 ? '#ffffff' : '#1b2233';
  }
  function subjectOf(id) { for (var i = 0; i < model.subjects.length; i++) if (model.subjects[i].id === id) return model.subjects[i]; return null; }

  function applyStrings() {
    var t = words();
    document.documentElement.lang = lang;
    document.title = t.title;
    $('play').textContent = t.play; $('open').textContent = t.open; $('file').textContent = t.file;
    $('help').textContent = (model && !android ? t.desktop + ' ' : '') + t.help; $('privacy').textContent = t.privacy;
    $('bad').textContent = t.bad;
    var b = document.querySelectorAll('.t-lang button');
    for (var i = 0; i < b.length; i++) b[i].setAttribute('aria-pressed', b[i].getAttribute('data-lang') === lang ? 'true' : 'false');
    if (model) render();
  }

  function render() {
    var t = words(), weekly = [], dated = [], i;
    for (i = 0; i < model.slots.length; i++) (model.slots[i].date ? dated : weekly).push(model.slots[i]);
    $('kick').textContent = t.kick;
    $('title').textContent = model.semester.name;
    $('meta').textContent = t.meta(model.subjects.length, model.slots.length) + (model.semester.abWeeks ? ' · ' + t.weeks : '');
    $('ok').hidden = false; $('bad').hidden = true;

    var tabs = $('tabs'); clear(tabs);
    tabs.hidden = !model.semester.abWeeks;
    if (model.semester.abWeeks) {
      ['a', 'b'].forEach(function (k, n) {
        var bt = el('button', null, t.tabs[n]); bt.type = 'button';
        bt.setAttribute('aria-pressed', week === k ? 'true' : 'false');
        bt.onclick = function () { week = k; render(); };
        tabs.appendChild(bt);
      });
    }

    var shown = weekly.filter(function (s) { return !model.semester.abWeeks || s.weekRule !== (week === 'a' ? 'b' : 'a'); });
    var maxDay = 4; shown.forEach(function (s) { if (s.day > maxDay) maxDay = s.day; });
    var nd = maxDay + 1, from = 8 * 60, to = 17 * 60;
    if (shown.length) {
      from = Math.floor(Math.min.apply(null, shown.map(function (s) { return s.startMin; })) / 60) * 60;
      to = Math.ceil(Math.max.apply(null, shown.map(function (s) { return s.endMin; })) / 60) * 60;
      if (to - from < 180) to = from + 180;
    }
    var PX = 40, grid = $('grid'), days = $('days'); clear(grid); clear(days);
    days.style.gridTemplateColumns = 'repeat(' + nd + ',1fr)';
    for (i = 0; i < nd; i++) days.appendChild(el('div', null, DAYS[lang][i]));
    grid.style.height = ((to - from) / 60 * PX) + 'px';
    grid.setAttribute('aria-label', t.grid);
    grid.className = 't-grid' + (nd > 5 ? ' wide' : '');
    for (var h = from; h <= to; h += 60) {
      var y = (h - from) / 60 * PX;
      var ln = el('div', 't-hline'); ln.style.top = y + 'px'; grid.appendChild(ln);
      if (h < to) { var hr = el('div', 't-hours', String(h / 60)); hr.style.top = (y - 6) + 'px'; grid.appendChild(hr); }
    }
    shown.forEach(function (s) {
      var sub = subjectOf(s.subjectId); if (!sub) return;
      var b = el('div', 't-blk'), hgt = (s.endMin - s.startMin) / 60 * PX - 2;
      b.style.left = (s.day * 100 / nd + .4) + '%'; b.style.width = (100 / nd - .8) + '%';
      b.style.top = ((s.startMin - from) / 60 * PX) + 'px'; b.style.height = hgt + 'px';
      var bg = colourOf(sub.highlighter);
      b.style.background = bg; b.style.color = textOn(bg);
      b.appendChild(el('span', null, sub.code || initials(sub.name)));
      if (hgt >= 34) b.appendChild(el('small', null, hhmm(s.startMin) + (s.weekRule === 'chosen' ? ' · ' + t.chosen : '')));
      grid.appendChild(b);
    });
    $('week').hidden = false;

    var dl = $('dates'); clear(dl);
    dated.sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : a.startMin - b.startMin; });
    dated.forEach(function (s) {
      var sub = subjectOf(s.subjectId), li = el('li'), sw = el('i', 't-sw'); sw.style.background = sub ? colourOf(sub.highlighter) : PALETTE[0];
      var tx = el('div'); tx.appendChild(el('b', null, s.date + ' ' + hhmm(s.startMin) + '-' + hhmm(s.endMin)));
      tx.appendChild(document.createElement('br'));
      tx.appendChild(el('span', null, (sub ? sub.name : '') + (s.room ? ' · ' + s.room : '')));
      li.appendChild(sw); li.appendChild(tx); dl.appendChild(li);
    });
    $('dates-wrap').hidden = !dated.length; $('dates-h').textContent = t.dates;

    var sl = $('subs'); clear(sl);
    model.subjects.forEach(function (s) {
      var li = el('li'), sw = el('i', 't-sw'); sw.style.background = colourOf(s.highlighter);
      var tx = el('div'); tx.appendChild(el('b', null, s.name));
      var more = [s.code, s.lecturer].filter(Boolean).join(' · ');
      if (more) { tx.appendChild(document.createElement('br')); tx.appendChild(el('span', null, more)); }
      li.appendChild(sw); li.appendChild(tx); sl.appendChild(li);
    });
    $('subs-wrap').hidden = !model.subjects.length; $('subs-h').textContent = t.subjects;
  }

  function slug(n) { var s = n.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, ''); return 'jadual-' + (s || 'timetable') + '.jadual'; }
  function download() {
    try {
      var blob = new Blob([JSON.stringify(model)], { type: 'application/json' });
      var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = slug(model.semester.name);
      document.body.appendChild(a); a.click(); document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    } catch (e) { /* some in-app browsers cannot save a file */ }
  }

  function start() {
    var langs = document.querySelectorAll('.t-lang button');
    for (var i = 0; i < langs.length; i++) langs[i].onclick = function () { lang = this.getAttribute('data-lang'); applyStrings(); };
    payload = (location.hash || '').replace(/^#/, '');
    try {
      model = window.JadualCodec.decode(payload);
    } catch (e) {
      model = null;
      applyStrings();
      $('bad').textContent = T[lang][payload ? 'bad' : 'empty'];
      $('bad').hidden = false; $('ok').hidden = true; $('week').hidden = true; $('privacy').hidden = true;
      return;
    }
    var open = $('open');
    if (android) {
      open.hidden = false;
      open.href = 'intent://t/' + payload + '#Intent;scheme=jadual;package=' + PKG + ';S.browser_fallback_url=' + encodeURIComponent(PLAY) + ';end';
    }
    $('file').hidden = false; $('file').onclick = download;
    applyStrings();
  }
  start();
})();
