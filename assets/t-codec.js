/* Jadual share link codec 1, read side. Mirrors lib/features/export/share_link.dart in the app.
 * The dictionary below is frozen: it must equal shareLinkDictionary0 byte for byte (see tools/test).
 * No network, no analytics: the payload never leaves the browser. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.JadualCodec = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var DICT0 = "Introduction to,Fundamentals of,Principles of,Advanced,Applied,Mathematics,Computer,Science,Engineering,Programming,Database,Systems,Networks,Software,Data,Structures,Algorithms,English,Physics,Chemistry,Biology,Economics,Accounting,Management,Marketing,Statistics,Algebra,Calculus,Communication,Business,Law,History,Islamic,Moral,Physical,Education,Art,Design,Dr.,Prof.,Puan,Encik,Cik,Bapak,Ibu,Mr.,Ms.,Matematika,Bahasa,Indonesia,Melayu,Pendidikan,Kewarganegaraan,Sains,Komputer,Rekayasa,Sistem,Jaringan,Basis,Dewan,Bilik,Makmal,Ruang,Kelas,Lab,Hall,Room,Block,Level,Lecture,Tutorial,Practical,Seminar,Workshop,Studio,Gedung,Lantai,Monday,Tuesday,Wednesday,Thursday,Friday,Sem,Semester,Sem 1,Sem 2,2026/27,2027/28,CS,MA,EN,BM,PH,CH,BI,EC,AC,MG,ST,LW,IS,MPU,UNI,SC,ENG,KOM,MAT,FIS,KIM";
  var MAX_UNPACKED = 256 * 1024, MAX_SUBJECTS = 200, MAX_SLOTS = 2000, MAX_TEXT = 4000, MAX_CHOSEN = 21;
  var KINDS = ['lecture', 'tutorial', 'lab', 'exam', 'none'];
  var RULES = ['all', 'a', 'b', 'chosen'];

  function bad(reason) { var e = new Error(reason); e.reason = reason; return e; }

  /* Raw deflate with a preset dictionary (RFC 1951), after puff.c. Output is capped. */
  var LBASE = [3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258];
  var LEXT = [0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0];
  var DBASE = [1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577];
  var DEXT = [0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13];
  var ORDER = [16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15];

  function huff(lengths, n) {
    var count = new Array(16).fill(0), symbol = new Array(n), offs = new Array(16), i;
    for (i = 0; i < n; i++) count[lengths[i]]++;
    var left = 1;
    for (i = 1; i < 16; i++) { left <<= 1; left -= count[i]; if (left < 0) throw bad('link not packed'); }
    offs[1] = 0;
    for (i = 1; i < 15; i++) offs[i + 1] = offs[i] + count[i];
    for (i = 0; i < n; i++) if (lengths[i] !== 0) symbol[offs[lengths[i]]++] = i;
    return { count: count, symbol: symbol };
  }

  var FIXED_L, FIXED_D;
  function fixed() {
    if (FIXED_L) return;
    var l = [], i;
    for (i = 0; i < 144; i++) l.push(8);
    for (; i < 256; i++) l.push(9);
    for (; i < 280; i++) l.push(7);
    for (; i < 288; i++) l.push(8);
    FIXED_L = huff(l, 288);
    FIXED_D = huff(new Array(30).fill(5), 30);
  }

  function inflateRaw(src, dict, maxOut) {
    var pos = 0, bitbuf = 0, bitcnt = 0;
    var base = dict.length, out = new Uint8Array(base + 1024), len = base;
    out.set(dict, 0);
    function bits(need) {
      var val = bitbuf;
      while (bitcnt < need) {
        if (pos >= src.length) throw bad('link truncated');
        val |= src[pos++] << bitcnt; bitcnt += 8;
      }
      bitbuf = val >>> need; bitcnt -= need;
      return val & ((1 << need) - 1);
    }
    function decode(h) {
      var code = 0, first = 0, index = 0;
      for (var l = 1; l < 16; l++) {
        code |= bits(1);
        var count = h.count[l];
        if (code - count < first) return h.symbol[index + (code - first)];
        index += count; first += count; first <<= 1; code <<= 1;
      }
      throw bad('link not packed');
    }
    function put(b) {
      if (len - base >= maxOut) throw bad('link too large');
      if (len === out.length) { var o = new Uint8Array(out.length * 2); o.set(out); out = o; }
      out[len++] = b;
    }
    function codes(lc, dc) {
      for (;;) {
        var sym = decode(lc);
        if (sym < 256) put(sym);
        else if (sym === 256) return;
        else {
          sym -= 257;
          if (sym >= 29) throw bad('link not packed');
          var n = LBASE[sym] + bits(LEXT[sym]);
          var ds = decode(dc);
          if (ds >= 30) throw bad('link not packed');
          var dist = DBASE[ds] + bits(DEXT[ds]);
          if (dist > len) throw bad('link not packed');
          while (n--) put(out[len - dist]);
        }
      }
    }
    var last;
    do {
      last = bits(1);
      var type = bits(2);
      if (type === 0) {
        bitbuf = 0; bitcnt = 0;
        if (pos + 4 > src.length) throw bad('link truncated');
        var sl = src[pos] | (src[pos + 1] << 8), nl = src[pos + 2] | (src[pos + 3] << 8);
        if (sl !== (~nl & 0xffff)) throw bad('link not packed');
        pos += 4;
        if (pos + sl > src.length) throw bad('link truncated');
        while (sl--) put(src[pos++]);
      } else if (type === 1) {
        fixed(); codes(FIXED_L, FIXED_D);
      } else if (type === 2) {
        var nlen = bits(5) + 257, ndist = bits(5) + 1, ncode = bits(4) + 4, i;
        if (nlen > 286 || ndist > 30) throw bad('link not packed');
        var lengths = new Array(19).fill(0);
        for (i = 0; i < ncode; i++) lengths[ORDER[i]] = bits(3);
        var lencode = huff(lengths, 19);
        var all = [];
        while (all.length < nlen + ndist) {
          var sym = decode(lencode), prev = 0, rep;
          if (sym < 16) all.push(sym);
          else {
            if (sym === 16) { if (!all.length) throw bad('link not packed'); prev = all[all.length - 1]; rep = 3 + bits(2); }
            else if (sym === 17) rep = 3 + bits(3);
            else rep = 11 + bits(7);
            if (all.length + rep > nlen + ndist) throw bad('link not packed');
            while (rep--) all.push(prev);
          }
        }
        if (all[256] === 0) throw bad('link not packed');
        codes(huff(all.slice(0, nlen), nlen), huff(all.slice(nlen), ndist));
      } else throw bad('link not packed');
    } while (!last);
    return out.subarray(base, len);
  }

  function b64urlToBytes(s) {
    var t = s.replace(/-/g, '+').replace(/_/g, '/');
    while (t.length % 4) t += '=';
    var bin;
    try { bin = atob(t); } catch (e) { throw bad('link encoding'); }
    var b = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) b[i] = bin.charCodeAt(i);
    return b;
  }

  function Reader(b) { this.b = b; this.i = 0; }
  Reader.prototype.byte = function () { if (this.i >= this.b.length) throw bad('link truncated'); return this.b[this.i++]; };
  Reader.prototype.varint = function () {
    var n = 0;
    for (var shift = 0; shift <= 28; shift += 7) {
      var x = this.byte();
      n += (x & 0x7f) * Math.pow(2, shift);
      if ((x & 0x80) === 0) return n;
    }
    throw bad('link number');
  };
  Reader.prototype.str = function () {
    var n = this.varint();
    if (n > MAX_TEXT || this.i + n > this.b.length) throw bad('link text');
    var s;
    try { s = new TextDecoder('utf-8', { fatal: true }).decode(this.b.subarray(this.i, this.i + n)); }
    catch (e) { throw bad('link content'); }
    this.i += n;
    return s;
  };

  function two(n) { return (n < 10 ? '0' : '') + n; }
  function isoDate(days) {
    var d = new Date(Date.UTC(2000, 0, 1) + days * 86400000);
    return d.getUTCFullYear() + '-' + two(d.getUTCMonth() + 1) + '-' + two(d.getUTCDate());
  }

  /* payload (base64url, no padding) -> the app's export object (format jadual, version 5). */
  function decode(payload) {
    if (typeof payload !== 'string' || !/^[A-Za-z0-9_-]{20,}$/.test(payload)) throw bad('no link');
    var bytes = b64urlToBytes(payload);
    if (!bytes.length) throw bad('link empty');
    if ((bytes[0] & 0x0f) !== 1) throw bad('link version');
    if ((bytes[0] >> 4) !== 0) throw bad('link dictionary');
    var dict = new TextEncoder().encode(DICT0);
    var r = new Reader(inflateRaw(bytes.subarray(1), dict, MAX_UNPACKED));

    var flags = r.byte(), name = r.str(), start = isoDate(r.varint());
    var colours = (flags & 4) ? r.str() : null;
    var nSubs = r.varint();
    if (nSubs > MAX_SUBJECTS) throw bad('link subjects');
    var subjects = [];
    for (var i = 0; i < nSubs; i++) {
      subjects.push({ id: 's' + i.toString(36), name: r.str(), code: r.str(), lecturer: r.str(), highlighter: r.byte(), sortOrder: r.varint() });
    }
    var nSlots = r.varint();
    if (nSlots > MAX_SLOTS) throw bad('link slots');
    var slots = [];
    for (var j = 0; j < nSlots; j++) {
      var first = r.varint(), packed = r.byte(), startMin = r.varint(), endMin = startMin + r.varint(), room = r.str();
      var rule = RULES[packed >> 6], weeks = [];
      if (rule === 'chosen') {
        var n = r.varint();
        if (n > MAX_CHOSEN) throw bad('link weeks');
        for (var k = 0; k < n; k++) weeks.push(r.byte());
      }
      var date = (first % 2 === 1) ? isoDate(r.varint()) : null;
      var subject = Math.floor(first / 2);
      if (subject >= nSubs) throw bad('link subject ref');
      var slot = { id: 'c' + j.toString(36), subjectId: 's' + subject.toString(36), day: packed & 7, startMin: startMin, endMin: endMin, room: room, type: KINDS[(packed >> 3) & 7] || 'none', weekRule: rule, chosenWeeks: weeks };
      if (date) slot.date = date;
      slots.push(slot);
    }
    var out = { format: 'jadual', version: 5, semester: { name: name, startDate: start, abWeeks: (flags & 1) !== 0, everyday: (flags & 2) !== 0 } };
    if (colours !== null) out.customColours = colours;
    out.subjects = subjects; out.slots = slots;
    return out;
  }

  return { decode: decode, inflateRaw: inflateRaw, DICT0: DICT0 };
});
