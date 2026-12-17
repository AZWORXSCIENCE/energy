# Energi Surya

- **ID Konsep:** `energy.fundamentals.solar-energy`
- **Versi:** `0.1.0`

## Tujuan Pembelajaran

1. Menjelaskan Matahari sebagai sumber energi radiasi elektromagnetik dan pengaruh atmosfer terhadap cahaya langsung serta baur.
2. Membedakan **iradiansi surya** (kerapatan daya, W/m²) dari **iradiasi surya** (energi terakumulasi per luas, J/m² atau Wh/m²).
3. Mengintegrasikan data iradiansi sintetis terhadap waktu untuk menghitung energi keluaran ideal.
4. Menjelaskan konsep efek fotovoltaik, konversi termal surya, pengaruh suhu terhadap efisiensi PV, serta arti faktor kapasitas.
5. Menilai keunggulan dan keterbatasan lingkungan energi surya secara objektif.

## Penjelasan Intuitif

Matahari terus memancarkan energi elektromagnetik ke segala arah. Sebelum mencapai permukaan Bumi, sebagian radiasi diserap gas atmosfer dan sebagian lagi dihamburkan molekul udara serta awan. Energi radiasi yang tiba di permukaan dapat ditangkap oleh bahan semikonduktor (efek fotovoltaik) untuk menghasilkan listrik secara langsung, atau diserap oleh kolektor termal untuk memanaskan fluida.

## Definisi Istilah Energi

- **Radiasi Surya:** Energi gelombang elektromagnetik yang dipancarkan Matahari, didominasi spektrum gelombang pendek (~290–4000 nm).
- **Iradiansi Surya ($G$):** Kerapatan daya radiasi sesaat yang jatuh pada suatu permukaan (satuan W/m²).
- **Iradiasi Surya ($H$):** Energi radiasi total yang terkumpul per satuan luas selama selang waktu tertentu (satuan J/m² atau kWh/m²).
- **DNI (*Direct Normal Irradiance*):** Iradiansi berkas langsung Matahari pada bidang tegak lurus sinar.
- **DHI (*Diffuse Horizontal Irradiance*):** Iradiansi baur akibat hamburan atmosfer dan awan pada bidang horizontal.
- **GHI (*Global Horizontal Irradiance*):** Total iradiansi pada bidang horizontal, $\text{GHI} = \text{DNI}\cos\theta_z + \text{DHI}$.
- **Efek Fotovoltaik:** Pembangkitan tegangan dan arus listrik ketika foton berenergi cukup mengeksitasi elektron melintasi celah pita (*bandgap*) semikonduktor pada sambungan p–n.
- **Energi Termal Surya:** Pemanfaatan radiasi surya menjadi energi panas untuk pemanasan langsung atau pembangkit listrik termal surya terkonsentrasi (CSP).
- **Faktor Kapasitas (*Capacity Factor*, CF):** Rasio deskriptif antara energi listrik aktual yang dihasilkan selama suatu periode terhadap energi maksimum jika beroperasi penuh pada daya terpasang sepanjang periode tersebut.

## Hubungan dengan Fisika dan Matematika

Konsep ini memadukan efisiensi konversi (`energy.fundamentals.efficiency`) dengan dinamika atmosfer dan cuaca-iklim (`earth-science.atmosphere.weather-climate`). Secara matematis, iradiasi diperoleh dari integral iradiansi terhadap waktu, yang untuk data diskret dihitung memakai aturan trapesium.

## Penjelasan Satuan Energi dan Daya

Perhatikan pasangan besaran berikut agar tidak tertukar:
- **Iradiansi** = kerapatan **daya** (W/m² = J·s⁻¹·m⁻²).
- **Iradiasi** = kerapatan **energi** (J/m² atau kWh/m², dengan 1 kWh/m² = 3,6 MJ/m²).
- **Kapasitas Terpasang** = batas daya nominal (W atau kW), bukan jumlah energi yang dihasilkan.

## Penjelasan Persamaan

$$\text{GHI} = \text{DNI}\cos\theta_z + \text{DHI}, \qquad H = \int_{t_1}^{t_2} G(t)\,dt, \qquad E_{\text{out}} = \eta A H$$

$$\eta(T_c) = \eta_{\text{ref}}\left[1 - \beta(T_c - T_{\text{ref}})\right], \qquad \text{CF} = \frac{E_{\text{actual}}}{P_{\text{rated}}\Delta t}$$

Koefisien suhu $\beta > 0$ menunjukkan bahwa kenaikan suhu sel surya di atas suhu referensi (25 °C) menurunkan efisiensi listrik secara mendekati linear pada rentang operasi normal.

## Analogi yang Relevan

**Iradiansi (W/m²)** mirip intensitas curah hujan sesaat (milimeter per jam), sedangkan **iradiasi (J/m² atau kWh/m²)** mirip total tinggi air hujan (milimeter) yang terkumpul di penakar hujan setelah beberapa jam. Luas kolektor $A$ ibarat luas mulut ember penampung hujan.

## Contoh Perhitungan Langkah demi Langkah

Seluruh angka berikut adalah **dataset sintetis ruang kelas**, bukan prakiraan cuaca atau produksi listrik nyata.

**Contoh 1 — Komponen GHI:**
Misalkan DNI = 800 W/m², sudut zenit $\theta_z$ = 60° ($\cos 60^\circ$ = 0,5), dan DHI = 150 W/m².
- GHI = 800 × 0,5 + 150 = 550,0 W/m².

**Contoh 2 — Integrasi Trapesium dan Keluaran Energi Ideal:**
Data sintetis 6 titik per jam: $t$ = [0, 3600, 7200, 10800, 14400, 18000] s dengan $G$ = [0, 300, 600, 800, 600, 200] W/m².
1. Rata-rata tiap selang 1 jam: 150, 450, 700, 700, 400 W/m² (jumlah = 2400 W/m²).
2. Iradiasi total: $H$ = 3600 s × 2400 W/m² = 8.640.000 J/m² = 8,64 MJ/m² = 2,40 kWh/m².
3. Untuk luas kolektor $A$ = 10,0 m² dan $\eta$ = 0,20: $E_{\text{out}}$ = 0,20 × 10,0 × 8,64 MJ = 17,28 MJ = 4,80 kWh.

**Contoh 3 — Pengaruh Suhu dan Faktor Kapasitas:**
- Dengan $\eta_{\text{ref}}$ = 0,20 pada 25 °C, $\beta$ = 0,004 °C⁻¹, dan suhu sel $T_c$ = 45 °C:
  $\eta(45\,^\circ\text{C})$ = 0,20 × [1 − 0,004(45 − 25)] = 0,20 × 0,92 = 0,184 (18,4%).
- Jika sistem $P_{\text{rated}}$ = 1000 W menghasilkan $E_{\text{actual}}$ = 17,28 MJ dalam satu hari ($\Delta t$ = 86.400 s):
  CF = 17,28 × 10⁶ / (1000 × 86.400) = 0,20 (20,0%).

## Contoh Pemodelan Energi

Fungsi-fungsi dalam `examples.py` menghitung GHI, mengintegrasikan profil iradiansi secara deterministik, memperhitungkan sensitivitas suhu linear, serta menghitung faktor kapasitas dengan validasi batas sudut zenit (0–90°) dan waktu menaik ketat. Model ini bersifat edukatif dan bukan alat perancangan instalasi PLTS, pengkabelan, ataupun penentuan kapasitas inverter.

## Dampak Lingkungan pada Tingkat Konseptual

Energi surya tidak menghasilkan emisi pembakaran saat beroperasi, sehingga secara signifikan lebih rendah emisi gas rumah kaca dibanding bahan bakar fosil. Meski demikian, pembuatan sel silikon, penggunaan lahan pada skala utilitas, kebutuhan air dalam proses manufaktur, serta pemakaian logam mulia tertentu pada elektronika daya tetap menimbulkan dampak lingkungan daur hidup.

## Kesalahan Pemahaman Umum

1. **Mengira iradiansi dan iradiasi sama:** Iradiansi adalah laju daya per luas (W/m²), sedangkan iradiasi adalah total energi per luas (J/m² atau kWh/m²).
2. **Mengira cuaca semakin panas selalu menaikkan efisiensi panel PV:** Sinar lebih terang menaikkan arus, tetapi suhu sel yang tinggi menurunkan tegangan dan efisiensi listrik.
3. **Menyamakan faktor kapasitas dengan efisiensi konversi:** Faktor kapasitas mencerminkan ketersediaan sumber daya surya sepanjang siklus siang-malam, bukan rasio listrik terhadap cahaya yang jatuh.

## Latihan Konseptual

1. Mengapa sistem termal surya terkonsentrasi (CSP) hanya dapat memanfaatkan DNI, sedangkan panel fotovoltaik datar juga dapat memanfaatkan DHI?
2. Mengapa faktor kapasitas surya di permukaan Bumi selalu jauh di bawah 100% meskipun panel beroperasi optimal di siang hari?

## Latihan Numerik

1. Pada suatu pengamatan sintetis, DNI = 600 W/m², $\theta_z$ = 0°, dan DHI = 100 W/m². Hitung GHI.
2. Jika suatu profil konstan $G$ = 500 W/m² berlangsung selama 4 jam (14.400 s), hitung iradiasi $H$ dalam MJ/m² dan kWh/m².

## Jawaban dan Pembahasan

- **Konseptual 1:** Optik pemfokus (cermin/lensa) hanya dapat memfokuskan sinar sejajar dari piringan Matahari (DNI), sedangkan cahaya baur (DHI) datang dari seluruh penjuru langit sehingga tidak dapat difokuskan ke satu titik penerima.
- **Konseptual 2:** Karena Bumi berotasi sehingga sekitar separuh waktu adalah malam hari ($G = 0$), serta sudut elevasi Matahari dan tutupan awan berubah-ubah sepanjang hari dan musim.
- **Numerik 1:** $\cos 0^\circ = 1$, sehingga GHI = 600(1) + 100 = 700 W/m².
- **Numerik 2:** $H$ = 500 W/m² × 14.400 s = 7,2 × 10⁶ J/m² = 7,20 MJ/m² = 2,00 kWh/m².

## Kesimpulan

Energi surya mengubah radiasi elektromagnetik Matahari menjadi listrik atau panas melalui mekanisme fotovoltaik dan termal. Pemisahan tegas antara iradiansi dan iradiasi, pemahaman peredaman atmosfer, sensitivitas suhu sel, serta interpretasi faktor kapasitas menjadi dasar ilmiah untuk menganalisis potensi dan keterbatasan sistem surya.
