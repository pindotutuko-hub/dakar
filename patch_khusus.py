# Tambah kartu "Atlas Kerja Sama UNMER Malang - KBRI Dakar" ke halaman /khusus/ (tanpa login)
import re, shutil, sys, time
p = '/home/pindotut/public_html/pindotutuko.id/wp-content/themes/pindotutuko/inc-jurnal.php'
s = open(p, encoding='utf-8').read()
if "'/dakar/'" in s:
    print('SUDAH ADA, tidak diubah'); sys.exit(0)
bak = '/home/pindotut/inc-jurnal.php.bak-dakar-' + time.strftime('%Y%m%d%H%M%S')
shutil.copy2(p, bak)
T = "'Atlas Kerja Sama UNMER Malang – KBRI Dakar'"
D = ("'Peluang kerja sama Tri Dharma dengan KBRI Dakar dan delapan negara akreditasinya: "
     "peta geotag, klaster prioritas, simulasi, program usulan, naskah akademik (PDF), dan paparan (PPTX).'")
pub = "$apps[] = array( '/dakar/', " + T + ", " + D + ", 'Terbuka tanpa login →', true );"
card = "$cards[] = array( '/dakar/', " + T + ", " + D + " );"
s, n1 = re.subn(r'^([ \t]*)(foreach \( \$apps as \$a \) \{)', lambda m: m.group(1) + pub + '\n' + m.group(1) + m.group(2), s, count=1, flags=re.M)
s, n2 = re.subn(r'^([ \t]*)(if \( ! \$cards \) \{)', lambda m: m.group(1) + card + '\n' + m.group(1) + m.group(2), s, count=1, flags=re.M)
old = 'Semua aplikasi di sini wajib login.'
n3 = s.count(old)
s = s.replace(old, 'Semua aplikasi di sini wajib login, kecuali Atlas Kerja Sama UNMER Malang – KBRI Dakar yang untuk sementara terbuka.')
if n1 != 1 or n2 != 1:
    print('GAGAL menemukan titik sisip', n1, n2); sys.exit(1)
open(p, 'w', encoding='utf-8').write(s)
print('OK publik', n1, 'login', n2, 'catatan', n3, 'cadangan', bak)
