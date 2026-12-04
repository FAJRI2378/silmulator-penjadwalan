from flask import Flask, render_template, request
from src.silmulator import (
    ukur_memori,
    hitung_fcfs,
    hitung_sjf,
    hitung_priority_np,
    hitung_srtf,
    hitung_priority_p,
    hitung_rr,
)

app = Flask(__name__)


def evaluasi_algoritma(fungsi_simulasi):
    hasil, memori_byte = ukur_memori(fungsi_simulasi)
    if not hasil:
        return {'data': [], 'avg_tat': 0, 'avg_wt': 0, 'mem_byte': 0, 'mem_kib': 0}

    jumlah = len(hasil)
    avg_tat = round(sum(p['tat'] for p in hasil) / jumlah, 2)
    avg_wt = round(sum(p['wt'] for p in hasil) / jumlah, 2)
    return {
        'data': hasil,
        'avg_tat': avg_tat,
        'avg_wt': avg_wt,
        'mem_byte': memori_byte,
        'mem_kib': round(memori_byte / 1024, 2),
    }


@app.route('/', methods=['GET', 'POST'])
def index():
    # Data contoh bawaan agar perbedaan Preemptive vs Non-Preemptive langsung terlihat jelas
    proses_input = [
        {'id': 'P1', 'at': 0, 'bt': 7, 'priority': 3},
        {'id': 'P2', 'at': 2, 'bt': 4, 'priority': 1},
        {'id': 'P3', 'at': 4, 'bt': 1, 'priority': 4},
        {'id': 'P4', 'at': 5, 'bt': 4, 'priority': 2},
    ]
    quantum = 2
    hasil_simulasi = None

    if request.method == 'POST':
        quantum = int(request.form.get('quantum', 2))
        at_list = request.form.getlist('at')
        bt_list = request.form.getlist('bt')
        prio_list = request.form.getlist('priority')

        proses_input = []
        for i, (at, bt, prio) in enumerate(zip(at_list, bt_list, prio_list)):
            proses_input.append({
                'id': f'P{i+1}',
                'at': int(at),
                'bt': int(bt),
                'priority': int(prio),
            })

        if proses_input:
            hasil_simulasi = {
                # Non-Preemptive
                'fcfs': evaluasi_algoritma(lambda: hitung_fcfs(proses_input.copy())),
                'sjf': evaluasi_algoritma(lambda: hitung_sjf(proses_input.copy())),
                'priority_np': evaluasi_algoritma(lambda: hitung_priority_np(proses_input.copy())),
                # Preemptive
                'srtf': evaluasi_algoritma(lambda: hitung_srtf(proses_input.copy())),
                'priority_p': evaluasi_algoritma(lambda: hitung_priority_p(proses_input.copy())),
                'rr': {
                    **evaluasi_algoritma(lambda: hitung_rr(proses_input.copy(), quantum)),
                    'quantum': quantum,
                },
            }

    return render_template(
        'index.html',
        proses_input=proses_input,
        quantum=quantum,
        hasil=hasil_simulasi,
    )


if __name__ == '__main__':
    app.run(debug=True)