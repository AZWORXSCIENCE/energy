# Energi Angin

- **ID Konsep:** `energy.fundamentals.wind-energy`
- **Versi:** `0.1.0`

## Tujuan Pembelajaran

1. Menjelaskan asal-usul atmosferik angin dari pemanasan surya tidak merata dan perbedaan tekanan udara.
2. Menurunkan dan menghitung kerapatan daya angin serta ketergantungan kubik ($v^3$) daya angin ideal.
3. Memahami Batas Betz–Joukowsky (16/27 ≈ 59,26%) beserta asumsi ideal yang melandasinya.
4. Membuktikan mengapa merata-ratakan kecepatan angin lalu dipangkatkan tiga menghasilkan nilai berbeda dari rata-rata pangkat tiga kecepatan angin.
5. Mengenali distribusi Weibull kecepatan angin, faktor kapasitas, serta pertimbangan lingkungan energi angin.

## Penjelasan Intuitif

Angin adalah udara bermassa yang bergerak, sehingga membawa energi kinetik. Udara bergerak karena Matahari memanaskan permukaan Bumi secara tidak merata: udara hangat naik dan menciptakan tekanan lebih rendah, sehingga udara bertekanan lebih tinggi mengalir mengisinya. Makin cepat angin bertiup, bukan hanya tiap kilogram udara membawa energi kinetik lebih besar ($\propto v^2$), tetapi juga makin banyak massa udara yang melintasi luas sapuan setiap detik ($\propto v$), sehingga daya angin melonjak sebanding dengan pangkat tiga kecepatannya ($v^3$).

## Definisi Istilah Energi

- **Kerapatan Udara ($\rho$):** Massa udara per satuan volume (kg/m³; standar referensi permukaan laut 15 °C ≈ 1,225 kg/m³).
- **Kerapatan Daya Angin ($P/A$):** Fluks energi kinetik angin per satuan luas tegak lurus aliran, $\frac{1}{2}\rho v^3$ (W/m²).
- **Daya Angin Tersedia ($P_{\text{avail}}$):** Laju energi kinetik total melintasi luas sapuan $A$, yakni $\frac{1}{2}\rho A v^3$ (W).
- **Koefisien Daya ($C_P$):** Rasio tak berdimensi daya mekanik terekstraksi terhadap daya kinetik angin tersedia.
- **Batas Betz–Joukowsky:** Batas atas teoretis $C_{P,\max} = 16/27 \approx 59{,}26\%$ bagi cakram aktuator terbuka ideal dalam aliran satu dimensi tunak tak termampatkan.
- **Faktor Pola Energi ($K_e$):** Rasio $\langle v^3 \rangle / \langle v \rangle^3 \ge 1$ yang mengukur bias nonlinier akibat variabilitas kecepatan angin.
- **Distribusi Weibull:** Distribusi probabilitas dua parameter ($k, c$) untuk memodelkan sebaran frekuensi kecepatan angin.

## Hubungan dengan Fisika dan Matematika

Energi angin menghubungkan efisiensi energi (`energy.fundamentals.efficiency`) dan dinamika cuaca-iklim (`earth-science.atmosphere.weather-climate`). Fenomena $\langle v^3 \rangle \ge \langle v \rangle^3$ merupakan penerapan langsung **Ketaksamaan Jensen** untuk fungsi konveks $g(v) = v^3$ pada $v \ge 0$.

## Penjelasan Satuan Energi dan Daya

Periksa konsistensi dimensi kerapatan daya angin:
$$[\rho][v^3] = \frac{\text{kg}}{\text{m}^3}\cdot\frac{\text{m}^3}{\text{s}^3} = \frac{\text{kg}}{\text{s}^3} = \frac{\text{kg}\cdot\text{m}^2/\text{s}^3}{\text{m}^2} = \frac{\text{W}}{\text{m}^2}$$
Ketika dikalikan luas $A$ (m²), hasilnya bersatuan daya **watt (W)**. Baik $C_P$ maupun $K_e$ bersifat tak berdimensi (satuan `1`).

## Penjelasan Persamaan

$$\frac{P_{\text{avail}}}{A} = \frac{1}{2}\rho v^3, \qquad P_{\text{ext}} = C_P \cdot \frac{1}{2}\rho A v^3, \qquad C_P(a) = 4a(1-a)^2$$

$$K_e = \frac{\langle v^3 \rangle}{\langle v \rangle^3} \ge 1, \qquad f(v; k, c) = \frac{k}{c}\left(\frac{v}{c}\right)^{k-1}\exp\!\left[-\left(\frac{v}{c}\right)^k\right]$$

## Analogi yang Relevan

Mengapa rotor angin tidak dapat menyerap 100% energi angin? Bayangkan kincir air di saluran terbuka: jika kincir menghentikan aliran air hingga diam sama sekali ($v_{\text{hilir}} = 0$), air yang berhenti akan menyumbat saluran sehingga air baru tidak bisa lewat lagi. Agar energi terus masuk, fluida harus tetap mengalir keluar dengan sisa energi kinetik tertentu.

## Contoh Perhitungan Langkah demi Langkah

Seluruh data berikut adalah contoh sintetis ruang kelas.

**Contoh 1 — Kerapatan Daya dan Penskalaan Kubik:**
Dengan $\rho$ = 1,225 kg/m³, $A$ = 100 m², dan $v$ = 10,0 m/s:
- Kerapatan daya: $P/A$ = 0,5 × 1,225 × 10,0³ = 612,5 W/m².
- Daya tersedia: $P_{\text{avail}}$ = 612,5 × 100 = 61.250 W (61,25 kW).
- Jika kecepatan angin berlipat dua dari 5,0 m/s menjadi 10,0 m/s, daya tersedia naik (10 / 5)³ = 8,0 kali lipat.

**Contoh 2 — Batas Betz–Joukowsky dan Daya Terekstraksi:**
- Pada faktor induksi aksial $a = 1/3$, $C_P = 4(1/3)(2/3)^2 = 16/27 \approx 0{,}592593$ (59,26%), sehingga batas ideal daya terekstraksi Contoh 1 adalah (16/27) × 61.250 ≈ 36.296,30 W.
- Untuk $\rho$ = 1,2 kg/m³, $A$ = 50 m², $v$ = 10,0 m/s, dan $C_P$ = 0,40: $P_{\text{ext}}$ = 0,40 × 0,5 × 1,2 × 50 × 1000 = 12.000 W (12,0 kW).

**Contoh 3 — Bias Rata-Rata Kubik pada Pengamatan Sintetis:**
Misalkan tiga pengamatan berdurasi sama mencatat kecepatan angin $v$ = [3,0; 6,0; 9,0] m/s.
1. Rata-rata kecepatan: $\bar{v}$ = (3 + 6 + 9) / 3 = 6,0 m/s, sehingga $\bar{v}^3$ = 216,0 m³/s³.
2. Rata-rata pangkat tiga kecepatan: $\langle v^3 \rangle$ = (27 + 216 + 729) / 3 = 324,0 m³/s³.
3. Faktor Pola Energi: $K_e$ = 324,0 / 216,0 = 1,50. Daya rata-rata sesungguhnya 50% lebih tinggi daripada hasil memangkatkan tiga kecepatan rata-rata.

## Contoh Pemodelan Energi

Berkas `examples.py` menyediakan fungsi murni untuk menghitung kerapatan daya, rasio kubik ternormalisasi, kurva $C_P(a)$, perbandingan $\langle v^3 \rangle$ terhadap $\langle v \rangle^3$, dan fungsi kerapatan probabilitas Weibull. Implementasi ini bersifat edukatif dan bukan perangkat desain bilah turbin, perhitungan struktur mekanis, atau sistem kendali turbin nyata.

## Dampak Lingkungan pada Tingkat Konseptual

Pembangkitan angin tidak membakar bahan bakar dan memiliki jejak emisi gas rumah kaca daur hidup sangat rendah serta kebutuhan air operasional minimal. Meski demikian, manufaktur baja, beton, komposit bilah, dan magnet permanen tanah jarang (pada tipe generator tertentu), kebisingan akustik, pemanfaatan ruang lahan/laut, serta risiko terhadap satwa terbang tetap menjadi pertimbangan lingkungan yang perlu dikelola.

## Kesalahan Pemahaman Umum

1. **Memakai $\bar{v}^3$ untuk menghitung energi angin tahunan:** Selalu meremehkan potensi daya sebenarnya bila kecepatan angin berfluktuasi.
2. **Mengira Batas Betz–Joukowsky adalah jaminan kinerja turbin nyata:** Nilai 59,26% adalah batas atas ideal; turbin nyata selalu bekerja di bawahnya karena hambatan aerodinamika, pusaran (*wake*), dan rugi-rugi mekanik-listrik.
3. **Menganggap kecepatan angin tinggi tak terbatas selalu menghasilkan daya kubik tak terbatas:** Turbin nyata memiliki batas kecepatan operasi (*cut-in*, *rated*, dan *cut-out*).

## Latihan Konseptual

1. Mengapa dua lokasi dengan kecepatan angin rata-rata harian sama (6 m/s) dapat memiliki potensi energi angin sangat berbeda?
2. Jelaskan mengapa massa jenis udara yang lebih rendah di dataran tinggi memengaruhi daya angin pada kecepatan angin yang sama.

## Latihan Numerik

1. Hitung rasio daya angin tersedia jika kecepatan angin meningkat dari 4,0 m/s menjadi 6,0 m/s (pada $\rho$ dan $A$ tetap).
2. Dua pengamatan sintetis berdurasi sama mencatat $v$ = [2,0; 10,0] m/s. Hitung $\bar{v}$, $\bar{v}^3$, $\langle v^3 \rangle$, dan $K_e$.

## Jawaban dan Pembahasan

- **Konseptual 1:** Karena daya angin bergantung pada $\langle v^3 \rangle$; lokasi dengan variasi kecepatan angin lebih lebar (selama masih dalam rentang operasi) memiliki $K_e$ dan $\langle v^3 \rangle$ lebih besar dibanding angin konstan 6 m/s.
- **Konseptual 2:** Karena $P_{\text{avail}} = \frac{1}{2}\rho A v^3$ berbanding lurus dengan kerapatan udara $\rho$; udara yang lebih tipis menurunkan massa udara per detik yang melewati luas sapuan.
- **Numerik 1:** (6,0 / 4,0)³ = 1,5³ = 3,375 kali lipat.
- **Numerik 2:** $\bar{v}$ = (2 + 10) / 2 = 6,0 m/s, $\bar{v}^3$ = 216,0 m³/s³, $\langle v^3 \rangle$ = (8 + 1000) / 2 = 504,0 m³/s³, sehingga $K_e$ = 504 / 216 = 7/3 ≈ 2,333.

## Kesimpulan

Energi angin berasal dari sirkulasi atmosfer yang digerakkan Matahari dan mengikuti hukum kubik kecepatan $v^3$ pada aliran bebas ideal. Batas Betz–Joukowsky (16/27) menetapkan langit-langit hidrodinamika ekstraksi daya, sementara sifat konveks fungsi kubik menuntut analisis distribusi kecepatan angin agar potensi energi tidak salah taksir.
