# Keberlanjutan Energi

- **ID Konsep:** `energy.fundamentals.sustainability`
- **Versi:** `0.1.0`

## Tujuan Pembelajaran

1. Mendefinisikan keberlanjutan energi dalam kerangka pembangunan berkelanjutan serta membedakan sumber energi terbarukan dan tak terbarukan.
2. Menghitung agregasi setara karbon dioksida (CO₂e) menggunakan faktor GWP-100 dan memahami pengaruh pembaruan edisi IPCC.
3. Membedakan emisi operasional dari emisi daur hidup (*cradle-to-grave*) melalui Penilaian Daur Hidup (LCA) berdasarkan SNI ISO 14040:2016 / 14044:2017.
4. Menghitung intensitas emisi daur hidup per unit fungsional (1 kWh), rata-rata tertimbang bauran listrik, dan Waktu Pengembalian Energi (*Energy Payback Time*, EPBT) pada dataset hipotetis.
5. Menganalisis pertukaran (*trade-off*) lingkungan terkait kebutuhan mineral kritis, lahan, air, ekonomi sirkular, serta ketidakpastian penilaian.

## Penjelasan Intuitif

Sering terdengar klaim bahwa energi surya atau angin "nol dampak lingkungan" karena tidak memiliki cerobong asap. Secara ilmiah, pernyataan tersebut kurang tepat: meskipun emisi pembakaran saat beroperasi memang nol, pembuatan panel silikon, menara baja, beton fondasi, baterai litium, serta pengolahan limbah akhir hayat tetap memerlukan energi, mineral, air, dan lahan. Keberlanjutan energi menuntut kita melihat **keseluruhan daur hidup** secara adil per satuan energi berguna yang dihasilkan.

## Definisi Istilah Energi

- **Pembangunan Berkelanjutan:** Pembangunan yang memenuhi kebutuhan masa kini tanpa mengorbankan kemampuan generasi mendatang memenuhi kebutuhannya sendiri (Laporan Brundtland, WCED 1987).
- **Energi Terbarukan vs. Tak Terbarukan:** Terbarukan pulih alami pada skala waktu manusia (surya, angin, air, panas bumi); tak terbarukan berasal dari cadangan geologis terbatas (batubara, minyak, gas alam, uranium).
- **Gas Rumah Kaca (GRK) & Setara CO₂ (CO₂e):** Gas penyerap radiasi inframerah (CO₂, CH₄, N₂O) yang diagregasi memakai Potensi Pemanasan Global (*Global Warming Potential*, GWP) pada rentang waktu tertentu (umumnya 100 tahun, GWP-100).
- **Penilaian Daur Hidup (LCA):** Metode standar empat tahap (tujuan & ruang lingkup, inventarisasi, penilaian dampak, interpretasi) berdasarkan ISO 14040/14044 (diadopsi di Indonesia sebagai SNI ISO 14040:2016 dan SNI ISO 14044:2017).
- **Unit Fungsional:** Satuan layanan terukur yang menjadi dasar perbandingan setara antarsistem (misalnya **1 kWh listrik** yang dikirim).
- **Batas Sistem (*System Boundary*):** Cakupan proses yang masuk hitungan (*cradle-to-grave* dari penambangan hingga pembongkaran, versus operasional saja).
- **Energi Terkandung (*Embodied Energy*):** Total energi yang dikonsumsi selama pembuatan, transportasi, pemasangan, dan pembongkaran infrastruktur energi.
- **Intensitas Karbon:** Massa emisi GRK per satuan energi berguna (g CO₂e/kWh).
- **Eksternalitas Lingkungan & Ekonomi Sirkular:** Eksternalitas adalah biaya kerusakan lingkungan yang tak tercakup harga pasar langsung; ekonomi sirkular menekan ekstraksi bahan mentah lewat desain awet, guna ulang, dan daur ulang.

## Hubungan dengan Fisika dan Matematika

Konsep ini memadukan seluruh modul energi surya, angin, dan penyimpanan energi dengan aljabar rata-rata tertimbang, normalisasi unit fungsional, dan neraca massa/energi daur hidup.

## Penjelasan Satuan Energi dan Daya

Dalam LCA kelistrikan, unit fungsional baku adalah **1 kWh listrik** (3,6 MJ). Intensitas emisi umumnya dinyatakan dalam **g CO₂e/kWh** (secara numerik sama dengan kg CO₂e/MWh), sedangkan konsumsi air terdisipasi dinyatakan dalam **L/kWh** (sama dengan m³/MWh).

## Penjelasan Persamaan

$$m_{\text{CO}_2\text{e}} = \sum_i m_i \cdot \text{GWP}_i, \qquad \text{EF}_{\text{LC}} = \frac{E_{\text{up}} + E_{\text{op}} + E_{\text{down}}}{E_{\text{life}}}$$

$$\overline{\text{EF}} = \frac{\sum_j E_j \cdot \text{EF}_j}{\sum_j E_j}, \qquad \text{EPBT} = \frac{E_{\text{embodied}}}{E_{\text{annual,net}}}$$

## Analogi yang Relevan

Membandingkan dua pembangkit hanya dari emisi saat beroperasi mirip menilai biaya memiliki kendaraan hanya dari harga bahan bakar per kilometer tanpa menghitung biaya pembuatan mobil dan pembuangannya. Penilaian Daur Hidup (LCA) menjumlahkan seluruh "biaya lingkungan" dari hulu hingga hilir lalu membaginya dengan total kilometer (atau total kWh) yang dihasilkan sepanjang umur pakai.

## Contoh Perhitungan Langkah demi Langkah

Seluruh angka berikut adalah **dataset hipotetis pembelajaran** (bukan statistik resmi suatu negara).

**Contoh 1 — Agregasi CO₂e dan Sensitivitas Edisi GWP IPCC:**
Suatu proses hipotetis melepas 100 kg CO₂, 2,0 kg CH₄ fosil, dan 0,5 kg N₂O.
- Versi asli IPCC AR6 WGI Tabel 7.15 (2021: GWP-100 = 1,0; 29,8; 273):
  $m_{\text{CO}_2\text{e}}$ = 100(1,0) + 2,0(29,8) + 0,5(273) = 100 + 59,6 + 136,5 = 296,1 kg CO₂e.
- Versi ralat resmi IPCC AR6 WGI (Oktober 2025: GWP-100 = 1,0; 28,1; 267):
  $m_{\text{CO}_2\text{e}}$ = 100(1,0) + 2,0(28,1) + 0,5(267) = 100 + 56,2 + 133,5 = 289,7 kg CO₂e.
Perbedaan 2,16% ini muncul murni dari pembaruan faktor fisik GWP, sehingga edisi GWP wajib selalu dicantumkan.

**Contoh 2 — Intensitas Emisi Daur Hidup:**
Pembangkit terbarukan hipotetis memiliki emisi hulu 120.000 kg CO₂e, operasional 0 kg CO₂e, hilir 15.000 kg CO₂e, serta produksi sepanjang umur 4.500.000 kWh:
- Total emisi = 135.000 kg = 135.000.000 g CO₂e.
- $\text{EF}_{\text{LC}}$ = 135.000.000 / 4.500.000 = 30,0 g CO₂e/kWh.

**Contoh 3 — Rata-Rata Tertimbang Bauran Listrik dan EPBT:**
- Bauran hipotetis 1000 kWh terdiri dari 500 kWh (40 g/kWh), 300 kWh (15 g/kWh), dan 200 kWh (500 g/kWh):
  $$\overline{\text{EF}} = \frac{500(40) + 300(15) + 200(500)}{1000} = \frac{20{,}000 + 4{,}500 + 100{,}000}{1000} = 124{,}5\,\text{g CO}_2\text{e/kWh}$$
- Jika energi terkandung 2500 MJ dan keluaran neto tahunan 1000 MJ/tahun (pada basis energi seragam): EPBT = 2500 / 1000 = 2,50 tahun.

## Contoh Pemodelan Energi

Berkas `examples.py` mengimplementasikan fungsi murni untuk agregasi CO₂e dengan tabel GWP eksplisit, perhitungan intensitas emisi daur hidup, rata-rata tertimbang bauran, EPBT, serta normalisasi multi-dampak (GRK, air, energi terkandung) ke unit fungsional 1 kWh secara transparan.

## Dampak Lingkungan pada Tingkat Konseptual

Kompilasi LCA terharmonisasi (NREL 2021) menunjukkan median emisi GRK daur hidup pembangkit fosil (batubara ~1001, minyak ~840, gas alam ~486 g CO₂e/kWh) jauh melampaui surya PV (~43), angin (~13), hidro (~21), dan nuklir (~13 g CO₂e/kWh). Namun transisi energi bersih memicu peningkatan permintaan mineral kritis (litium, nikel, kobalt, tembaga, logam tanah jarang), kebutuhan penyimpanan energi bagi sumber intermiten, serta pengelolaan lahan dan daur ulang limbah.

## Kesalahan Pemahaman Umum

1. **Menganggap teknologi terbarukan berdampak lingkungan nol:** Salah; emisi operasional nol tidak menghapus emisi dan jejak material hulu-hilir.
2. **Menghitung rata-rata bauran listrik tanpa pembobotan produksi energi:** Rata-rata aritmetika polos menyesatkan jika pangsa produksi tiap pembangkit berbeda.
3. **Menyamakan hasil studi satu wilayah sebagai angka universal dunia:** Faktor iradiansi, angin, bauran listrik pabrik, dan kebocoran metana lokal membuat angka LCA memiliki rentang ketidakpastian nyata.

## Latihan Konseptual

1. Mengapa membandingkan dua teknologi pembangkit tanpa menyamakan unit fungsional dan batas sistem bersifat tidak sah secara ilmiah?
2. Jelaskan perbedaan antara temuan ilmiah LCA dan keputusan kebijakan energi.

## Latihan Numerik

1. Bauran hipotetis 500 kWh terdiri atas 400 kWh bersumber 20 g CO₂e/kWh dan 100 kWh bersumber 470 g CO₂e/kWh. Hitung intensitas rata-rata tertimbangnya.
2. Suatu aset energi hipotetis memiliki energi terkandung 3600 MJ dan menghasilkan 1200 MJ/tahun (basis energi setara). Hitung EPBT-nya.

## Jawaban dan Pembahasan

- **Konseptual 1:** Karena perbedaan batas sistem (misalnya satu hanya menghitung operasional sementara lainnya *cradle-to-grave*) atau perbedaan satuan keluaran menghasilkan perbandingan yang timpang dan bias.
- **Konseptual 2:** LCA ilmiah mengkuantifikasi aliran fisik, dampak potensial, dan ketidakpastian secara objektif; sedangkan kebijakan energi menambahkan prioritas nilai sosial, ekonomi, keamanan pasokan, dan keadilan antarwilayah.
- **Numerik 1:** $\overline{\text{EF}}$ = [400(20) + 100(470)] / 500 = (8000 + 47.000) / 500 = 55.000 / 500 = 110,0 g CO₂e/kWh.
- **Numerik 2:** EPBT = 3600 / 1200 = 3,0 tahun.

## Kesimpulan

Keberlanjutan energi menuntut akuntansi daur hidup berbasis unit fungsional yang konsisten, transparansi versi metrik GRK dan ketidakpastian, serta kesadaran penuh atas *trade-off* antara iklim, mineral, air, lahan, dan keandalan sistem.
