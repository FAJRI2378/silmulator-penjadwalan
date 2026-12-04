# Simulator Penjadwalan CPU

Proyek ini adalah simulator penjadwalan CPU berbasis **Web Interaktif (Flask)** dan **Antarmuka Teks (CLI)** yang dibangun dengan Python untuk memenuhi tugas mata kuliah Sistem Operasi. Aplikasi ini membandingkan performa algoritma penjadwalan **Non-Preemptive** dan **Preemptive** secara berdampingan.

## Fitur Utama
- **Antarmuka Web & CLI:** Dapat dijalankan melalui browser dengan form input proses dinamis (tambah/hapus proses) maupun langsung di terminal.
- **Input Lengkap:** ID Proses otomatis, *Arrival Time* (AT), *Burst Time* (BT), *Priority*, dan *Time Quantum*.
- **6 Algoritma Penjadwalan (Non-Preemptive & Preemptive):**
  - **Non-Preemptive:**
    1. First-Come First-Served (FCFS)
    2. Shortest Job First (SJF)
    3. Priority Scheduling (Non-Preemptive)
  - **Preemptive:**
    4. Shortest Remaining Time First (SRTF / SJF Preemptive)
    5. Priority Scheduling (Preemptive)
    6. Round Robin (RR)
- **Output & Evaluasi:** Tabel metrik waktu (`CT`, `TAT`, `WT`), nilai rata-rata (`Average TAT` dan `Average WT`), tabel ringkasan perbandingan, serta puncak alokasi memori Python (`byte` dan `KiB`) selama simulasi tiap algoritma.

Pengukuran memori menggunakan `tracemalloc`, sehingga menunjukkan puncak alokasi objek Python selama pemanggilan algoritma (`byte` dan `KiB`). Nilainya bergantung pada versi Python dan lingkungan; nilai ini bukan total RAM proses atau sistem operasi. Kompleksitas ruang tambahan algoritma penjadwalan adalah $O(n)$, dengan $n$ sebagai jumlah proses.

## Struktur Proyek
```text
silmulator-penjadwalan/
├── app.py                  # Server web Flask (penghubung backend & frontend)
├── requirements.txt        # Daftar dependensi Python (Flask)
├── vercel.json             # Konfigurasi deployment Vercel
├── src/
│   └── silmulator.py       # Logika inti algoritma & pengukuran memori
├── templates/
│   └── index.html          # Antarmuka web (HTML, CSS, JS) & materi penjelasan
└── test/
    └── skenario_uji_1.md   # Dokumentasi skenario pengujian
```

## Cara Menjalankan

### 1. Mode Web (Direkomendasikan)
1. Pastikan Python 3 sudah terinstal.
2. Buka terminal di direktori repositori ini, lalu instal dependensi:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan server Flask:
   ```bash
   python app.py
   ```
4. Buka browser dan akses **`http://127.0.0.1:5000`**.

### 2. Mode Terminal (CLI)
Jalankan langsung file logika utama dengan perintah:
```bash
python src/silmulator.py
```

## Ringkasan Singkatan & Metrik
- **AT (*Arrival Time*):** Waktu proses tiba di *ready queue*.
- **BT (*Burst Time*):** Total durasi eksekusi CPU yang dibutuhkan proses.
- **Priority:** Tingkat kepentingan proses (**angka lebih kecil = prioritas lebih tinggi**, misal `1` tertinggi).
- **CT (*Completion Time*):** Waktu saat proses selesai dieksekusi seluruhnya.
- **TAT (*Turnaround Time*):** Total waktu sejak proses tiba hingga selesai (`CT - AT`).
- **WT (*Waiting Time*):** Total waktu proses menunggu di antrean (`TAT - BT`).

## Langkah Kerja Pengukuran Memori di Kode
- **Mengaktifkan pelacak memori:** `tracemalloc.start()` menyalakan pencatatan alokasi memori *heap* Python selama blok pengukuran berlangsung.
- **Mengambil titik awal dan mereset puncak:** `memori_awal, _ = tracemalloc.get_traced_memory()` membaca penggunaan memori saat ini, lalu `tracemalloc.reset_peak()` mereset catatan puncak agar lonjakan memori dari proses input sebelumnya tidak ikut terhitung.
- **Menjalankan fungsi simulasi di dalam `lambda`:** Setiap algoritma dipanggil lewat fungsi pembungkus `lambda` bersama salinan daftar proses (`proses_input.copy()`). Salinan dibuat di dalam `ukur_memori` agar memori yang dipakai untuk membuat salinan *list* input saat algoritma berjalan ikut tercatat.
- **Mengambil puncak memori dan menghitung selisih:** Setelah simulasi selesai, `_, puncak_memori = tracemalloc.get_traced_memory()` mengambil nilai puncak tertinggi yang tercapai selama fungsi berjalan. Selisihnya dihitung dengan `max(0, puncak_memori - memori_awal)` agar hasilnya tidak bernilai negatif.
- **Menghentikan pelacak:** Blok `finally: tracemalloc.stop()` memastikan pelacakan memori selalu dimatikan setelah selesai, meskipun terjadi *error* di tengah jalan.
- **Menampilkan hasil:** Nilai *byte* disimpan untuk setiap algoritma, lalu ditampilkan dalam satuan `byte` dan `KiB` (`memori / 1024`).

## Alur Perbandingan Keenam Algoritma
1. **FCFS (Non-Preemptive):** Menjalankan `hitung_fcfs(proses_input.copy())` di dalam `ukur_memori`.
2. **SJF (Non-Preemptive):** Menjalankan `hitung_sjf(proses_input.copy())` di dalam `ukur_memori`.
3. **Priority (Non-Preemptive):** Menjalankan `hitung_priority_np(proses_input.copy())` di dalam `ukur_memori`.
4. **SRTF / SJF (Preemptive):** Menjalankan `hitung_srtf(proses_input.copy())` di dalam `ukur_memori`.
5. **Priority (Preemptive):** Menjalankan `hitung_priority_p(proses_input.copy())` di dalam `ukur_memori`.
6. **Round Robin (Preemptive):** Menjalankan `hitung_rr(proses_input.copy(), quantum)` di dalam `ukur_memori`.