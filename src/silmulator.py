# src/silmulator.py
import tracemalloc


def ukur_memori(simulasi):
    tracemalloc.start()
    try:
        memori_awal, _ = tracemalloc.get_traced_memory()
        tracemalloc.reset_peak()
        hasil = simulasi()
        _, puncak_memori = tracemalloc.get_traced_memory()
        return hasil, max(0, puncak_memori - memori_awal)
    finally:
        tracemalloc.stop()


def _urutkan_id(hasil):
    hasil.sort(key=lambda x: int(x['id'][1:]) if x['id'][1:].isdigit() else x['id'])
    return hasil


# ==========================================
# 1. ALGORITMA NON-PREEMPTIVE
# ==========================================

def hitung_fcfs(proses):
    waktu_sekarang = 0
    hasil = []
    data = sorted(proses, key=lambda x: (x['at'], x['id']))

    for p in data:
        if waktu_sekarang < p['at']:
            waktu_sekarang = p['at']
        waktu_sekarang += p['bt']

        ct = waktu_sekarang
        tat = ct - p['at']
        wt = tat - p['bt']

        hasil.append({
            'id': p['id'], 'at': p['at'], 'bt': p['bt'],
            'priority': p.get('priority', 1),
            'ct': ct, 'tat': tat, 'wt': wt
        })
    return _urutkan_id(hasil)


def hitung_sjf(proses):
    """Shortest Job First (Non-Preemptive)"""
    waktu_sekarang = 0
    hasil = []
    proses_tersedia = []
    sisa_proses = sorted(proses, key=lambda x: (x['at'], x['bt']))

    while sisa_proses or proses_tersedia:
        while sisa_proses and sisa_proses[0]['at'] <= waktu_sekarang:
            proses_tersedia.append(sisa_proses.pop(0))

        if proses_tersedia:
            # Pilih proses dengan Burst Time terpendek
            proses_tersedia.sort(key=lambda x: (x['bt'], x['at']))
            p = proses_tersedia.pop(0)

            waktu_sekarang += p['bt']
            ct = waktu_sekarang
            tat = ct - p['at']
            wt = tat - p['bt']

            hasil.append({
                'id': p['id'], 'at': p['at'], 'bt': p['bt'],
                'priority': p.get('priority', 1),
                'ct': ct, 'tat': tat, 'wt': wt
            })
        else:
            waktu_sekarang = sisa_proses[0]['at']

    return _urutkan_id(hasil)


def hitung_priority_np(proses):
    """Priority Scheduling (Non-Preemptive) - Angka lebih kecil = Prioritas lebih tinggi"""
    waktu_sekarang = 0
    hasil = []
    proses_tersedia = []
    sisa_proses = sorted(proses, key=lambda x: (x['at'], x.get('priority', 1)))

    while sisa_proses or proses_tersedia:
        while sisa_proses and sisa_proses[0]['at'] <= waktu_sekarang:
            proses_tersedia.append(sisa_proses.pop(0))

        if proses_tersedia:
            # Pilih proses dengan nilai prioritas terkecil (prioritas tertinggi)
            proses_tersedia.sort(key=lambda x: (x.get('priority', 1), x['at']))
            p = proses_tersedia.pop(0)

            waktu_sekarang += p['bt']
            ct = waktu_sekarang
            tat = ct - p['at']
            wt = tat - p['bt']

            hasil.append({
                'id': p['id'], 'at': p['at'], 'bt': p['bt'],
                'priority': p.get('priority', 1),
                'ct': ct, 'tat': tat, 'wt': wt
            })
        else:
            waktu_sekarang = sisa_proses[0]['at']

    return _urutkan_id(hasil)


# ==========================================
# 2. ALGORITMA PREEMPTIVE
# ==========================================

def hitung_srtf(proses):
    """Shortest Remaining Time First / SJF (Preemptive)"""
    waktu_sekarang = 0
    hasil = []
    sisa_proses = [{**p, 'sisa_bt': p['bt']} for p in proses]
    total_proses = len(sisa_proses)

    while len(hasil) < total_proses:
        tersedia = [p for p in sisa_proses if p['at'] <= waktu_sekarang and p['sisa_bt'] > 0]

        if tersedia:
            # Pilih proses dengan sisa Burst Time paling sedikit
            tersedia.sort(key=lambda x: (x['sisa_bt'], x['at']))
            p = tersedia[0]

            # Eksekusi 1 satuan waktu agar bisa mengecek kedatangan proses baru
            p['sisa_bt'] -= 1
            waktu_sekarang += 1

            if p['sisa_bt'] == 0:
                ct = waktu_sekarang
                tat = ct - p['at']
                wt = tat - p['bt']
                hasil.append({
                    'id': p['id'], 'at': p['at'], 'bt': p['bt'],
                    'priority': p.get('priority', 1),
                    'ct': ct, 'tat': tat, 'wt': wt
                })
        else:
            belum_tiba = [p['at'] for p in sisa_proses if p['sisa_bt'] > 0]
            waktu_sekarang = min(belum_tiba)

    return _urutkan_id(hasil)


def hitung_priority_p(proses):
    """Priority Scheduling (Preemptive) - Angka lebih kecil = Prioritas lebih tinggi"""
    waktu_sekarang = 0
    hasil = []
    sisa_proses = [{**p, 'sisa_bt': p['bt']} for p in proses]
    total_proses = len(sisa_proses)

    while len(hasil) < total_proses:
        tersedia = [p for p in sisa_proses if p['at'] <= waktu_sekarang and p['sisa_bt'] > 0]

        if tersedia:
            # Pilih proses dengan prioritas tertinggi (angka terkecil)
            tersedia.sort(key=lambda x: (x.get('priority', 1), x['at']))
            p = tersedia[0]

            p['sisa_bt'] -= 1
            waktu_sekarang += 1

            if p['sisa_bt'] == 0:
                ct = waktu_sekarang
                tat = ct - p['at']
                wt = tat - p['bt']
                hasil.append({
                    'id': p['id'], 'at': p['at'], 'bt': p['bt'],
                    'priority': p.get('priority', 1),
                    'ct': ct, 'tat': tat, 'wt': wt
                })
        else:
            belum_tiba = [p['at'] for p in sisa_proses if p['sisa_bt'] > 0]
            waktu_sekarang = min(belum_tiba)

    return _urutkan_id(hasil)


def hitung_rr(proses, quantum):
    """Round Robin (Preemptive)"""
    waktu_sekarang = 0
    hasil = []
    antrean = []
    data = sorted(proses, key=lambda x: x['at'])
    sisa_proses = [{**p, 'sisa_bt': p['bt']} for p in data]

    if sisa_proses:
        waktu_sekarang = sisa_proses[0]['at']

    while sisa_proses or antrean:
        while sisa_proses and sisa_proses[0]['at'] <= waktu_sekarang:
            antrean.append(sisa_proses.pop(0))

        if antrean:
            p = antrean.pop(0)
            waktu_eksekusi = min(p['sisa_bt'], quantum)
            waktu_sekarang += waktu_eksekusi
            p['sisa_bt'] -= waktu_eksekusi

            while sisa_proses and sisa_proses[0]['at'] <= waktu_sekarang:
                antrean.append(sisa_proses.pop(0))

            if p['sisa_bt'] > 0:
                antrean.append(p)
            else:
                ct = waktu_sekarang
                tat = ct - p['at']
                wt = tat - p['bt']
                hasil.append({
                    'id': p['id'], 'at': p['at'], 'bt': p['bt'],
                    'priority': p.get('priority', 1),
                    'ct': ct, 'tat': tat, 'wt': wt
                })
        else:
            if sisa_proses:
                waktu_sekarang = sisa_proses[0]['at']

    return _urutkan_id(hasil)


def cetak_tabel(hasil, nama_algoritma):
    print(f"\n=== Hasil Simulasi {nama_algoritma} ===")
    print(f"{'ID':<5} | {'AT':<5} | {'BT':<5} | {'PRIO':<5} | {'CT':<5} | {'TAT':<5} | {'WT':<5}")
    print("-" * 53)

    total_tat = total_wt = 0
    for p in hasil:
        prio = p.get('priority', 1)
        print(f"{p['id']:<5} | {p['at']:<5} | {p['bt']:<5} | {prio:<5} | {p['ct']:<5} | {p['tat']:<5} | {p['wt']:<5}")
        total_tat += p['tat']
        total_wt += p['wt']

    print("-" * 53)
    print(f"Rata-rata TAT : {total_tat/len(hasil):.2f}")
    print(f"Rata-rata WT  : {total_wt/len(hasil):.2f}\n")


if __name__ == "__main__":
    daftar_proses = []
    print("--- Simulator Penjadwalan CPU ---")
    n = int(input("Masukkan jumlah proses: "))
    quantum = int(input("Masukkan Time Quantum (untuk Round Robin): "))

    for i in range(n):
        print(f"\nProses P{i+1}")
        at = int(input("Arrival Time : "))
        bt = int(input("Burst Time   : "))
        prio = int(input("Priority (1=Tertinggi) : "))
        daftar_proses.append({'id': f'P{i+1}', 'at': at, 'bt': bt, 'priority': prio})

    skenario = [
        ("FCFS (Non-Preemptive)", lambda: hitung_fcfs(daftar_proses.copy())),
        ("SJF (Non-Preemptive)", lambda: hitung_sjf(daftar_proses.copy())),
        ("Priority (Non-Preemptive)", lambda: hitung_priority_np(daftar_proses.copy())),
        ("SRTF / SJF (Preemptive)", lambda: hitung_srtf(daftar_proses.copy())),
        ("Priority (Preemptive)", lambda: hitung_priority_p(daftar_proses.copy())),
        (f"Round Robin (Preemptive, Q={quantum})", lambda: hitung_rr(daftar_proses.copy(), quantum)),
    ]

    for nama, fn in skenario:
        hasil, memori = ukur_memori(fn)
        cetak_tabel(hasil, nama)
        print(f"MEMORY YANG DIGUNAKAN ({nama}): {memori} byte ({memori / 1024:.2f} KiB)")