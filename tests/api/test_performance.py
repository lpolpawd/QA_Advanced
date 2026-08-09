# Test PERFORMANCE dasar: ukur response time endpoint, lalu analisis
# pakai algoritma statistik manual kita sendiri (tests/algorithms/stats.py).
#
# Cara kerjanya:
# 1. Bungkus 1 pemanggilan client.get()/post() dengan "stopwatch"
# 2. Ulangi berkali-kali, catat tiap hasil waktunya ke sebuah list
# 3. List angka waktu itu kita masukkan ke hitung_mean/median/mode/SD

import time
from faker import Faker
from tests.algorithms.stats import (
    hitung_mean,
    hitung_median,
    hitung_mode,
    hitung_standar_deviasi,
)

fake = Faker()


def ukur_waktu_request(fungsi_request, *args, **kwargs):
    """Jalankan 1 request, kembalikan (response, waktu_tempuh_dalam_milidetik).

    time.perf_counter() dipakai (bukan time.time()) karena ini stopwatch
    presisi tinggi khusus untuk MENGUKUR DURASI, bukan untuk tahu jam berapa sekarang.
    """
    waktu_mulai = time.perf_counter()
    response = fungsi_request(*args, **kwargs) 
    waktu_selesai = time.perf_counter()

    waktu_ms = (waktu_selesai - waktu_mulai) * 1000  # detik -> milidetik
    return response, waktu_ms


def test_analisis_response_time_get_users(client):
    JUMLAH_PERCOBAAN = 30
    daftar_waktu_ms = []

    # Isi beberapa data dulu biar endpoint /users tidak kosong melompong
    for _ in range(5):
        client.post("/users", json={"name": fake.name(), "email": fake.email()})

    # ============ Langkah 1: KUMPULKAN data waktu response ============
    for _ in range(JUMLAH_PERCOBAAN):
        response, waktu_ms = ukur_waktu_request(client.get, "/users")
        assert response.status_code == 200  # pastikan requestnya sendiri tetap sukses
        daftar_waktu_ms.append(waktu_ms)

    # ============ Langkah 2: ANALISIS pakai stats.py kita sendiri ============
    rata_rata = hitung_mean(daftar_waktu_ms)
    median_waktu = hitung_median(daftar_waktu_ms)
    sd_waktu = hitung_standar_deviasi(daftar_waktu_ms, populasi=True)

    # Catatan soal MODE: waktu response itu angka desimal yang hampir selalu
    # beda-beda tiap kali (continuous data), jadi modus "mentah" biasanya kurang
    # bermakna (tiap angka cuma muncul 1x). Supaya modus berguna, kita bulatkan
    # dulu ke 1 desimal -> baru dicari yang paling sering muncul.
    waktu_dibulatkan = [round(w, 1) for w in daftar_waktu_ms]
    modus_waktu = hitung_mode(waktu_dibulatkan)

    print(f"\n--- Analisis Response Time GET /users ({JUMLAH_PERCOBAAN}x request) ---")
    print(f"Mean   : {rata_rata:.2f} ms")
    print(f"Median : {median_waktu:.2f} ms")
    print(f"Modus  : {modus_waktu} ms (setelah dibulatkan 1 desimal)")
    print(f"SD     : {sd_waktu:.2f} ms")
    print(f"Min    : {min(daftar_waktu_ms):.2f} ms")
    print(f"Max    : {max(daftar_waktu_ms):.2f} ms")

    # ============ Langkah 3: "Performance budget" ============
    # Ini contoh assertion performa: kalau mean response time melebihi
    # ambang batas ini, test dianggap GAGAL. Angka 500ms sengaja longgar
    # karena ini jalan via TestClient in-process (lihat catatan di bawah).
    AMBANG_MAKSIMAL_MS = 500
    assert rata_rata < AMBANG_MAKSIMAL_MS, (
        f"Rata-rata response time {rata_rata:.2f}ms melebihi batas {AMBANG_MAKSIMAL_MS}ms"
    )

    # Bonus: SD besar = response time TIDAK KONSISTEN (kadang cepat kadang lambat).
    # Ini juga sinyal performa yang penting, bukan cuma soal "rata-rata cepat".
