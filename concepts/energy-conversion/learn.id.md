# Konversi Energi

- **ID Konsep:** `energy.fundamentals.energy-conversion`
- **Versi:** `0.1.0`

## Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda diharapkan mampu:
1. Menjelaskan pengertian energi sebagai besaran fisika kekal serta membedakan bentuk energi kinetik, potensial, dalam (internal), kimia, listrik, dan radiasi.
2. Membedakan secara tegas antara **energi** dan **daya**, serta mengonversi satuan joule (J), megajoule (MJ), watt (W), dan kilowatt-jam (kWh) secara tepat.
3. Menyusun neraca energi keadaan tunak dan Hukum Pertama Termodinamika dengan batas sistem yang jelas.
4. Membedakan energi primer, energi sekunder, dan pembawa energi (*energy carrier*).
5. Menjelaskan mengapa energi tetap kekal meskipun kemampuannya melakukan kerja berguna menurun akibat degradasi energi.

## Penjelasan Intuitif

Bayangkan aliran air yang menggerakkan kincir atau sinar matahari yang menghangatkan permukaan tanah. Dalam semua peristiwa tersebut, tidak ada energi yang muncul dari ketiadaan dan tidak ada energi yang lenyap begitu saja. Energi hanya berpindah tempat atau berubah bentuk. Ketika kita menyalakan lampu, energi listrik berubah menjadi energi radiasi (cahaya) sekaligus energi termal (panas) yang menyebar ke udara sekitar. Jumlah total energi cahaya dan panas yang keluar selalu sama persis dengan energi listrik yang masuk.

## Definisi Istilah Energi

- **Energi ($E$):** Besaran skalar kekal yang menyatakan kemampuan suatu sistem untuk melakukan kerja atau memindahkan kalor.
- **Konversi Energi:** Proses perubahan bentuk energi dari satu wujud atau pembawa ke wujud lain melintasi batas sistem.
- **Energi Kinetik ($E_k$):** Energi yang dimiliki benda karena geraknya.
- **Energi Potensial ($E_p$):** Energi yang tersimpan akibat posisi atau konfigurasi benda dalam medan gaya, misalnya gravitasi.
- **Energi Dalam ($U$):** Jumlah energi kinetik dan potensial mikroskopis seluruh atom dan molekul di dalam sistem.
- **Energi Kimia:** Energi potensial elektromagnetik yang tersimpan dalam ikatan kimia antaratom.
- **Energi Listrik:** Energi yang berkaitan dengan muatan listrik, medan listrik-magnet, dan arus listrik.
- **Energi Radiasi:** Energi yang merambat melalui gelombang elektromagnetik, termasuk radiasi surya.
- **Kerja ($W$) dan Kalor ($Q$):** Mekanisme perpindahan energi melintasi batas sistem; kalor berpindah karena perbedaan suhu, sedangkan kerja berpindah melalui gaya makroskopis atau gaya listrik.
- **Daya ($P$):** Laju perpindahan atau konversi energi per satuan waktu.
- **Energi Primer dan Sekunder:** Energi primer berasal langsung dari alam sebelum dikonversi manusia (cahaya matahari, angin, batubara, air mengalir), sedangkan energi sekunder atau **pembawa energi** adalah hasil transformasinya (listrik, bahan bakar olahan, hidrogen).
- **Degradasi Energi:** Penurunan kualitas energi (kemampuan melakukan kerja berguna) akibat disipasi menjadi panas bersuhu rendah, meskipun jumlah energi total tetap kekal.

## Hubungan dengan Fisika dan Matematika

Konversi energi bertumpu pada **Hukum Kekekalan Energi** (`physics.mechanics.energy-conservation`) dan sistem pengukuran **Satuan Internasional (SI)** (`physics.measurement.si-units`). Secara matematis, hubungan antara daya sesaat dan energi menggunakan konsep laju perubahan (turunan) dan akumulasi (integral), yang untuk daya konstan atau rata-rata menyederhana menjadi perkalian linear $E = P \Delta t$.

## Penjelasan Satuan Energi dan Daya

Satuan SI koheren untuk energi adalah **joule (J)**, dengan 1 J = 1 kg·m²·s⁻². Satuan SI koheren untuk daya adalah **watt (W)**, dengan 1 W = 1 J/s. Dalam sistem kelistrikan, satuan non-SI yang diterima secara luas adalah **kilowatt-jam (kWh)**. Karena 1 kW = 1000 W = 1000 J/s dan 1 jam = 3600 s, maka secara eksak:

$$1\,\text{kWh} = 1000\,\frac{\text{J}}{\text{s}} \times 3600\,\text{s} = 3{,}6 \times 10^6\,\text{J} = 3{,}6\,\text{MJ}$$

Perhatikan perbedaan mendasarnya: **kW adalah daya (laju)**, sedangkan **kWh adalah energi (jumlah total)**.

## Penjelasan Persamaan

1. **Hubungan Energi, Daya, dan Waktu:**
   $$E = P \Delta t$$
   Jika daya rata-rata $P$ bekerja selama selang waktu $\Delta t$, energi total yang berpindah adalah hasil kalinya.
2. **Neraca Energi Sistem:**
   $$E_{\text{in}} = E_{\text{useful}} + E_{\text{loss}} + \Delta E_{\text{sys}}$$
   Pada keadaan tunak ($\Delta E_{\text{sys}} = 0$), energi masuk sama dengan keluaran berguna ditambah energi terdisipasi.
3. **Hukum Pertama Termodinamika (Sistem Tertutup Stasioner):**
   $$\Delta U = Q - W$$
   Konvensi tanda: $Q > 0$ berarti kalor masuk ke sistem; $W > 0$ berarti kerja dilakukan oleh sistem ke lingkungan.
4. **Energi Mekanik Dasar:**
   $$E_k = \frac{1}{2} m v^2, \qquad E_p = m g h$$

## Analogi yang Relevan

Bayangkan mengisi bak air dengan keran. **Daya (W)** ibarat debit aliran air dari keran (liter per detik), sedangkan **energi (J atau kWh)** ibarat total volume air (liter) yang terkumpul di dalam bak setelah keran dibuka selama waktu tertentu. Keran berdebit kecil yang dibuka lama dapat mengumpulkan air sama banyaknya dengan keran berdebit besar yang dibuka sebentar.

## Contoh Perhitungan Langkah demi Langkah

Seluruh contoh berikut menggunakan data sintetis ruang kelas untuk latihan konsep.

**Contoh 1 — Daya, Energi, dan Konversi Satuan:**
Sebuah perangkat konseptual mentransfer energi dengan daya konstan $P$ = 1500 W selama $\Delta t$ = 7200 s (2,0 jam).
1. Hitung energi dalam joule: $E$ = 1500 W × 7200 s = 10.800.000 J = 10,80 MJ.
2. Konversikan ke kWh: $E$ = 10.800.000 J / 3.600.000 J/kWh = 3,00 kWh.

**Contoh 2 — Neraca Energi Keadaan Tunak:**
Sebuah konverter pasif menerima $E_{\text{in}}$ = 5000 J dan menghasilkan keluaran berguna $E_{\text{useful}}$ = 1750 J tanpa perubahan energi tersimpan ($\Delta E_{\text{sys}} = 0$).
- Energi terdisipasi: $E_{\text{loss}}$ = 5000 − 1750 = 3250 J.
- Verifikasi kekekalan: 1750 + 3250 = 5000 J (sisa neraca = 0 J).

**Contoh 3 — Energi Kinetik, Potensial, dan Hukum Pertama:**
- Massa $m$ = 2,0 kg bergerak pada $v$ = 10,0 m/s memiliki $E_k$ = 0,5 × 2,0 × 10,0² = 100,0 J.
- Massa $m$ = 10,0 kg pada ketinggian $h$ = 5,0 m ($g$ = 9,80665 m/s²) memiliki $E_p$ = 10,0 × 9,80665 × 5,0 = 490,3325 J.
- Sistem tertutup menerima kalor $Q$ = 1200 J dan melakukan kerja $W$ = 450 J, sehingga $\Delta U$ = 1200 − 450 = +750,0 J.

## Contoh Pemodelan Energi

Dalam model akuntansi energi ideal (seperti pada berkas `examples.py`), kita memisahkan setiap komponen menjadi fungsi murni yang memvalidasi tanda nonnegatif, memeriksa konsistensi satuan ke joule, serta memastikan residu kekekalan energi bernilai nol ($E_{\text{in}} - (E_{\text{useful}} + E_{\text{loss}}) = 0$). Pendekatan ini bersifat konseptual dan tidak dimaksudkan untuk pemasangan listrik atau perancangan perangkat fisik.

## Dampak Lingkungan pada Tingkat Konseptual

Setiap konversi energi nyata melepaskan panas buangan ke lingkungan dan dapat menimbulkan emisi atau penggunaan sumber daya bergantung pada jenis energi primernya. Memahami jalur konversi dari energi primer hingga layanan akhir membantu mengidentifikasi di mana kerugian terbesar terjadi sehingga pemborosan sumber daya dapat dikurangi.

## Kesalahan Pemahaman Umum

1. **Mengira energi "habis terpakai" dan lenyap:** Energi total tetap kekal; yang berkurang adalah kualitas atau keterpakaiannya untuk melakukan kerja berguna.
2. **Menulis kWh sebagai "kW/h":** Penulisan yang benar adalah **kWh** (kilowatt dikali jam), bukan dibagi jam.
3. **Menyamakan suhu dengan energi kalor:** Suhu adalah sifat intensif keadaan benda, sedangkan kalor adalah energi yang berpindah melintasi batas sistem.

## Latihan Konseptual

1. Mengapa batas sistem harus ditentukan terlebih dahulu sebelum menuliskan neraca energi?
2. Jelaskan perbedaan antara hukum kekekalan energi dan degradasi energi menggunakan contoh sederhana.

## Latihan Numerik

1. Sebuah sistem abstrak memindahkan energi sebesar 7,2 MJ secara merata selama 3600 s. Tentukan daya rata-ratanya dalam watt dan energi totalnya dalam kWh.
2. Suatu sistem tertutup melepaskan kalor $Q$ = −300 J ke lingkungan sementara lingkungan melakukan kerja pada sistem sebesar $W$ = −500 J. Hitung $\Delta U$.

## Jawaban dan Pembahasan

- **Konseptual 1:** Karena pengelompokan suatu aliran sebagai masukan, keluaran, atau proses internal bergantung sepenuhnya pada letak batas sistem; mengubah batas sistem mengubah besaran yang masuk dalam persamaan neraca.
- **Konseptual 2:** Hukum kekekalan menjamin jumlah total energi tidak berubah (misalnya 5000 J masuk = 1750 J berguna + 3250 J panas buangan), sedangkan degradasi energi berarti panas buangan bersuhu rendah tersebut jauh lebih sulit dimanfaatkan kembali menjadi kerja mekanis atau listrik.
- **Numerik 1:** $P_{\text{avg}}$ = 7,2 × 10⁶ J / 3600 s = 2000 W (2,0 kW). Dalam kWh: $E$ = 7,2 MJ / 3,6 MJ/kWh = 2,0 kWh.
- **Numerik 2:** $\Delta U = Q - W$ = (−300) − (−500) = +200 J. Energi dalam sistem meningkat sebesar 200 J.

## Kesimpulan

Konversi energi menjelaskan bagaimana energi berpindah dan berubah bentuk secara kekal menurut Hukum Pertama Termodinamika, sementara kualitasnya menurun akibat proses ireversibel. Penguasaan satuan SI (J dan W), konversi eksak 1 kWh = 3,6 MJ, serta batas sistem menjadi pijakan utama untuk mempelajari efisiensi, energi terbarukan, penyimpanan energi, dan keberlanjutan.
