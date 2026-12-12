"""Builds index.html, ms/index.html and id/index.html.

The markup and the copy are ported from the Claude Design file
`design/Jadual Paper Landing.dc.html` in the app repo. Every phone, widget
and wallpaper is a real screenshot from the app (assets/screens/). The
Malay and Indonesian copy is the design's own, written separately per
language; edit the three dicts in C together.

Run: python3 tools/build.py
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://haziqlucii.github.io/jadual-site/'
CONTACT = 'jadual.support.app@gmail.com'
TIKTOK = 'https://www.tiktok.com/@itsjadual.app'
YOUTUBE = 'https://www.youtube.com/@jadualapp'
STORE = 'https://play.google.com/store/apps/details?id=io.github.haziqlucii.jadual'
STORE_SITE = STORE + '&referrer=utm_source%3Dsite%26utm_medium%3Dlanding'

HL = {'ds': '#8EC5FF', 'la': '#FFE45C', 'cn': '#9FE8C8', 'db': '#FF94C2',
      'ti': '#B5CF84', 'en': '#FFB070', 'se': '#E8836F'}
SUB = {'ds': 'CS201', 'la': 'MA202', 'cn': 'CS210', 'db': 'CS230',
       'ti': 'MPU3123', 'en': 'EN110', 'se': 'CS250'}
# The design's 7-day figure: Wed CS250 moved to 13:00 (index 8, outlined, its
# old place dashed), Tue CS201 and CS230 side by side (indices 5 and 15).
RAW = [('ds', 0, 480, 590, 'DK 3'), ('la', 0, 600, 710, 'DK 5'), ('cn', 0, 840, 950, 'BK 2'),
       ('db', 1, 540, 650, 'DK 1'), ('en', 1, 660, 770, 'BT 4'), ('ds', 1, 840, 950, 'MK 2'),
       ('la', 2, 480, 590, 'BT 2'), ('ti', 2, 600, 710, 'DSP'), ('se', 2, 780, 890, 'DK 4'),
       ('cn', 3, 480, 590, 'BT 3'), ('se', 3, 600, 770, 'MK 1'), ('ds', 3, 840, 950, 'BT 1'),
       ('db', 4, 480, 590, 'BT 5'), ('en', 4, 600, 710, 'DK 2'), ('cn', 4, 900, 1010, 'MK 3'),
       ('db', 1, 900, 1010, 'BT 1')]
SOLO = ['Graph', 'Graph dark', 'Ledger', 'Kraft', 'Washi', 'Ulangkaji', 'Arang']
KOPI = ['Kopitiam', 'Marmar', 'Jubin', 'Papan menu']
PAPER_COLOUR = {'Graph': '#f3f1e5', 'Graph dark': '#151925', 'Ledger': '#fafbf6', 'Kraft': '#d8c49f', 'Washi': '#f8f2fc',
                'Ulangkaji': '#14192c', 'Arang': '#0d0d0f', 'Kopitiam': '#ebe4d2', 'Marmar': '#ebeae5', 'Jubin': '#eee6d1',
                'Papan menu': '#204033'}
PAPER_TINT = {'Graph': '#ece8d6', 'Graph dark': '#cfd6e6', 'Ledger': '#e9ece0', 'Kraft': '#e6d3ab', 'Washi': '#ecdcf4',
              'Ulangkaji': '#d3d6ec', 'Arang': '#dcdad6', 'Kopitiam': '#e8dcc0', 'Marmar': '#dcdcd8', 'Jubin': '#e6dcc2',
              'Papan menu': '#cfe0d4'}
# The app icon in the nav, from the design (a timetable of highlighter blocks).
LOGO = ('<span aria-hidden="true" style="position:relative;display:inline-block;width:34px;height:34px;border-radius:8px;overflow:hidden;flex:none;'
        'background-color:#141922;background-image:linear-gradient(rgba(96,120,190,.14) 1px,transparent 1px),linear-gradient(90deg,rgba(96,120,190,.14) 1px,transparent 1px);'
        'background-size:2.83px 2.83px">' + ''.join(
            f'<span style="position:absolute;left:{l}%;top:{t}%;width:{w}%;height:{h}%;background:{c};border-radius:2px;transform:rotate({r}deg)"></span>'
            for l, t, w, h, c, r in ((37.04, 25.93, 37.04, 10.19, '#FFE45C', -2), (58.33, 37.96, 13.89, 16.67, '#8EC5FF', 0),
                                     (58.33, 56.48, 13.89, 12.96, '#FF94C2', 0), (40.74, 66.67, 15.74, 11.11, '#9FE8C8', 1),
                                     (28.7, 57.41, 10.19, 11.11, '#FFB070', 0))) + '</span>')

C = {
 'en': dict(
  htmlLang='en', crossed='Crossed out, on purpose.', todayAlt='Today', title='Jadual: your weekly timetable, on your home and lock screen',
  desc='Jadual is a weekly timetable app for Android, made for work and classes. Type your timetable once and see it as widgets and as a lock screen wallpaper. Offline, no account, no ads. English, Malay, Indonesian.',
  navWall='Wallpaper', navWid='Widgets', getApp='Get the app',
  navPlay='Playbook', playLine='The free illustrated guide (PDF)', newTag='NEW', followLbl='Follow', 
  kicker='Android weekly timetable · Offline · EN / BM / ID', tagline='Type your timetable once. See it everywhere.',
  heroP='On your home screen as a widget, and on your lock screen as a wallpaper drawn around your clock. For your work week, your classes, the gym, whatever your week is made of. No account, no cloud, no ads.',
  getOn='GET IT ON', watch='Watch a week fill in ↓', followOn='FOLLOW ON', watchOn='WATCH ON', fig='Fig.', swRoutine='Weekly routine', swUni='University or school', 
  q1='Question 1.', q2='Question 2.', q3='Question 3.', 
  of16='of 16 slots · 7 subjects', weekTitle='Week 7',
  r1k='Or a weekly routine.',
  r1p='Work hours, gym days, a side project: anything that repeats each week. Add it once, with no semesters or subject codes to set up. One-off events fit in too, and with Pro your phone calendar shows up alongside.',
  days7=['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
  overlap='Tue: CS201 and CS230 overlap by 50 min.', moved='Class updated. Tap to undo.',
  h2='Where do I need to be next?',
  p2='Today answers it in two seconds: the class you are in and how long it has left, the next one and when it starts, and the free periods in between, including the long Friday break.',
  h3='Why open an app to see your day?',
  p3='The lock screen is the one you look at most, so Jadual draws your day on it: around the clock and icons, never under them. Pick Today for the morning or Tomorrow for the night before, then a paper, or your own photo. With Pro it redraws at 06:00 and whenever your timetable changes.',
  wallT=[('Check the time. See your day.', 'Today · Graph'), ('Pack tonight for tomorrow.', 'Tomorrow · Jubin · Pro paper'), ('Your own photo behind it.', 'Today · your photo · Exam countdown · Pro')],
  h4='Twelve widgets, in your theme.',
  p4='Today at 4×2 is free. Pro adds eleven more: Next class, Week, Next exam, Exam strip, Exams, Due, To-do, Latest notes, Revise, Pinned note and Quick note. All of them follow the theme you pick.',
  widK='The Today widget on three papers',
  h5='Jadual Papers.',
  p5lead='Other apps call them themes. We call them papers, because that is what they are: something to write your week on.',
  paperNote='Eleven papers. Two free.', psNext='Next paper', 
  free='Free', examSeason='Pro · exam season',
  pk='Free, and Pro.', ph='The timetable is free for good.', proCol='Pro adds',
  freeRows=['Today and Week, with A/B weeks', 'University or weekly routine', 'Class and activity reminders', 'Assignments, with due times and reminders', 'Wallpaper: Today or Tomorrow',
            'Graph and Graph dark', 'Today widget, 4×2', 'Export and import a .jadual file', 'Auto backup to a folder'],
  proRows=['Wallpaper: Whole week and Next class', 'Nine more papers, or your own photo', 'Presets, and a separate home screen',
           'Exam countdown line and evening-before reminder', 'Redrawn at 06:00 and after every change', 'Eleven more widgets', 'Notes with Drawing, highlights and templates', 'Eight more highlighter colours, and your own', 'Semester archive'],
  priceLine='Jadual Pro is a Semester Pass for 6 months, with a 7-day free trial if you are new, or Lifetime. Google Play shows the price in your currency.',
  freeOn='Free on Google Play', fw0='Type', fw1='it', fw2='once.',
  foot='Android · No account · Your timetable stays on your phone',
  privacy='Privacy', terms='Terms', contact='Contact',
  sep=':', days=['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], types=['Tutorial', 'Lecture', 'Lab'],
  now='Now · 32 min left', next='Next · in 3 h 42 min',
  # '200+' installs: Console showed 216 new users 13-22 Oct 2026 (Play lists '100+'); bump at 300 or when Play shows 500+
  facts=[('Free tier, no expiry', 'Free for good'), ('Data stays on phone', 'Yours alone'), ('On your lock screen', 'Already there'), ('Installs on Google Play', '200+')],
  nos=[('An account', 'Open it and type'), ('The cloud', 'Stored on this phone'), ('Ads', ''),
       ('Social feeds', 'Your timetable stays yours'), ('Trackers', 'No analytics, no ad IDs')],
  shot='Screenshot from the app'),
 'ms': dict(
  htmlLang='ms', crossed='Dipangkah, dengan sengaja.', todayAlt='Hari ini', title='Jadual: jadual mingguan anda, di skrin utama dan skrin kunci',
  desc='Jadual ialah aplikasi jadual mingguan Android untuk kerja dan kelas. Taip jadual anda sekali dan lihat sebagai widget dan sebagai latar skrin kunci. Luar talian, tiada akaun, tiada iklan.',
  navWall='Latar skrin', navWid='Widget', getApp='Dapatkan apl',
  navPlay='Playbook', playLine='Panduan bergambar percuma (PDF)', newTag='BARU', followLbl='Ikuti', 
  kicker='Jadual mingguan Android · Luar talian · EN / BM / ID', tagline='Taip jadual anda sekali. Lihat di mana-mana.',
  heroP='Di skrin utama sebagai widget, dan di skrin kunci sebagai latar skrin yang dilukis di sekitar jam anda. Untuk minggu kerja anda, kelas anda, gim, apa sahaja yang mengisi minggu anda. Tiada akaun, tiada awan, tiada iklan.',
  getOn='DAPATKANNYA DI', watch='Lihat jadual seminggu terisi ↓', followOn='IKUTI DI', watchOn='TONTON DI', fig='Rajah', swRoutine='Rutin mingguan', swUni='Universiti atau sekolah', 
  q1='Soalan 1.', q2='Soalan 2.', q3='Soalan 3.', 
  of16='daripada 16 slot · 7 subjek', weekTitle='Minggu 7',
  r1k='Atau rutin mingguan.',
  r1p='Waktu kerja, hari ke gim, projek sampingan: apa sahaja yang berulang setiap minggu. Tambah sekali, tanpa perlu sediakan semester atau kod subjek. Acara sekali sahaja pun boleh ditambah, dan dengan Pro, kalendar telefon anda turut dipaparkan di sini.',
  days7=['Isn', 'Sel', 'Rab', 'Kha', 'Jum', 'Sab', 'Ahd'],
  overlap='Sel: CS201 dan CS230 bertindih 50 min.', moved='Kelas dikemas kini. Ketik untuk batal.',
  h2='Ke mana saya perlu pergi seterusnya?',
  p2='Hari ini menjawabnya dalam dua saat: kelas yang sedang anda hadiri dan berapa lama lagi, kelas seterusnya dan bila ia bermula, serta waktu kosong di antaranya, termasuk rehat panjang hari Jumaat.',
  h3='Kenapa perlu buka aplikasi untuk lihat hari anda?',
  p3='Skrin kunci ialah skrin yang paling kerap anda pandang, jadi Jadual melukis hari anda di situ: di sekitar jam dan ikon, tidak di bawahnya. Pilih Hari ini untuk waktu pagi atau Esok untuk malam sebelumnya, kemudian kertas, atau foto anda sendiri. Dengan Pro, ia dilukis semula pada 06:00 dan setiap kali jadual waktu anda berubah.',
  wallT=[('Semak jam. Nampak hari anda.', 'Hari ini · Graph'), ('Sediakan beg malam ini untuk esok.', 'Esok · Jubin · kertas Pro'), ('Foto anda sendiri di belakangnya.', 'Hari ini · foto anda · Kiraan peperiksaan · Pro')],
  h4='Dua belas widget, dalam tema anda.',
  p4='Hari ini pada 4×2 percuma. Pro menambah sebelas lagi: Kelas seterusnya, Minggu, Peperiksaan seterusnya, Jalur peperiksaan, Peperiksaan (senarai), Tarikh akhir, Senarai tugas, Nota terkini, Ulang kaji, Nota disemat dan Nota pantas. Semuanya mengikut tema pilihan anda.',
  widK='Widget Hari ini pada tiga kertas',
  h5='Jadual Papers.',
  p5lead='Aplikasi lain memanggilnya tema. Kami memanggilnya kertas, kerana itulah gunanya: tempat untuk menulis minggu anda.',
  paperNote='Sebelas kertas. Dua percuma.', psNext='Kertas seterusnya', 
  free='Percuma', examSeason='Pro · musim peperiksaan',
  pk='Percuma, dan Pro.', ph='Jadual waktu anda percuma selamanya.', proCol='Pro menambah',
  freeRows=['Hari ini dan Minggu, dengan minggu A/B', 'Universiti atau rutin mingguan', 'Peringatan kelas dan aktiviti', 'Tugasan, dengan tarikh akhir dan peringatan', 'Latar skrin: Hari ini atau Esok',
            'Graph dan Graph dark', 'Widget Hari ini, 4×2', 'Eksport dan import fail .jadual', 'Sandaran automatik ke folder'],
  proRows=['Latar skrin: Seluruh minggu dan Kelas seterusnya', 'Sembilan kertas lagi, atau foto anda sendiri', 'Pratetap, dan reka bentuk lain untuk skrin utama',
           'Baris kiraan peperiksaan dan peringatan malam sebelumnya', 'Dilukis semula pada 06:00 dan selepas setiap perubahan', 'Sebelas widget lagi', 'Nota dengan Lukisan, serlahan dan templat', 'Lapan warna penanda lagi, dan warna anda sendiri', 'Arkib semester'],
  priceLine='Jadual Pro ialah Pas Semester untuk 6 bulan, dengan percubaan percuma 7 hari untuk pengguna baharu, atau Seumur hidup. Google Play menunjukkan harga dalam mata wang anda.',
  freeOn='Percuma di Google Play', fw0='Taip', fw1='sekali', fw2='sahaja.',
  foot='Android · Tiada akaun · Jadual anda kekal di telefon anda',
  privacy='Privasi', terms='Terma', contact='Hubungi',
  sep=':', days=['Isn', 'Sel', 'Rab', 'Kha', 'Jum'], types=['Tutorial', 'Kuliah', 'Makmal'],
  now='Kini · 32 min lagi', next='Seterusnya · dalam 3 j 42 min',
  facts=[('Versi percuma, tiada had', 'Percuma kekal'), ('Data kekal di telefon', 'Anda sahaja'), ('Di skrin kunci anda', 'Sudah menunggu'), ('Pemasangan di Google Play', '200+')],
  nos=[('Akaun', 'Buka dan terus taip'), ('Awan', 'Disimpan di telefon ini'), ('Iklan', ''),
       ('Suapan sosial', 'Jadual anda milik anda'), ('Penjejak', 'Tiada analitik, tiada ID iklan')],
  shot='Tangkapan skrin daripada aplikasi'),
 'id': dict(
  htmlLang='id', crossed='Dicoret, dengan sengaja.', todayAlt='Hari ini', title='Jadual: jadwal mingguanmu, di layar utama dan layar kunci',
  desc='Jadual adalah aplikasi jadwal mingguan Android untuk kerja dan kuliah. Ketik jadwalmu sekali dan lihat sebagai widget dan wallpaper layar kunci. Luring, tanpa akun, tanpa iklan.',
  navWall='Wallpaper', navWid='Widget', getApp='Unduh',
  navPlay='Playbook', playLine='Panduan bergambar gratis (PDF)', newTag='BARU', followLbl='Ikuti', 
  kicker='Jadwal mingguan Android · Luring · EN / BM / ID', tagline='Ketik jadwalmu sekali. Lihat di mana saja.',
  heroP='Di layar utama sebagai widget, dan di layar kunci sebagai wallpaper yang digambar di sekitar jammu. Untuk minggu kerjamu, jadwal kelasmu, gym, apa pun isi mingguanmu. Tanpa akun, tanpa cloud, tanpa iklan.',
  getOn='TERSEDIA DI', watch='Lihat jadwal seminggu terisi ↓', followOn='IKUTI DI', watchOn='TONTON DI', fig='Gambar', swRoutine='Rutinitas mingguan', swUni='Kampus atau sekolah', 
  q1='Soal 1.', q2='Soal 2.', q3='Soal 3.', 
  of16='dari 16 slot · 7 mata kuliah', weekTitle='Minggu 7',
  r1k='Atau rutinitas mingguan.',
  r1p='Jam kerja, hari gym, proyek sampingan: apa pun yang berulang tiap minggu. Tambahkan sekali saja, tanpa perlu mengatur semester atau kode mata kuliah. Acara sekali jalan juga bisa masuk, dan dengan Pro, kalender ponselmu ikut tampil di sini.',
  days7=['Sen', 'Sel', 'Rab', 'Kam', 'Jum', 'Sab', 'Min'],
  overlap='Sel: CS201 dan CS230 bentrok 50 mnt.', moved='Jadwal diperbarui. Ketuk untuk membatalkan.',
  h2='Ke mana aku harus pergi berikutnya?',
  p2='Hari ini menjawabnya dalam dua detik: kuliah yang sedang berlangsung dan sisa waktunya, kuliah berikutnya dan kapan dimulai, serta jam kosong di antaranya, termasuk jeda panjang hari Jumat.',
  h3='Kenapa harus buka aplikasi untuk melihat harimu?',
  p3='Layar kunci adalah layar yang paling sering kamu lihat, jadi Jadual menggambar harimu di sana: di sekitar jam dan ikon, tidak di bawahnya. Pilih Hari ini untuk pagi atau Besok untuk malam sebelumnya, lalu kertas, atau fotomu sendiri. Dengan Pro, digambar ulang pukul 06.00 dan setiap kali jadwalmu berubah.',
  wallT=[('Cek jam. Lihat harimu.', 'Hari ini · Graph'), ('Siapkan tas malam ini untuk besok.', 'Besok · Jubin · kertas Pro'), ('Fotomu sendiri di belakangnya.', 'Hari ini · fotomu · Hitung mundur ujian · Pro')],
  h4='Dua belas widget, sesuai temamu.',
  p4='Hari ini ukuran 4×2 gratis. Pro menambahkan sebelas lagi: Kuliah berikutnya, Minggu (seminggu penuh), Ujian berikutnya, Ujian sebaris, Daftar ujian, Tenggat, To-do, Catatan terbaru, Bahan ujian, Catatan disematkan, dan Catatan cepat. Semuanya mengikuti tema pilihanmu.',
  widK='Widget Hari ini di tiga kertas',
  h5='Jadual Papers.',
  p5lead='Aplikasi lain menyebutnya tema. Kami menyebutnya kertas, karena memang itu gunanya: tempat menulis minggumu.',
  paperNote='Sebelas kertas. Dua gratis.', psNext='Kertas berikutnya', 
  free='Gratis', examSeason='Pro · musim ujian',
  pk='Gratis, dan Pro.', ph='Jadwalnya gratis selamanya.', proCol='Pro menambahkan',
  freeRows=['Hari ini dan Minggu, dengan minggu A/B', 'Kampus atau rutinitas mingguan', 'Pengingat kuliah dan kegiatan', 'Tugas, dengan jam tenggat dan pengingat', 'Wallpaper: Hari ini atau Besok',
            'Graph dan Graph dark', 'Widget Hari ini, 4×2', 'Ekspor dan impor file .jadual', 'Cadangan otomatis ke folder'],
  proRows=['Wallpaper: Seminggu penuh dan Kuliah berikutnya', 'Sembilan kertas lagi, atau fotomu sendiri', 'Preset, dan desain terpisah untuk layar utama',
           'Baris hitung mundur ujian dan pengingat malam sebelumnya', 'Wallpaper digambar ulang pukul 06.00 dan setelah setiap perubahan', 'Sebelas widget lagi', 'Catatan dengan Gambar, stabilo, dan templat', 'Delapan warna stabilo lagi, dan warnamu sendiri', 'Arsip semester'],
  priceLine='Jadual Pro berupa Pass Semester untuk 6 bulan, dengan uji coba gratis 7 hari bagi pengguna baru, atau Seumur hidup. Google Play menampilkan harga dalam mata uangmu.',
  freeOn='Gratis di Google Play', fw0='Ketik', fw1='sekali', fw2='saja.',
  foot='Android · Tanpa akun · Jadwalmu tetap di ponselmu',
  privacy='Privasi', terms='Ketentuan', contact='Kontak',
  sep='.', days=['Sen', 'Sel', 'Rab', 'Kam', 'Jum'], types=['Tutorial', 'Kuliah', 'Praktikum'],
  now='Sekarang · sisa 32 mnt', next='Berikutnya · 3 j 42 mnt lagi',
  facts=[('Gratis, tanpa batas waktu', 'Gratis terus'), ('Data tetap di HP', 'Di HP-mu saja'), ('Di lock screen-mu', 'Sudah menunggu'), ('Terpasang dari Google Play', '200+')],
  nos=[('Akun', 'Buka dan langsung ketik'), ('Cloud', 'Tersimpan di ponsel ini'), ('Iklan', ''),
       ('Feed sosial', 'Jadwalmu tetap milikmu'), ('Pelacak', 'Tanpa analitik, tanpa ID iklan')],
  shot='Tangkapan layar dari aplikasi'),
}

WALLS = [('a.', 'wall_a'), ('b.', 'wall_b'), ('c.', 'wall_c')]

e = html.escape


def style(d):
    return ';'.join(f'{k}:{v}' for k, v in d.items())


def mark(c, dark):
    if dark:
        return style({'font-family': "'Instrument Serif',serif", 'font-size': '28px', 'line-height': '1.2',
                      'background': c, 'color': '#1b2233', 'padding': '0 5px', 'border-radius': '2px'})
    return style({'font-family': "'Instrument Serif',serif", 'font-size': '28px', 'line-height': '1.15',
                  'background-image': f'linear-gradient(100deg,transparent 1%,{c} 2.5%,{c} 97%,transparent 99%)',
                  'background-repeat': 'no-repeat', 'background-position': '0 88%', 'background-size': '100% 55%',
                  'padding': '0 4px', 'margin': '0 -4px'})


def grid_html(c):
    gut, head, nd = 6, 6, 7
    colw, rh = (100 - gut) / nd, (100 - head) / 9
    pc = lambda v: f'{v:.4f}%'
    T = lambda m: pc(head + (m - 480) / 60 * rh)
    out = [f'<div style="position:absolute;left:{pc(gut + 4 * colw)};width:{pc(colw)};top:{pc(head)};bottom:0;background:rgba(var(--k),.07);border-radius:4px"></div>',
           f'<div style="position:absolute;left:calc({pc(gut + 2 * colw)} + 2px);width:calc({pc(colw)} - 4px);top:{T(900)};height:{pc(110 / 60 * rh)};'
           'border:1.5px dashed rgba(var(--k),.55);border-radius:2px;box-sizing:border-box"></div>']
    for h in range(10):
        out.append(f'<div style="position:absolute;left:0;right:0;top:{pc(head + h * rh)};border-top:1px solid rgba(var(--k),.18)">'
                   f'<span style="position:absolute;left:0;top:2px;font-size:11px;color:rgba(var(--k),.7);font-variant-numeric:tabular-nums">{8 + h:02d}</span></div>')
    for i, d in enumerate(c['days7']):
        extra = 'background:rgb(var(--k));color:rgb(var(--g));' if i == 4 else ('opacity:.55;' if i > 4 else '')
        out.append(f'<div style="position:absolute;top:0;left:calc({pc(gut + i * colw)} + 1px);width:calc({pc(colw)} - 2px);height:{pc(head - 1.2)};'
                   f'display:flex;align-items:center;justify-content:center;gap:.25em;font-size:11.5px;font-weight:600;border-radius:2px;white-space:nowrap;{extra}">'
                   f'{e(d)}<span data-dn="">{21 + i}</span></div>')
    for i, (sid, d, s, en, room) in enumerate(RAW):
        half = 1 if i == 5 else 2 if i == 15 else 0
        left = gut + (d + (0.5 if half == 2 else 0)) * colw
        width = colw / 2 if half else colw
        ring = 'box-shadow:0 0 0 2px rgb(var(--k));' if i == 8 else ''
        st = (f'position:absolute;left:calc({pc(left)} + 2px);width:calc({pc(width)} - 4px);top:calc({T(s)} + 1px);'
              f'height:calc({pc((en - s) / 60 * rh)} - 2px);background:{HL[sid]};color:#1b2233;border-radius:2px;padding:4px;box-sizing:border-box;'
              f'display:flex;flex-direction:column;gap:1px;overflow:hidden;transform:rotate(-.3deg);{ring}')
        out.append(f'<div data-blk="" style="{st}"><span style="font-size:clamp(9px,1vw,12px);font-weight:700;line-height:1.2;white-space:nowrap">{SUB[sid]}</span>'
                   f'<span style="font-size:clamp(8px,.9vw,11px);line-height:1.2;white-space:nowrap">{e(room)}</span></div>')
    out.append(f'<div style="position:absolute;left:{pc(gut + 4 * colw)};width:{pc(colw)};top:calc({T(678)} - 1px);height:3px;background:rgb(var(--k));z-index:3"></div>')
    return '\n'.join(out)


def day_rows(c):
    tt = lambda h: h + c['sep'] + '00'
    rows = [(tt('08'), 'Database Systems', 'CS230 · BT 5 · ' + c['types'][0], 'db', '', False, True),
            (tt('10'), 'Academic English', 'EN110 · DK 2 · ' + c['types'][1], 'en', c['now'], True, False),
            (tt('15'), 'Computer Networks', 'CS210 · MK 3 · ' + c['types'][2], 'cn', c['next'], False, False),
            (c['days'][0], 'Data Structures', 'CS201 · DK 3 · ' + c['types'][1], 'ds', '', False, False)]
    out = []
    for t, name, meta, sid, state, inv, past in rows:
        st = ('display:grid;grid-template-columns:56px minmax(0,1fr);gap:14px;padding:16px 12px;margin:0 -12px;'
              f'border-bottom:1px solid rgba(var(--k),.25);border-radius:2px;opacity:{".45" if past else "1"};'
              + ('background:rgb(var(--k));color:rgb(var(--g));' if inv else ''))
        state_html = (f'<div style="font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin-bottom:6px">{e(state)}</div>'
                      if state else '')
        out.append(f'<div data-row="" style="{st}"><span style="font-size:15px;font-weight:600;font-variant-numeric:tabular-nums">{e(t)}</span>'
                   f'<div style="min-width:0">{state_html}<span data-rmark="" style="{mark(HL[sid], inv)}">{e(name)}</span>'
                   f'<div style="font-size:13px;opacity:.75;margin-top:6px">{e(meta)}</div></div></div>')
    return '\n'.join(out)


def phone(src, alt, w, h, radius, rotate='0deg', offset=6, extra=''):
    return (f'<div style="width:{w}px;height:{h}px;overflow:hidden;border-radius:{radius}px;outline:1.5px solid rgb(var(--k));'
            f'outline-offset:{offset}px;transform:rotate({rotate});{extra}"><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" style="display:block;width:100%;height:100%;object-fit:cover"></div>')


THREAD = 'https://www.reddit.com/r/indotech/comments/1x4w0yr/'
HLS = ['#9FE8C8', '#FFE45C', '#FF94C2', '#8EC5FF', '#FFB070']
# (quote, answer or '', source) per language. Sources: R r/indotech, M r/IMadeThis, S r/ShowYourApp, P Google Play (5 stars).
PROOF = {
    'en': dict(
        kick='From Reddit and Google Play.', head='What they said.',
        src={'R': 'r/indotech', 'M': 'r/IMadeThis', 'S': 'r/ShowYourApp', 'P': 'Google Play'},
        items=[('Really great, can this be used for a weekly routine schedule? I use it to write my teaching schedule.', 'Yes. There is a weekly routine mode.', 'R'),
               ('That\'s so perfect, I actually struggle with the calendar widget right now, it\'s never big enough and I need to unlock to see it.', '', 'M'),
               ('Nice widget, I thought it was Niagara Launcher at first, turns out it is a widget.', '', 'R'),
               ('My suggestion for the Today widget: show the location too, and maybe the full class time instead of just the start time?', 'Shipped: end time and room now show on the Today widget.', 'R'),
               ('great app, really works well to me', '', 'P')],
        note='Real comments and reviews, translated where needed. Usernames not shown.', link='Read the discussion on r/indotech ↗'),
    'ms': dict(
        kick='Daripada Reddit dan Google Play.', head='Kata mereka.',
        src={'R': 'r/indotech', 'M': 'r/IMadeThis', 'S': 'r/ShowYourApp', 'P': 'Google Play'},
        items=[('Bagus sangat, boleh ke guna untuk jadual rutin mingguan? Saya guna untuk tulis jadual mengajar.', 'Boleh. Ada mod rutin mingguan.', 'R'),
               ('Memang itu yang saya perlukan. Saya sedang bergelut dengan widget kalendar, saiznya tak pernah cukup besar dan kena buka kunci dulu untuk tengok.', '', 'M'),
               ('Cantik widget ni, saya ingat tadi paparan Niagara Launcher, rupanya widget.', '', 'R'),
               ('Cadangan saya untuk widget Hari ini: papar juga tempat, dan mungkin masa penuh kelas, bukan masa mula sahaja?', 'Sudah dikeluarkan: masa tamat dan bilik kini dipaparkan pada widget Hari ini.', 'R'),
               ('great app, really works well to me', 'Terjemahan: aplikasi yang bagus, memang berfungsi dengan baik untuk saya.', 'P')],
        note='Komen dan ulasan sebenar, diterjemah jika perlu. Nama pengguna tidak dipaparkan.', link='Baca perbincangan di r/indotech ↗'),
    'id': dict(
        kick='Dari Reddit dan Google Play.', head='Kata mereka.',
        src={'R': 'r/indotech', 'M': 'r/IMadeThis', 'S': 'r/ShowYourApp', 'P': 'Google Play'},
        items=[('Bagus banget, ini bisa untuk jadwal rutin mingguan? Saya pake buat nulis jadwal mengajar.', 'Bisa. Ada mode rutinitas mingguan.', 'R'),
               ('Pas banget, saya lagi kesulitan sama widget kalender, ukurannya nggak pernah cukup besar dan harus buka kunci dulu buat lihat.', '', 'M'),
               ('Bagus widget nya, kukira tadi tampilan niagara launcher, ternyata widget..', '', 'R'),
               ('Saranku di widget this day, ditampilin juga detail tempatnya, sama mungkin full jam matkul aja ketimbang jam mulainya doang?', 'Sudah rilis: jam selesai dan ruangan tampil di widget Hari ini.', 'R'),
               ('great app, really works well to me', 'Terjemahan: aplikasi bagus, benar-benar berfungsi baik buat saya.', 'P')],
        note='Komentar dan ulasan asli, diterjemahkan jika perlu. Nama pengguna tidak ditampilkan.', link='Baca diskusinya di r/indotech ↗'),
}


def proof_html(lang, serif, pad):
    d = PROOF.get(lang)
    if not d:
        return ''
    def card(i, t, a, src):
        edge = f'flex:none;width:min(340px,82vw);margin:0 20px 0 0;padding:20px 22px 22px;border:1.5px solid rgb(var(--k));border-left:8px solid {HLS[i % len(HLS)]};background:rgb(var(--g));box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between;gap:14px'
        cap = f'<figcaption style="font-size:14px;font-weight:600;color:rgba(var(--k),.8)">{e(a)}</figcaption>' if a else ''
        tag = 'font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:rgba(var(--k),.7)'
        if src == 'P':
            return (f'<figure style="{edge}"><div><div aria-label="5 / 5" style="font-size:22px;letter-spacing:.14em;line-height:1;color:rgb(var(--k))">★★★★★</div>'
                    f'<blockquote style="margin:14px 0 0;font-size:17px;line-height:1.5;color:rgba(var(--k),.9)">{e(t)}</blockquote></div>'
                    f'<div style="display:flex;flex-direction:column;gap:8px">{cap}<div style="{tag}">{e(d["src"]["P"])}</div></div></figure>')
        return (f'<figure style="{edge}"><div><div style="{tag}">{e(d["src"][src])}</div>'
                f'<blockquote style="margin:10px 0 0;{serif};font-size:clamp(24px,2.2vw,30px);line-height:1.2;text-wrap:pretty">“{e(t)}”</blockquote></div>{cap}</figure>')
    cards = ''.join(card(i, t, a, src) for i, (t, a, src) in enumerate(d['items']))
    return (f'<section style="position:relative;padding:130px 0 130px;border-top:1.5px solid rgb(var(--k));overflow:hidden">'
            f'<div data-sayhd="" style="{pad}"><div data-r="" style="{serif};font-style:italic;font-size:26px;color:var(--rule)">{e(d["kick"])}</div>'
            f'<h2 data-r="" style="margin:10px 0 0;{serif};font-weight:400;font-size:clamp(44px,6vw,88px);line-height:.98;letter-spacing:-.015em">{e(d["head"])}</h2></div>'
            f'<div data-say="" style="margin-top:44px;overflow-x:auto;padding:0 0 14px clamp(48px,7vw,104px);clip-path:inset(0 0 0 calc(clamp(28px,4vw,56px) + 2px))">'
            f'<div data-say-track="" style="display:flex;align-items:stretch;width:max-content">{cards}</div></div>'
            f'<p data-sayhd="" style="margin:14px 0 0;{pad};font-size:14px;color:rgba(var(--k),.75)">{e(d["note"])} '
            f'<a href="{THREAD}" target="_blank" rel="noopener">{e(d["link"])}</a></p></section>')


def page(lang):
    c = C[lang]
    up = '' if lang == 'en' else '../'
    shots = f'{up}assets/screens/{lang}/'
    here = BASE if lang == 'en' else f'{BASE}{lang}/'
    lang_links = ''.join(
        f'<a href="{up}{"" if k == "en" else k + "/"}" hreflang="{k}"{" aria-current=\"page\"" if k == lang else ""} '
        f'style="height:34px;min-width:38px;padding:0 8px;display:flex;align-items:center;justify-content:center;border-radius:2px;'
        f'text-decoration:none;font-size:13px;font-weight:600;'
        + ('background:rgb(var(--k));color:rgb(var(--g))' if k == lang else 'color:rgb(var(--k))') + f'">{t}</a>'
        for k, t in (('en', 'EN'), ('ms', 'BM'), ('id', 'ID')))
    play = (f'<a class="play-btn" href="{STORE_SITE}">'
            '<svg class="play-btn__logo" viewBox="0 0 24 24" width="30" height="30" aria-hidden="true" focusable="false">'
            '<path fill="#FFD500" d="M22.018 13.298l-3.919 2.218-3.515-3.493 3.543-3.521 3.891 2.202a1.49 1.49 0 0 1 0 2.594z"/>'
            '<path fill="#00A0FF" d="M1.337.924a1.486 1.486 0 0 0-.112.568v21.017c0 .217.045.419.124.6l11.155-11.087L1.337.924z"/>'
            '<path fill="#00D95F" d="M13.544 10.989l3.258-3.238L3.45.195a1.466 1.466 0 0 0-.946-.179l11.04 10.973z"/>'
            '<path fill="#FF3A44" d="M13.544 13.056l-11 10.933c.298.036.612-.016.906-.183l13.324-7.54-3.23-3.21z"/></svg>'
            '<span class="play-btn__text">'
            f'<span class="play-btn__eyebrow">{e(c["getOn"])}</span>'
            '<span class="play-btn__name">Google Play</span></span></a>')
    tiktok = (f'<a href="{TIKTOK}" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;gap:14px;height:58px;padding:0 22px;background:#FFE45C;'
              'color:#1b2233;border:1.5px solid #1b2233;border-radius:2px;text-decoration:none">'
              '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" style="flex:none"><path fill="currentColor" d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg><span style="display:flex;flex-direction:column;line-height:1.15">'
              f'<span style="font-size:10px;font-weight:600;letter-spacing:.14em">{e(c["followOn"])}</span>'
              '<span style="font-size:18px;font-weight:600">TikTok ↗</span></span></a>')
    youtube = (f'<a href="{YOUTUBE}" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;gap:14px;height:58px;padding:0 22px;background:#FF94C2;'
               'color:#1b2233;border:1.5px solid #1b2233;border-radius:2px;text-decoration:none">'
               '<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" style="flex:none"><path fill="currentColor" d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2C0 8.1 0 12 0 12s0 3.9.5 5.8a3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1c.5-1.9.5-5.8.5-5.8s0-3.9-.5-5.8zM9.6 15.6V8.4l6.2 3.6-6.2 3.6z"/></svg>'
               '<span style="display:flex;flex-direction:column;line-height:1.15">'
               f'<span style="font-size:10px;font-weight:600;letter-spacing:.14em">{e(c["watchOn"])}</span>'
               '<span style="font-size:18px;font-weight:600">YouTube ↗</span></span></a>')
    letters = ''.join(f'<span style="display:inline-block;overflow:hidden;padding-bottom:.12em"><span data-hl="" style="display:inline-block">{ch}</span></span>'
                      for ch in 'Jadual')
    facts = ''.join(f'<div data-fact="" style="padding:18px 20px 20px 0"><div style="font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;'
                    f'color:rgba(var(--k),.7)">{e(k)}</div><div style="font-family:\'Instrument Serif\',serif;font-size:clamp(30px,3.2vw,44px);line-height:1;'
                    f'margin-top:8px">{e(v)}</div></div>' for k, v in c['facts'])
    wopts = ''.join(f'<div data-wopt="" style="display:grid;grid-template-columns:34px minmax(0,1fr);gap:10px;align-items:baseline;padding:12px 0;'
                    f'border-bottom:1px solid rgba(var(--k),.3);opacity:{1 if i == 0 else .35}"><span style="font-family:\'Instrument Serif\',serif;font-style:italic;'
                    f'font-size:24px">{n}</span><span style="display:flex;flex-direction:column;gap:2px"><span style="font-family:\'Instrument Serif\',serif;'
                    f'font-size:26px;line-height:1.1">{e(c["wallT"][i][0])}</span><span style="font-size:13px;font-weight:600;color:rgba(var(--k),.75)">'
                    f'{e(c["wallT"][i][1])}</span></span></div>'
                    for i, (n, _) in enumerate(WALLS))
    wphones = ''.join(f'<div data-wph="" style="position:absolute;inset:0;overflow:hidden;border-radius:26px;outline:1.5px solid rgb(var(--k));'
                      f'outline-offset:0;opacity:{1 if i == 0 else 0}"><img src="{shots}{f}.jpg" alt="{e(c["wallT"][i][1])}" width="290" height="644" '
                      'loading="lazy" style="display:block;width:100%;height:100%;object-fit:cover"></div>'
                      for i, (_, f) in enumerate(WALLS))
    hero_shots = ''.join(
        f'<img data-hscr="" src="{shots}{f}.jpg" alt="{e(c[k])}" width="290" height="644" decoding="async" {"fetchpriority=\"high\"" if i == 0 else "loading=\"lazy\""} '
        f'style="position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;opacity:{1 if i == 0 else 0};transition:opacity .6s">'
        for i, (f, k) in enumerate((('routine', 'swRoutine'), ('today', 'swUni'))))
    hero_btns = ''.join(
        f'<button type="button" data-hbtn="" aria-pressed="{"true" if i == 0 else "false"}" style="font:700 10.5px \'IBM Plex Sans\',sans-serif;letter-spacing:.06em;'
        f'text-transform:uppercase;color:inherit;padding:5px 8px;border:1.5px solid rgb(var(--k));border-radius:2px;cursor:pointer;background:{"#FFE45C" if i == 0 else "transparent"};'
        f'white-space:nowrap">{e(c[k])}</button>' for i, k in enumerate(('swRoutine', 'swUni')))
    lab = 'font-size:13px;font-weight:600;color:rgba(var(--k),.75)'
    twid = ''.join(f'<div data-r="" style="display:flex;flex-direction:column;gap:8px;max-width:100%"><img src="{shots}wid_{f}_today.jpg" alt="{e(c["shot"])}" '
                   f'width="320" height="199" loading="lazy" style="display:block;width:320px;max-width:100%;height:auto;border-radius:18px;outline:1.5px solid rgb(var(--k))">'
                   f'<span style="{lab}">{n}</span></div>'
                   for f, n in (('light', 'Graph'), ('kopitiam', 'Kopitiam'), ('washi', 'Washi')))

    def tag(name, short=False):
        pro = name not in ('Graph', 'Graph dark')
        t = c['examSeason'] if name == 'Ulangkaji' and not short else ('Pro' if pro else c['free'])
        st = ('font-size:10.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:3px 7px;border-radius:2px;flex:none;'
              + ('border:1.5px solid currentColor' if pro else 'background:#FFE45C;color:#1b2233;border:1.5px solid #FFE45C'))
        return f'<span style="{st}">{e(t)}</span>'

    def sampler(names):
        n = len(names)
        deck = ''.join(
            f'<img src="{shots}th_{x.lower().replace(" ", "_")}.jpg" alt="{e(x)}" width="520" height="446" loading="lazy" '
            f'data-pos="{i if i < 3 else ("out" if i == n - 1 else "x")}">' for i, x in enumerate(names))
        caps = ''.join(f'<p class="ps-cap"{"" if i == 0 else " hidden"}><span>{e(x)}</span>{tag(x)}</p>' for i, x in enumerate(names))
        rows = ''.join(
            f'<button type="button" class="ps-row" data-c="{PAPER_COLOUR[x]}" data-t="{PAPER_TINT[x]}" style="--pc:{PAPER_COLOUR[x]}" aria-pressed="{"true" if i == 0 else "false"}">'
            f'<span class="ps-n">{i + 1:02d}</span><span class="ps-chip"></span><span class="ps-name"><span>{e(x)}</span></span>{tag(x, True)}</button>'
            for i, x in enumerate(names))
        return (f'<div class="ps" data-ps="" data-r="">'
                f'<div class="ps-stage" style="--tint:{PAPER_TINT[names[0]]}"><button type="button" class="ps-deck" aria-label="{e(c["psNext"])}">{deck}</button>{caps}</div>'
                f'<div class="ps-list">{rows}</div></div>')

    plan = ''.join(f'<div><div style="display:flex;justify-content:space-between;align-items:baseline;padding-bottom:8px;border-bottom:1.5px solid rgb(var(--k))">'
                   f'<span style="font-family:\'Instrument Serif\',serif;font-size:34px">{e(h)}</span><span style="font-size:12px;font-weight:700;letter-spacing:.08em;'
                   f'text-transform:uppercase;color:rgba(var(--k),.7)">{e(k)}</span></div>'
                   + ''.join(f'<div style="display:grid;grid-template-columns:22px minmax(0,1fr);gap:8px;padding:11px 0;border-bottom:1px solid rgba(var(--k),.22);'
                             f'font-size:15px;line-height:1.45"><span style="font-family:\'Instrument Serif\',serif;font-style:italic;color:var(--rule)">{m}</span>'
                             f'<span>{e(r)}</span></div>' for r in rows) + '</div>'
                   for h, k, m, rows in ((c['free'], '', '·', c['freeRows']), ('Pro', c['proCol'], '+', c['proRows'])))
    nos = ''.join(f'<div data-no="" style="display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding:6px 0 12px;'
                  'border-bottom:1px solid rgba(var(--k),.3)"><span style="position:relative;font-family:\'Instrument Serif\',serif;'
                  f'font-size:clamp(46px,7.6vw,122px);line-height:1.05">{e(t)}<span data-strike="" style="position:absolute;left:-2%;right:-2%;top:54%;'
                  'height:clamp(3px,.4vw,6px);background:var(--rule);transform:rotate(-1.2deg);transform-origin:0 50%;border-radius:3px"></span></span>'
                  f'<span style="font-size:13px;font-weight:600;color:rgba(var(--k),.75);text-align:right;max-width:220px">{e(s)}</span></div>'
                  for t, s in c['nos'])
    fw = lambda i, it='': (f'<span style="display:inline-block;overflow:hidden;padding-bottom:.08em"><span data-fw="" style="display:inline-block{it}">'
                           f'{e(c["fw" + str(i)])}</span></span>')
    serif = "font-family:'Instrument Serif',serif"
    def timo_sit(tone, **kw):
        return (f'<span class="timo" aria-hidden="true" data-kind="sit" data-base="sit-idle" data-a="sit-idle" data-tone="{tone}"'
                f' data-delay="{kw.get("delay", 0)}" style="right:{kw.get("right", 14)}px;bottom:calc(100% - 5px*var(--s))"></span>')
    perch = lambda inner, tone, **kw: f'<span style="position:relative;display:inline-block">{inner}{timo_sit(tone, **kw)}</span>'
    climb = ('<div class="timo-lane" data-biome="climb" aria-hidden="true"><div class="timo-stage"><span class="timo-mountain"></span><span class="timo-flag"></span>'
             '<span class="timo" data-kind="hike" data-base="hike-idle" data-a="hike-idle"></span></div></div>')
    lane = lambda biome: (f'<div class="timo-lane" data-biome="{biome}" aria-hidden="true"><span class="timo-far"></span><span class="timo-near"></span>'
                          '<span class="timo" data-kind="hike" data-base="hike-idle" data-a="hike-idle"></span></div>')
    q = lambda k, r=True: (f'<div{" data-r=\"\"" if r else ""} style="{serif};font-style:italic;font-size:26px;color:var(--rule)">{e(c[k])}</div>')
    h2 = lambda k, mw, r=True: (f'<h2{" data-r=\"\"" if r else ""} style="margin:10px 0 0;{serif};font-weight:400;font-size:clamp(44px,6vw,88px);'
                                f'line-height:.98;letter-spacing:-.015em;max-width:{mw}px">{e(c[k])}</h2>')
    para = lambda k, mw, r=True: (f'<p{" data-r=\"\"" if r else ""} style="margin:22px 0 0;font-size:16px;line-height:1.7;color:rgba(var(--k),.8);'
                                  f'max-width:{mw}px;text-wrap:pretty">{e(c[k])}</p>')
    pad = 'padding-left:clamp(48px,7vw,104px);padding-right:clamp(20px,4vw,56px)'
    proof = proof_html(lang, serif, pad)
    hreflang = ''.join(f'<link rel="alternate" hreflang="{k}" href="{BASE}{"" if k == "en" else k + "/"}">' for k in ('en', 'ms', 'id'))

    return f'''<!doctype html>
<html lang="{c['htmlLang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['title'])}</title>
<meta name="description" content="{e(c['desc'])}">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['desc'])}">
<meta property="og:image" content="{BASE}assets/screens/{lang}/today.jpg">
<meta property="og:url" content="{here}">
<meta name="theme-color" content="#f3f0e6">
<link rel="canonical" href="{here}">
{hreflang}<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta name="google-site-verification" content="Je-JRoly5-mxxPhhxuiyMRoeS2g72jVKwHnauIz7ApQ">
<meta name="p:domain_verify" content="6730f4c13644ce83cb220308f3a30dee">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"MobileApplication","name":"Jadual","operatingSystem":"Android 10 or newer","applicationCategory":"EducationalApplication","inLanguage":["en","ms","id"],"url":"{BASE}","description":{json.dumps(c['desc'])},"installUrl":"{STORE}","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}}}}</script>
<link rel="icon" href="{up}assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=IBM+Plex+Sans:wght@400;500;600;700&family=Young+Serif&display=swap">
<link rel="stylesheet" href="{up}assets/site.css">
<link rel="stylesheet" href="{up}assets/timo/timo.css">
<link rel="stylesheet" href="{up}assets/papers.css">
</head>
<body>
<div data-root="" style="position:relative;z-index:1;font-family:'IBM Plex Sans',sans-serif;color:rgb(var(--k))">

<div data-prog="" style="position:fixed;top:0;left:0;right:0;height:3px;background:#FFE45C;transform:scaleX(0);transform-origin:0 50%;z-index:80"></div>

<nav data-nav="" style="position:fixed;top:0;left:0;right:0;z-index:75;background:rgba(var(--g),.94);border-bottom:1.5px solid rgb(var(--k))">
<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;height:64px;padding:0 clamp(20px,4vw,56px) 0 clamp(48px,7vw,104px)">
<a href="#top" style="display:flex;align-items:center;gap:10px;{serif};font-style:italic;font-size:28px;text-decoration:none">{LOGO}<span>Jadual</span></a>
<div style="display:flex;align-items:center;gap:clamp(12px,2.4vw,32px);font-size:14px;font-weight:500">
<a data-navlink="" href="#wallpaper" style="text-decoration:none">{e(c['navWall'])}</a>
<a data-navlink="" href="#widgets" style="text-decoration:none">{e(c['navWid'])}</a>
<a data-navlink="" href="#pro" style="text-decoration:none">Pro</a>
<a data-navlink="" href="{up}playbook/" style="text-decoration:none">{e(c['navPlay'])}</a>
<div role="group" aria-label="Language" style="display:flex;gap:2px;padding:2px;border:1.5px solid rgb(var(--k));border-radius:2px">{lang_links}</div><a data-navget="" href="#get" style="height:40px;padding:0 16px;display:flex;align-items:center;border:1.5px solid rgb(var(--k));border-radius:2px;text-decoration:none;font-weight:600;white-space:nowrap">{e(c['getApp'])}</a>
</div>
</div>
</nav>

<header id="top" data-hero="" style="position:relative;min-height:100vh;padding:130px clamp(20px,4vw,56px) 56px clamp(48px,7vw,104px);box-sizing:border-box;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:48px;align-items:center;overflow:hidden">
<div style="position:relative;z-index:2">
<div data-hf="" style="font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:rgba(var(--k),.7)">{e(c['kicker'])}</div>
<h1 aria-label="Jadual" style="margin:20px 0 0;{serif};font-weight:400;font-size:clamp(110px,18vw,280px);line-height:.84;letter-spacing:-.025em;display:flex">{letters}</h1>
<p style="margin:14px 0 0;max-width:560px"><span data-mark="" style="{serif};font-style:italic;font-size:clamp(28px,3.2vw,44px);line-height:1.2;background-image:linear-gradient(100deg,transparent 1%,#FFE45C 2%,#FFE45C 97%,transparent 99%);background-repeat:no-repeat;background-position:0 88%;background-size:100% 55%;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 4px;margin:0 -4px;color:#1b2233">{e(c['tagline'])}</span></p>
<p data-hf="" style="margin:22px 0 0;font-size:16px;line-height:1.7;color:rgba(var(--k),.8);max-width:480px;text-wrap:pretty">{e(c['heroP'])}</p>
<div data-hf="" style="display:flex;flex-wrap:wrap;gap:14px 26px;margin-top:64px;align-items:center">
{perch(play, 'd', delay=1600)}
<a href="#week" style="font-size:15px;font-weight:600;text-decoration:none;border-bottom:1.5px solid rgb(var(--k));padding-bottom:3px">{e(c['watch'])}</a>
</div>
<a data-hf="" href="{up}playbook/" style="margin-top:22px;display:inline-flex;align-items:center;gap:10px;font-size:15px;font-weight:500;text-decoration:none">
<span style="font-size:10px;font-weight:700;letter-spacing:.12em;color:var(--rule);border:1.5px solid var(--rule);padding:2px 6px 1px">{e(c['newTag'])}</span>
<span style="border-bottom:1.5px solid rgb(var(--k));padding-bottom:2px">{e(c['playLine'])} →</span></a>
<div data-hf="" style="display:flex;flex-wrap:wrap;gap:6px 10px;margin-top:14px;align-items:center;font-size:13.5px;font-weight:500;color:rgba(var(--k),.78)">
{e(c['followLbl'])} <a href="{TIKTOK}" target="_blank" rel="noopener" style="text-decoration:underline">TikTok</a><span aria-hidden="true">·</span><a href="{YOUTUBE}" target="_blank" rel="noopener" style="text-decoration:underline">YouTube</a>
</div>
</div>
<div data-hpar="" style="position:relative;z-index:1;justify-self:center"><div data-hphone="" data-hs="" style="display:flex;flex-direction:column;gap:12px">
<div style="position:relative;width:290px;height:644px;overflow:hidden;border-radius:26px;outline:1.5px solid rgb(var(--k));outline-offset:0;transform:rotate(1.5deg)">
{hero_shots}
</div>
<div style="display:flex;justify-content:center;gap:6px;margin-top:10px">{hero_btns}</div>
</div></div>
</header>

<div data-facts="" style="border-top:1.5px solid rgb(var(--k));border-bottom:1.5px solid rgb(var(--k));margin-left:clamp(48px,7vw,104px);display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));background:rgba(var(--g),.7)">
{facts}
</div>

<section id="week" data-wk="" style="position:relative;padding:130px clamp(20px,4vw,56px) 130px clamp(48px,7vw,104px);display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:56px;align-items:center;box-sizing:border-box">
<div>
{q('q1')}
{h2('h2', 900)}
{para('p2', 460)}
<div style="margin-top:32px;border-top:1.5px solid rgb(var(--k));max-width:520px">
{day_rows(c)}
</div>
<div data-r="" style="margin-top:24px;max-width:520px;padding:14px 16px;border:1.5px solid rgb(var(--k));border-radius:2px;background:rgb(var(--g));box-sizing:border-box">
<div style="{serif};font-size:26px;line-height:1.1">{e(c['r1k'])}</div>
<p style="margin:6px 0 0;font-size:14px;line-height:1.55;color:rgba(var(--k),.8);text-wrap:pretty">{e(c['r1p'])}</p>
</div>
</div>
<div style="width:100%;max-width:580px;justify-self:center">
<div style="position:relative;padding:18px;background:rgb(var(--g));border:1.5px solid rgb(var(--k));box-sizing:border-box;transform:rotate(-.6deg)">
<div style="display:flex;justify-content:space-between;align-items:baseline;padding-bottom:10px;border-bottom:1.5px solid rgb(var(--k))"><span style="{serif};font-size:32px">{e(c['weekTitle'])}</span><span style="font-size:13px;font-weight:600">Sem 1 2026/27 · A</span></div>
<div data-grid="" style="position:relative;height:min(50vh,440px);margin-top:10px">
{grid_html(c)}
</div>
<div style="font-size:12.5px;font-weight:600;margin-top:10px;display:flex;align-items:center;gap:8px"><span style="width:14px;height:10px;border-left:3px solid #8EC5FF;border-right:3px solid #FF94C2;flex:none"></span>{e(c['overlap'])}</div>
<div style="margin-top:8px;min-height:40px;display:flex;align-items:center;padding:0 12px;background:rgb(var(--k));color:rgb(var(--g));border-radius:2px;font-size:13px;font-weight:500">{e(c['moved'])}</div>
</div>
<div style="display:flex;align-items:baseline;gap:14px;margin-top:22px"><span data-wkn="" style="{serif};font-size:clamp(48px,5vw,64px);line-height:.8;font-variant-numeric:tabular-nums">16</span><span style="font-size:14px;font-weight:600;color:rgba(var(--k),.75)">{e(c['of16'])}</span></div>
</div>
{lane("forest")}
</section>

<section id="wallpaper" data-wall="" data-pinsec="" style="position:relative;min-height:100vh;padding:90px clamp(20px,4vw,56px) 32px clamp(48px,7vw,104px);box-sizing:border-box;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:40px;align-items:center;overflow:hidden;border-top:1.5px solid rgb(var(--k))">
<div>
{q('q2', False)}
{h2('h3', 560, False)}
{para('p3', 440, False)}
<div style="margin-top:26px;border-top:1.5px solid rgb(var(--k));max-width:440px">
{wopts}
</div>
</div>
<div data-wfit="" style="justify-self:center;position:relative;width:290px;height:644px;transform:scale(var(--ws,1));transform-origin:50% 50%;margin:calc((var(--ws,1) - 1) * 322px) 0">
{wphones}
</div>
</section>

<section id="widgets" style="position:relative;padding:130px clamp(20px,4vw,56px) 130px clamp(48px,7vw,104px);border-top:1.5px solid rgb(var(--k))">
{q('q3')}
{h2('h4', 860)}
{para('p4', 560)}
<div data-r="" style="margin-top:40px;{serif};font-style:italic;font-size:24px">{e(c['widK'])}</div>
<div style="display:flex;flex-wrap:wrap;gap:20px;margin-top:16px">
{twid}
</div>
<div data-r="" style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:6px 12px;margin-top:64px;padding-bottom:8px;border-bottom:1.5px solid rgb(var(--k))"><span style="{serif};font-size:34px;line-height:1">{e(c['h5'])}</span><span style="font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:rgba(var(--k),.7)">{e(c['paperNote'])}</span></div>
<p data-r="" style="margin:18px 0 0;max-width:680px;{serif};font-style:italic;font-size:clamp(24px,2.6vw,34px);line-height:1.25;text-wrap:pretty">{e(c['p5lead'])}</p>
{sampler(SOLO + KOPI)}
{climb}
</section>

<section style="position:relative;padding:140px clamp(20px,4vw,56px) 140px clamp(48px,7vw,104px);border-top:1.5px solid rgb(var(--k))">
{q('crossed')}
<div style="margin-top:30px">
{nos}
</div>
</section>

{proof}

<section id="pro" style="position:relative;padding:130px clamp(20px,4vw,56px) 130px clamp(48px,7vw,104px);border-top:1.5px solid rgb(var(--k))">
{q('pk')}
{h2('ph', 860)}
<div data-r="" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:0 48px;margin-top:40px;max-width:980px">
{plan}
</div>
<p data-r="" style="margin:28px 0 0;font-size:16px;line-height:1.7;color:rgba(var(--k),.8);text-wrap:pretty;max-width:640px">{e(c['priceLine'])}</p>
</section>

<footer id="get" style="position:relative;padding:140px clamp(20px,4vw,56px) 40px clamp(48px,7vw,104px);border-top:1.5px solid rgb(var(--k));overflow:hidden">
{q('freeOn')}
<h2 style="margin:12px 0 0;{serif};font-weight:400;font-size:clamp(70px,13vw,220px);line-height:.9;letter-spacing:-.02em;display:flex;flex-wrap:wrap;gap:0 .2em">{fw(0)}{fw(1)}{fw(2, ';font-style:italic')}</h2>
<div data-r="" style="display:flex;flex-wrap:wrap;gap:14px;margin-top:72px;align-items:center">
{perch(play, 'd')}
{tiktok}
{youtube}
<span style="font-size:14px;font-weight:500;color:rgba(var(--k),.75)">{e(c['foot'])}</span>
</div>
<div style="margin-top:140px;padding-top:18px;border-top:1.5px solid rgb(var(--k));display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px;font-size:13px;font-weight:500">
<span>© 2026 Jadual</span>
<div style="display:flex;gap:20px"><a href="{up}privacy/" style="text-decoration:none">{e(c['privacy'])}</a><a href="{up}terms/" style="text-decoration:none">{e(c['terms'])}</a><a href="{up}changelog/" style="text-decoration:none">Changelog</a><a href="{up}playbook/" style="text-decoration:none">Playbook</a><a href="{TIKTOK}" target="_blank" rel="noopener" style="text-decoration:none">TikTok</a><a href="{YOUTUBE}" target="_blank" rel="noopener" style="text-decoration:none">YouTube</a><a href="mailto:{CONTACT}" style="text-decoration:none">{e(c['contact'])}</a></div>
</div>
</footer>
</div>
<script src="{up}assets/vendor/gsap.min.js"></script>
<script src="{up}assets/vendor/ScrollTrigger.min.js"></script>
<script src="{up}assets/vendor/lenis.min.js"></script>
<script src="{up}assets/landing.js"></script>
<script src="{up}assets/timo.js"></script>
<script src="{up}assets/papers.js"></script>
<script src="{up}assets/hero.js"></script>
</body>
</html>
'''


def sitemap():
    urls = ['', 'ms/', 'id/', 'privacy/', 'terms/', 'changelog/', 'playbook/', 'links/']
    body = ''.join(f'<url><loc>{BASE}{u}</loc></url>' for u in urls)
    (ROOT / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}</urlset>\n')


def main():
    for lang in ('en', 'ms', 'id'):
        out = ROOT / ('index.html' if lang == 'en' else f'{lang}/index.html')
        out.parent.mkdir(parents=True, exist_ok=True)
        text = page(lang)
        assert '—' not in text, f'em-dash in {lang}'
        out.write_text(text)
        print('wrote', out.relative_to(ROOT))
    sitemap()


if __name__ == '__main__':
    main()
