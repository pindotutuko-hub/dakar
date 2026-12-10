# Ekstrak data kerja sama (tanpa nama orang, kontak, nomor dokumen, biaya, tautan bukti) ke berkas sementara
import json, os, secrets
SRC = '/home/pindotut/khusus-data/monitoring-ia/data.json'
DROP = {'p3Nama','p3Jab','p3Lem','pdosen','pmhs','pmitra','pic','ttdNama','ttdJab','ttdKota','ttdTgl','nomor','nomorm','link','bukti','biaya','rujuk'}
items = json.load(open(SRC))['data']['items']
out = [{k: v for k, v in it.items() if k not in DROP} for it in items]
name = 'kj-' + secrets.token_hex(6) + '.json'
path = '/home/pindotut/public_html/pindotutuko.id/dakar/' + name
json.dump(out, open(path, 'w'), ensure_ascii=False)
os.chmod(path, 0o644)
print('TMP', name, len(out))
