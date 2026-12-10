# dakar — Kerja sama UNMER Malang × KBRI Dakar

Bahan kajian peluang kerja sama Universitas Merdeka Malang dengan delapan negara akreditasi KBRI Dakar: Senegal, Pantai Gading, Mali, Guinea, Gambia, Sierra Leone, Guinea-Bissau, dan Cabo Verde. Disusun untuk Wakil Rektor Bidang Kerja Sama, Desember 2026.

**Aplikasi daring (GitHub Pages):** https://pindotutuko-hub.github.io/dakar/ — diterbitkan dari branch `gh-pages`, yang disamakan dengan `main` setiap pembaruan.

## Isi repo

| Berkas | Isi |
| --- | --- |
| `index.html` | Portal interaktif satu berkas: pencarian global, presentasi 21 slide, peta bergeotag dengan pencarian (57 titik: KBRI, kampus, pemerintahan, industri, masalah infrastruktur, pasar; foto Wikimedia Commons dan ringkasan Wikipedia dimuat saat titik dibuka), klaster prioritas daring/fisik, simulator kerja sama Tri Dharma, profil UPPS–prodi–dosen–unit, program usulan, profil negara, dan daftar sumber. Buka langsung di peramban, tanpa server. |
| `Paparan_Kerja_Sama_UNMER_Malang_KBRI_Dakar.pptx` | Paparan PowerPoint 40 slide dengan catatan penyaji. |
| `Naskah_Akademik_Kerja_Sama_UNMER_Malang_KBRI_Dakar.pdf` | Naskah akademik dalam bentuk buku (A4, 46 halaman): sampul, kata pengantar, daftar isi, Bab I–IX, daftar pustaka, lampiran. |
| `data/countries.json` | Profil delapan negara: indikator, produk unggulan, calon mitra, lembaga penjaminan mutu, masalah kota, usulan KBRI, tingkat akses dan stabilitas, beserta tautan sumber. |
| `data/locations.json` | 57 geotag (koordinat tingkat kota atau kawasan) dengan kategori, catatan, dan sumber. |
| `assets/` | Peta wilayah statis, ilustrasi alur kerja sama, linimasa 2027–2029, dan foto Perpustakaan UCAD (CC BY-SA 3.0). |

Naskah akademik lengkap (dengan sampul, daftar isi, sembilan bab, daftar pustaka, dan lampiran) disimpan sebagai dokumen Claude: https://claude.ai/artifact/EFE8JPbPMwJi4ES4MPSXjL — dapat diunduh sebagai Word atau PDF dari dokumen tersebut.

## Cara kerja simulator

Skor kesesuaian = K (agenda negara) + M (mitra teridentifikasi) + D (rekam jejak prodi) + B (kesiapan bahasa) + R (akses dan stabilitas), masing-masing 1–3. Tier A 13–15, B 10–12, C 5–9. Klaster:

- **P1 Jalankan lebih dulu** — skor 13–15, daring.
- **P2 Siapkan 2028** — skor 10–12, daring.
- **P3 Mobilitas terpilih** — kegiatan fisik atau penerimaan, hanya ke negara dengan akses baik.
- **P4 Penjajakan** — skor 5–9, atau kegiatan fisik ke negara transisi (Mali, Guinea-Bissau).

Skenario tersimpan memakai `localStorage` peramban masing-masing.

## Catatan data

- Indikator kawasan dari paparan KBRI Dakar 10 Desember 2026 (IMF WEO, Bank Dunia WDI, UNDP HDR 2026, UNESCO UIS).
- Batas negara: Natural Earth 1:50 juta (paket `world-atlas`), domain publik.
- Calon mitra adalah bahan penjajakan, bukan kerja sama yang sudah disepakati.
- Koordinat geotag bersifat perkiraan pada tingkat kota.
