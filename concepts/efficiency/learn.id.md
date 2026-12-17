# Efisiensi Energi

- **ID Konsep:** `energy.fundamentals.efficiency`
- **Versi:** `0.1.0`

## Tujuan Pembelajaran

1. Mendefinisikan efisiensi konversi energi sebagai rasio tak berdimensi dan persentase beserta batas fisiknya.
2. Menghitung efisiensi gabungan proses berurutan (*sequential*) dan menjelaskan kapan perkalian efisiensi tidak berlaku.
3. Menjelaskan batas efisiensi Carnot serta perbedaan antara efisiensi konversi dan Koefisien Kinerja (COP).
4. Membuktikan secara ilmiah mengapa $\text{COP} > 1$ pada pompa kalor tidak melanggar Hukum Kekekalan Energi.
5. Membedakan efisiensi energi, konservasi energi, intensitas energi, dan efek pantul (*rebound effect*), serta merambatkan ketidakpastian pengukuran.

## Penjelasan Intuitif

Ketika kita memasukkan 5000 J energi ke dalam suatu proses dan hanya 1750 J yang keluar dalam bentuk layanan yang diinginkan, berarti 35% berhasil dimanfaatkan dan 65% sisanya terdisipasi sebagai panas buangan. Efisiensi energi adalah ukuran seberapa besar porsi energi masukan yang benar-benar menjadi keluaran berguna. Semakin tinggi efisiensi, semakin kecil energi masukan yang dibutuhkan untuk layanan yang sama.

## Definisi Istilah Energi

- **Efisiensi Energi ($\eta$):** Rasio tak berdimensi antara keluaran energi berguna terhadap total masukan energi pada batas sistem tertentu, $\eta = E_{\text{useful}}/E_{\text{in}}$.
- **Efisiensi Gabungan ($\eta_{\text{total}}$):** Efisiensi keseluruhan dari rangkaian beberapa tahap konversi berurutan.
- **Efisiensi Carnot ($\eta_{\text{Carnot}}$):** Batas atas teoretis efisiensi mesin kalor reversibel ideal yang bekerja antara suhu mutlak tandon panas $T_H$ dan tandon dingin $T_C$.
- **Koefisien Kinerja (COP):** Ukuran kinerja siklus pemindah kalor (pompa kalor atau mesin pendingin) berupa rasio kalor yang dipindahkan terhadap kerja masukan.
- **Intensitas Energi ($I_E$):** Jumlah energi yang digunakan per satuan keluaran fisik atau aktivitas ekonomi (misalnya MJ per unit produk atau energi primer per PDB).
- **Konservasi Energi (Perilaku):** Pengurangan pemakaian energi total melalui perubahan perilaku atau pengurangan kebutuhan layanan, berbeda dari efisiensi teknis yang mempertahankan layanan dengan energi lebih sedikit.
- **Efek Pantul (*Rebound Effect*):** Fenomena ketika peningkatan efisiensi membuat biaya layanan energi lebih murah sehingga mendorong kenaikan pemakaian dan mengurangi sebagian penghematan energi yang diperkirakan.

## Hubungan dengan Fisika dan Matematika

Efisiensi berakar pada persamaan linear rasio (`math.algebra.linear-equations`) dan neraca energi (`energy.fundamentals.energy-conversion`). Batas atas mesin kalor berasal dari Hukum Kedua Termodinamika, sedangkan analisis ketidakpastian pengukuran memanfaatkan aturan perambatan galat statistik (JCGM GUM).

## Penjelasan Satuan Energi dan Daya

Karena $\eta = E_{\text{useful}}/E_{\text{in}}$ membagi besaran bersatuan joule dengan joule (atau watt dengan watt pada keadaan tunak), **efisiensi dan COP bersifat tak berdimensi (satuan `1`)**. Persentase (`%`) hanyalah faktor 0,01 (misalnya 0,35 = 35%). Pada rumus Carnot, suhu **wajib** memakai satuan mutlak **kelvin (K)**, bukan derajat Celsius ($T[\text{K}] = t[^\circ\text{C}] + 273{,}15$).

## Penjelasan Persamaan

$$\eta = \frac{E_{\text{useful}}}{E_{\text{in}}}, \qquad \eta_{\text{total}} = \prod_{i=1}^{n} \eta_i, \qquad \eta_{\text{Carnot}} = 1 - \frac{T_C}{T_H}$$

$$\text{COP}_{\text{HP}} = \frac{Q_H}{W_{\text{in}}}, \qquad \text{COP}_R = \frac{Q_C}{W_{\text{in}}}, \qquad I_E = \frac{E}{Y}$$

Perkalian $\eta_{\text{total}} = \eta_1 \eta_2 \cdots \eta_n$ **hanya sah** jika tahapan tersusun seri murni tanpa cabang, tanpa daur ulang panas buangan, dan tanpa masukan energi tambahan di tengah proses.

## Analogi yang Relevan

Bayangkan rantai tiga ember bocor yang saling menuangkan air secara berurutan. Jika ember pertama mempertahankan 40% air, ember kedua 90%, dan ember ketiga 80%, air yang sampai di ujung bukanlah rata-rata ketiganya, melainkan hasil kali 0,40 × 0,90 × 0,80 = 0,288 (28,8%). Sebaliknya, pompa kalor lebih mirip pompa air yang menggunakan sedikit tenaga listrik untuk memindahkan air yang sudah tersedia dari sumur rendah ke tangki tinggi—ia memindahkan energi, bukan menciptakannya.

## Contoh Perhitungan Langkah demi Langkah

Seluruh data berikut adalah contoh sintetis pembelajaran.

**Contoh 1 — Efisiensi Konversi:**
$E_{\text{in}}$ = 5000 J, $E_{\text{useful}}$ = 1750 J.
- $\eta$ = 1750 / 5000 = 0,35 atau 35,0%. Rugi-rugi terdisipasi sebesar 3250 J (65,0%).

**Contoh 2 — Efisiensi Berurutan:**
Tiga tahap seri memiliki efisiensi 0,40, 0,90, dan 0,80.
- $\eta_{\text{total}}$ = 0,40 × 0,90 × 0,80 = 0,288 (28,8%).

**Contoh 3 — Batas Carnot dan COP Pompa Kalor:**
- Mesin kalor Carnot antara $T_C$ = 300 K dan $T_H$ = 600 K: $\eta_{\text{Carnot}} = 1 - 300/600$ = 0,50 (50,0%).
- Pompa kalor menyerap $Q_C$ = 900 J dari udara dingin dan memakai kerja $W_{\text{in}}$ = 300 J, sehingga menyalurkan $Q_H$ = 900 + 300 = 1200 J ke ruangan: $\text{COP}_{\text{HP}}$ = 1200 / 300 = 4,0 dan $\text{COP}_R$ = 900 / 300 = 3,0. Hukum kekekalan terpenuhi penuh (900 + 300 = 1200 J).
- Batas Carnot pompa kalor antara 0 °C (273,15 K) dan 20 °C (293,15 K): $\text{COP}_{\text{HP,C}}$ = 293,15 / 20,0 = 14,6575.

**Contoh 4 — Ketidakpastian Pengukuran (GUM) dan Intensitas Energi:**
- Jika $E_{\text{useful}}$ = 500 ± 15 J (3,0%) dan $E_{\text{in}}$ = 1000 ± 40 J (4,0%): $\eta$ = 0,500, ketidakpastian relatif = $\sqrt{0{,}03^2 + 0{,}04^2}$ = 0,05 (5,0%), sehingga $u(\eta)$ = 0,500 × 0,05 = 0,025 ($\eta$ = 0,500 ± 0,025).
- Intensitas energi untuk $E$ = 1,80 MJ dan keluaran $Y$ = 600 unit: $I_E$ = 3000 J/unit.

## Contoh Pemodelan Energi

Pada berkas `examples.py`, setiap fungsi memvalidasi kondisi batas krusial: menolak masukan energi nol ($E_{\text{in}} \le 0$), menolak efisiensi di luar $[0, 1]$, menolak $T_C \ge T_H$, menolak nilai tak hingga (`NaN`/`inf`), serta memisahkan perhitungan COP pemanasan dan pendinginan agar tidak tertukar dengan efisiensi konversi.

## Dampak Lingkungan pada Tingkat Konseptual

Peningkatan efisiensi mengurangi kebutuhan bahan bakar dan emisi per satuan layanan energi. Namun tinjauan empiris pada layanan rumah tangga di negara OECD menyimpulkan bahwa efek pantul langsung umumnya di bawah 30%, yang berarti sebagian—tetapi biasanya bukan seluruh—penghematan teknis dapat tergerus oleh peningkatan konsumsi.

## Kesalahan Pemahaman Umum

1. **Menganggap COP = 4 berarti efisiensi 400% yang melanggar hukum fisika:** Salah; COP adalah rasio pemindahan kalor terhadap kerja, bukan konversi seluruh masukan energi.
2. **Memakai derajat Celsius langsung ke rumus Carnot:** Menghasilkan hasil keliru dan tak bermakna secara termodinamika; suhu wajib dalam kelvin.
3. **Membandingkan efisiensi perangkat berbeda batas sistem:** Perbandingan harus memakai batas sistem yang setara (misalnya sama-sama dari energi primer).

## Latihan Konseptual

1. Mengapa efisiensi gabungan suatu rantai seri tidak pernah lebih besar daripada efisiensi tahap terendahnya?
2. Jelaskan perbedaan efisiensi energi dan konservasi energi dalam konteks penerangan ruang belajar.

## Latihan Numerik

1. Sebuah sistem dua tahap seri memiliki $\eta_1$ = 0,50 dan $\eta_2$ = 0,85. Hitung efisiensi gabungan dan fraksi energi yang hilang.
2. Hitung efisiensi maksimum Carnot suatu mesin kalor yang bekerja antara 27 °C dan 327 °C.

## Jawaban dan Pembahasan

- **Konseptual 1:** Karena setiap tahap memenuhi $0 \le \eta_i \le 1$, mengalikan bilangan dengan faktor $\le 1$ tidak pernah memperbesar nilainya: $\prod \eta_i \le \min(\eta_i)$.
- **Konseptual 2:** Mengganti lampu lama dengan lampu berdaya lebih rendah untuk tingkat pencahayaan sama adalah **efisiensi energi**; mematikan lampu saat ruangan kosong adalah **konservasi energi**.
- **Numerik 1:** $\eta_{\text{total}}$ = 0,50 × 0,85 = 0,425 (42,5%); fraksi energi hilang = 1 − 0,425 = 0,575 (57,5%).
- **Numerik 2:** Konversi ke kelvin: $T_C$ = 27 + 273,15 = 300,15 K, $T_H$ = 327 + 273,15 = 600,15 K. Dengan nilai tepat: $\eta_{\text{Carnot}} = 1 - 300{,}15/600{,}15 \approx 0{,}499875$ (≈ 50,0%).

## Kesimpulan

Efisiensi energi merupakan ukuran kuantitatif tak berdimensi atas seberapa efektif energi masukan diubah menjadi keluaran berguna. Pemahaman batas termodinamika Carnot, perbedaan COP, ketergantungan pada batas sistem, ketidakpastian pengukuran, serta efek pantul memastikan evaluasi kinerja energi dilakukan secara jujur dan akurat.
