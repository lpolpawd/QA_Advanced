import time
from tests.algorithms.stats import hitung_mean
from app.database import User as UserModel
from faker import Faker
import pytest
from pydantic import ValidationError

faker = Faker()

def ukur_waktu_tugas(tugas):
    """Stopwatch khusus untuk tugas-tugas unit."""
    waktu_mulai = time.perf_counter()
    tugas()  # Jalankan apapun tugas yang diminta
    waktu_selesai = time.perf_counter()

    waktu_ms = (waktu_selesai - waktu_mulai) * 1000
    return waktu_ms

def test_performa_validasi_userschema():
    # 1. isi data menggunakan faker
    JUMLAH_PENGULANGAN = 1000
    # wadah kosong
    daftar_waktu_ms = []

    # Loop
    for i in range(JUMLAH_PENGULANGAN):
        UserModel(name=faker.name() + "!^':=", email=faker.email())

        waktu_ms = ukur_waktu_tugas(lambda: UserModel)
        daftar_waktu_ms.append(waktu_ms)

        print(f"Putaran ke - {i + 1} berhasil ! Waktu: {waktu_ms:.2f} ms")

    rata_rata = hitung_mean(daftar_waktu_ms)
    # Analisis
    print(f"\n--- Analisis Performa Validasi Userschema ({JUMLAH_PENGULANGAN}) ---")
    print(f"Rata-rata waktu dari Performa Validasi Userschema: {rata_rata:.2f} ms")

    ambang_maksimal = 5

    assert rata_rata < ambang_maksimal, (
        f"Gagal! Analisis Performa Validasi Userschema terlalu lambat. Rata-rata: {rata_rata:.2f} ms"
    )
    # with pytest.raises(ValidationError):
    #     raise()