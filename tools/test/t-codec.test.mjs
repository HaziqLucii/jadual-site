// Run with: node --test tools/test
// The fixtures are written by the app (lib/features/export/share_link.dart): `payload` is a link built by
// Dart and `expected` is what the app's own decoder reads from it. The page must read the same thing.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import zlib from 'node:zlib';

const require = createRequire(import.meta.url);
const codec = require('../../assets/t-codec.js');
const fixture = (n) => JSON.parse(readFileSync(new URL(`./fixtures/${n}.json`, import.meta.url), 'utf8'));
const pack = (data, header = 1) => {
  const c = zlib.deflateRawSync(Buffer.from(data), { dictionary: Buffer.from(codec.DICT0), level: 9 });
  return Buffer.concat([Buffer.from([header]), c]).toString('base64url');
};
const pad = (a) => [...a, ...Array.from({ length: 40 }, (_, i) => (i * 37 + 11) % 251)];
const reason = (p) => { try { codec.decode(p); return 'no error'; } catch (e) { return e.reason; } };

test('the dictionary is the one the app froze', () => {
  const d = Buffer.from(codec.DICT0);
  assert.equal(d.length, 785);
  let h = 0;
  for (const b of d) h = (h * 31 + b) & 0xffffff;
  assert.equal(h, 9056185);
});

for (const name of ['demo', 'edge']) {
  test(`${name}: reads exactly what the app's decoder reads`, () => {
    const f = fixture(name);
    assert.deepEqual(codec.decode(f.payload), f.expected);
  });
}

test('the edge fixture really covers the hard fields', () => {
  const e = codec.decode(fixture('edge').payload);
  assert.equal(e.semester.everyday, true);
  assert.equal(e.customColours.split(',').length, 8);
  assert.ok(e.slots.some((s) => s.date === '2027-01-18' && s.type === 'exam'));
  assert.ok(e.slots.some((s) => s.weekRule === 'chosen' && s.chosenWeeks.join() === '1,3,14,21'));
  assert.ok(e.subjects.some((s) => s.name.endsWith('✨')));
});

test('refuses what is not a timetable link', () => {
  assert.equal(reason(''), 'no link');
  assert.equal(reason('hello'), 'no link');
  assert.equal(reason('A'.repeat(30)), 'link version');
  assert.equal(reason(pack(pad([0, 0, 0]), 2)), 'link version');
  assert.equal(reason(pack(pad([0, 0, 0]), 0x11)), 'link dictionary');
  assert.equal(reason(pack(pad([0, 5, 0xff, 0xff, 0xff, 0xff, 0xff, 0xff]))), 'link content');
  assert.equal(reason(pack(pad([0, 1, 0xc3, 0x28, 0, 0, 0]))), 'link content');
  assert.equal(reason(pack(pad([0, 0, 0, 0xff, 0xff, 0xff, 0xff, 0x7f]))), 'link subjects');
});

test('a small payload cannot unpack to something huge', () => {
  const bomb = pack(new Uint8Array(256 * 1024 + 1000));
  assert.ok(bomb.length < 16 * 1024);
  assert.equal(reason(bomb), 'link too large');
});

test('truncated data is refused, never half-read', () => {
  const p = fixture('demo').payload;
  for (const cut of [30, 100, p.length - 8]) {
    assert.notEqual(reason(p.slice(0, cut)), 'no error', `cut at ${cut}`);
  }
});

test('the inflater agrees with zlib on stored, fixed and dynamic blocks', () => {
  const dict = Buffer.from(codec.DICT0);
  for (const n of [0, 1, 50, 700, 4000, 60000]) {
    const data = Buffer.from(Array.from({ length: n }, (_, i) => (i * 7 + (i >> 3) * 13) % (i % 5 ? 97 : 251)));
    for (const level of [0, 1, 6, 9]) {
      const c = zlib.deflateRawSync(data, { dictionary: dict, level });
      assert.deepEqual(Buffer.from(codec.inflateRaw(new Uint8Array(c), new Uint8Array(dict), 1 << 20)), data, `n=${n} level=${level}`);
    }
  }
});
