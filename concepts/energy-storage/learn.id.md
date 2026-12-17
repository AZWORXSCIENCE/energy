# Penyimpanan Energi

- **ID Konsep:** `energy.fundamentals.energy-storage`
- **Versi:** `0.1.0`

## Tujuan Pembelajaran

1. Menjelaskan peran penyimpanan energi sebagai proses pergeseran waktu (*time-shifting*) antara ketersediaan pasokan dan permintaan energi.
2. Membedakan kapasitas energi (J atau kWh), kapasitas daya (W atau kW), durasi pelepasan (s atau jam), dan status muatan (SoC).
3. Menyusun model akuntansi energi penyimpanan diskret terbatas lengkap dengan efisiensi pengisian, pelepasan, efisiensi pulang-pergi, dan pelepasan mandiri (*self-discharge*).
4. Memverifikasi kekekalan energi pada simulasi beberapa langkah waktu.
5. Membandingkan kategori penyimpanan elektrokimia, gravitasi, termal, dan mekanik beserta pertimbangan lingkungan dan materialnya.

## Penjelasan Intuitif

Matahari bersinar paling kuat di siang hari, sedangkan permintaan listrik rumah tangga sering memuncak pada malam hari. Penyimpanan energi berfungsi menjembatani selisih waktu ini: saat pasokan berlebih, energi disimpan ke dalam suatu medium (seperti potensial gravitasi air di waduk atas, ikatan kimia baterai, atau panas dalam garam cair); saat permintaan melampaui pasokan, energi dilepaskan kembali. Penyimpanan energi tidak menciptakan energi baru, melainkan memindahkannya lintas waktu dengan sejumlah kerugian konversi.

## Definisi Istilah Energi

- **Kapasitas Energi ($E_{\text{cap}}$):** Jumlah maksimum energi berguna yang dapat ditampung sistem penyimpanan (J, kWh, MWh).
- **Kapasitas Daya ($P_{\text{rated}}$):** Laju maksimum pengisian atau pelepasan daya (W, kW, MW).
- **Durasi Penyimpanan ($t_{\text{dur}}$):** Waktu nominal pelepasan penuh pada daya terpasang, $t_{\text{dur}} = E_{\text{cap}} / P_{\text{rated}}$.
- **Status Muatan / Keadaan Pengisian (SoC):** Rasio energi tersimpan terhadap kapasitas maksimum, $\text{SoC}_t = E_t / E_{\text{cap}} \in [0, 1]$.
- **Efisiensi Pulang-Pergi (*Round-Trip Efficiency*, $\eta_{\text{RT}}$):** Rasio energi keluaran yang berhasil dilepaskan kembali terhadap energi masukan saat pengisian dalam satu siklus utuh ($\eta_{\text{RT}} = \eta_{\text{chg}}\eta_{\text{dis}}$ tanpa jeda siaga).
- **Pelepasan Mandiri (*Self-Discharge*, $\delta$):** Kehilangan energi tersimpan secara perlahan saat sistem dalam keadaan siaga (*standby*).

## Hubungan dengan Fisika dan Matematika

Konsep ini memperluas neraca energi (`energy.fundamentals.energy-conversion`) dan hukum kekekalan energi (`physics.mechanics.energy-conservation`) dengan membiarkan suku perubahan energi tersimpan $\Delta E_{\text{sys}} = E_{t+1} - E_t$ bernilai tak nol antarlangkah waktu, dibatasi oleh $0 \le E_t \le E_{\text{cap}}$.

## Penjelasan Satuan Energi dan Daya

Memisahkan **kapasitas daya (MW)** dari **kapasitas energi (MWh)** sangat krusial:
- Sistem penyimpanan **2,5 MW / 10 MWh** memiliki durasi nominal 10 MWh / 2,5 MW = 4,0 jam (14.400 s).
- Dalam satuan SI: 10 MWh = 10 × 3,6 GJ = 36 GJ, sehingga $t_{\text{dur}}$ = 3,6 × 10¹⁰ J / (2,5 × 10⁶ W) = 14.400 s.

## Penjelasan Persamaan

$$t_{\text{dur}} = \frac{E_{\text{cap}}}{P_{\text{rated}}}, \qquad \eta_{\text{RT}} = \eta_{\text{chg}}\eta_{\text{dis}}, \qquad \text{SoC}_t = \frac{E_t}{E_{\text{cap}}}$$

$$E_{t+1} = (1 - \delta)E_t + \eta_{\text{chg}}E_{\text{chg},t} - \frac{E_{\text{dis},t}}{\eta_{\text{dis}}}, \qquad 0 \le E_{t+1} \le E_{\text{cap}}$$

Hukum kekekalan global melintasi seluruh langkah waktu:
$$E_0 + \sum E_{\text{chg},t} = E_T + \sum E_{\text{dis},t} + E_{\text{losses,total}}$$

## Analogi yang Relevan

Bayangkan tangki air dengan dua pipa: **ukuran tangki** adalah kapasitas energi ($E_{\text{cap}}$), **diameter pipa maksimum** adalah kapasitas daya ($P_{\text{rated}}$), **waktu mengosongkan tangki penuh lewat pipa maksimal** adalah durasi penyimpanan ($t_{\text{dur}}$), **tetesan bocor halus saat diam** adalah pelepasan mandiri ($\delta$), dan **percikan air saat memompa masuk maupun mengalir keluar** adalah rugi-rugi pengisian dan pelepasan.

## Contoh Perhitungan Langkah demi Langkah

Seluruh nilai berikut merupakan dataset sintetis pembelajaran.

**Contoh 1 — Durasi, Efisiensi Pulang-Pergi, dan Energi Potensial Gravitasi:**
- Kapasitas $E_{\text{cap}}$ = 36 GJ (10 MWh) dan $P_{\text{rated}}$ = 2,5 MW menghasilkan $t_{\text{dur}}$ = 14.400 s = 4,0 jam.
- Jika $\eta_{\text{chg}}$ = 0,90 dan $\eta_{\text{dis}}$ = 0,90, maka $\eta_{\text{RT}}$ = 0,90 × 0,90 = 0,81 (81,0%).
- Massa air 10⁶ kg pada beda tinggi $h$ = 100 m ($g$ = 9,80665 m/s²) menyimpan $E_p$ = 980,665 MJ (≈ 272,41 kWh) secara ideal.

**Contoh 2 — Simulasi Akuntansi 2 Langkah dengan Pelepasan Mandiri:**
Parameter: $E_0$ = 200 J, $E_{\text{cap}}$ = 1000 J, $\eta_{\text{chg}}$ = 0,80, $\eta_{\text{dis}}$ = 0,80, $\delta$ = 0,10/langkah, perintah sintetis [+500 J, −400 J]:
1. **Langkah 1 (pengisian +500 J):** Pelepasan mandiri 0,10 × 200 = 20 J (tersisa 180 J). Pengisian 500 J menambah 0,80 × 500 = 400 J (rugi pengisian 100 J). Maka $E_1$ = 180 + 400 = 580 J.
2. **Langkah 2 (pelepasan −400 J):** Pelepasan mandiri 0,10 × 580 = 58 J (tersisa 522 J). Mengirim keluaran 400 J menyedot 400 / 0,80 = 500 J dari simpanan (rugi pelepasan 100 J). Maka $E_2$ = 522 − 500 = 22 J (SoC = 2,2%).
3. **Verifikasi Kekekalan:** Masuk + awal = 200 + 500 = 700 J. Akhir + keluar + seluruh rugi = 22 + 400 + (78 + 100 + 100) = 700 J (residu = 0 J).

## Contoh Pemodelan Energi

Fungsi `simulate_abstract_storage` pada `examples.py` menerapkan pembatasan otomatis pada 0 dan $E_{\text{cap}}$, mencatat energi pengisian terpotong (*curtailed*) dan permintaan pelepasan tak terlayani (*unserved*), serta memverifikasi residu kekekalan nol. Model abstrak ini semata untuk edukasi dan **bukan** sistem manajemen baterai (BMS), panduan perakitan baterai, protokol pengisian perangkat fisik, ataupun konstruksi tangki bertekanan.

## Dampak Lingkungan pada Tingkat Konseptual

Penyimpanan energi membantu menyerap kelebihan surya dan angin sehingga mengurangi pemangkasan produksi (*curtailment*). Namun setiap kategori memiliki implikasi lingkungan: baterai elektrokimia meningkatkan kebutuhan mineral kritis seperti litium, nikel, kobalt, mangan, dan grafit serta membutuhkan daur ulang akhir hayat; pompa hidro (PHS) memerlukan topografi waduk besar yang mengubah tata guna lahan dan ekosistem perairan.

## Kesalahan Pemahaman Umum

1. **Mengira penyimpanan energi menghasilkan energi baru:** Penyimpanan selalu mengonsumsi energi neto karena $\eta_{\text{RT}} < 1$.
2. **Mencampuradukkan MW dengan MWh:** MW menyatakan daya sesaat; MWh menyatakan jumlah energi tersimpan.
3. **Menganggap model skalar linear berlaku langsung bagi baterai fisik:** Baterai nyata dipengaruhi suhu, arus pengisian, tegangan sel, degradasi siklus, dan batas keselamatan elektrokimia.

## Latihan Konseptual

1. Mengapa baterai alir (*flow battery*) dan pompa hidro memungkinkan kapasitas energi diperbesar tanpa harus memperbesar daya terpasang?
2. Jelaskan mengapa rugi pelepasan sebesar $E_{\text{dis}}(1/\eta_{\text{dis}} - 1)$ dan bukan $(1 - \eta_{\text{dis}})E_{\text{dis}}$.

## Latihan Numerik

1. Sebuah sistem penyimpanan ideal tanpa *self-discharge* memiliki $E_0$ = 0 J, $E_{\text{cap}}$ = 1000 J, $\eta_{\text{chg}}$ = 0,90, dan $\eta_{\text{dis}}$ = 0,80. Jika diisi 1000 J lalu dikosongkan seluruhnya, berapa energi keluaran maksimum dan berapa total kerugiannya?
2. Hitung durasi pelepasan sistem 50 MW / 200 MWh dalam jam dan detik.

## Jawaban dan Pembahasan

- **Konseptual 1:** Karena medium penyimpan energinya (volume tangki elektrolit atau waduk air) secara fisik terpisah dari konverter dayanya (tumpukan sel atau turbin-generator).
- **Konseptual 2:** Karena $\eta_{\text{dis}} = E_{\text{dis}} / E_{\text{drawn}}$, untuk menghasilkan keluaran $E_{\text{dis}}$ di luar batas, sistem harus menarik $E_{\text{drawn}} = E_{\text{dis}}/\eta_{\text{dis}}$ dari dalam simpanan, sehingga ruginya $E_{\text{drawn}} - E_{\text{dis}} = E_{\text{dis}}(1/\eta_{\text{dis}} - 1)$.
- **Numerik 1:** Pengisian 1000 J menyimpan 900 J (rugi 100 J). Pelepasan penuh mengeluarkan 0,80 × 900 = 720 J (rugi 180 J). Total rugi = 280 J, efisiensi pulang-pergi = 720 / 1000 = 0,72 (72%).
- **Numerik 2:** $t_{\text{dur}}$ = 200 MWh / 50 MW = 4,0 jam = 14.400 s.

## Kesimpulan

Penyimpanan energi memungkinkan pergeseran waktu pasokan terhadap permintaan melalui transisi keadaan energi terbatas $E_t \in [0, E_{\text{cap}}]$. Pemisahan daya dan energi, perhitungan efisiensi pulang-pergi dan pelepasan mandiri, serta neraca kekekalan energi menjadi landasan ilmiah untuk membandingkan kategori penyimpanan secara objektif.
