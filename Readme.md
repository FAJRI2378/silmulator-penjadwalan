# Simulator Penjadwalan CPU

Proyek ini adalah simulator penjadwalan CPU berbasis antarmuka teks (CLI) yang dibangun dengan Python untuk memenuhi tugas mata kuliah Sistem Operasi.

## Fitur (MVP)
* Input dinamis: ID Proses, Arrival Time, Burst Time, dan Time Quantum.
* Algoritma: First-Come First-Served (FCFS), Shortest Job First (SJF), dan Round Robin (RR).
* Output: Tabel metrik waktu (CT, TAT, WT, dan rata-rata), serta puncak alokasi memori Python selama simulasi tiap algoritma.

Pengukuran memori menggunakan `tracemalloc`, sehingga menunjukkan puncak alokasi objek Python selama pemanggilan algoritma (byte dan KiB). Nilainya bergantung pada versi Python dan lingkungan; nilai ini bukan total RAM proses atau sistem operasi. Kompleksitas ruang tambahan ketiga algoritma adalah O(n), dengan n sebagai jumlah proses.

## Cara Menjalankan
1. Pastikan Python 3 sudah terinstal.
2. Buka terminal atau command prompt di direktori repositori ini.
3. Jalankan perintah berikut:
   ```bash
   python src/simulator.py

   Ringkasan Singkatan & Metrik
at (Arrival Time): Waktu proses tiba di ready queue.

bt (Burst Time): Total durasi eksekusi CPU yang dibutuhkan proses.

ct (Completion Time): Waktu saat proses selesai dieksekusi seluruhnya.

tat (Turnaround Time): Total waktu sejak proses tiba hingga selesai (CT - AT).

wt (Waiting Time): Total waktu proses menunggu di antrean (TAT - BT).

## Langkah Kerja Pengukuran Memori di Kode
- Mengaktifkan pelacak memori: tracemalloc.start() menyalakan pencatatan alokasi memori heap Python selama blok pengukuran berlangsung.

- Mengambil titik awal dan mereset puncak: memori_awal, _ membaca penggunaan memori saat ini, lalu tracemalloc.reset_peak() mereset catatan puncak agar lonjakan memori dari proses input sebelumnya tidak ikut terhitung.

- Menjalankan fungsi simulasi di dalam lambda: Setiap algoritma dipanggil lewat fungsi pembungkus lambda bersama salinan daftar proses (daftar_proses.copy()). Salinan dibuat di dalam ukur_memori agar memori yang dipakai untuk membuat salinan list input saat algoritma jalan ikut tercatat.

- Mengambil puncak memori dan menghitung selisih: Setelah simulasi selesai, _, puncak_memori = tracemalloc.get_traced_memory() mengambil nilai puncak tertinggi yang tercapai selama fungsi berjalan. Selisihnya dihitung dengan max(0, puncak_memori - memori_awal) agar hasilnya tidak bernilai negatif.

- Menghentikan pelacak: Blok finally: tracemalloc.stop() memastikan pelacakan memori selalu dimatikan setelah selesai, meskipun terjadi error di tengah jalan.

- Menampilkan hasil: Nilai byte disimpan ke variabel memori_fcfs, memori_sjf, dan memori_rr, lalu dicetak dalam satuan byte dan KiB (memori / 1024).

## Alur Perbandingan Ketiga Algoritma
Perbandingan FCFS: Menjalankan hitung_fcfs(daftar_proses.copy()) di dalam ukur_memori, lalu mencetak memori_fcfs.

Perbandingan SJF: Menjalankan hitung_sjf(daftar_proses.copy()) di dalam ukur_memori, lalu mencetak memori_sjf.

Perbandingan Round Robin: Menjalankan hitung_rr(daftar_proses.copy(), quantum) di dalam ukur_memori, lalu mencetak memori_rr.
