# Test murni untuk algoritma statistika manual di tests/algorithms/stats.py
# TIDAK BOLEH sentuh API, database, atau internet -> murni logika/olah data.
#
# Cara ceknya: bandingkan hasil implementasi manual kita dengan hasil
# dari library `statistics` bawaan Python (dianggap "kunci jawaban" yang benar).

import statistics
import pytest
from tests.algorithms.stats import (
    hitung_mean,
    hitung_median,
    hitung_mode,
    hitung_standar_deviasi,
)


# ====== MEAN ======
def test_hitung_mean_data_genap():
    data = [80, 120, 300, 400, 520, 225]
    assert hitung_mean(data) == statistics.mean(data)


def test_hitung_mean_data_ganjil():
    data = [10, 20, 30, 40, 50]
    assert hitung_mean(data) == statistics.mean(data)


def test_hitung_mean_data_kosong_harus_error():
    with pytest.raises(ValueError):
        hitung_mean([])


# ====== MEDIAN ======
def test_hitung_median_data_genap():
    # jumlah data genap -> median = rata-rata 2 nilai tengah
    data = [80, 120, 300, 400, 520, 225]
    assert hitung_median(data) == statistics.median(data)


def test_hitung_median_data_ganjil():
    # jumlah data ganjil -> median = 1 nilai tengah
    data = [7, 2, 9, 4, 5]
    assert hitung_median(data) == statistics.median(data)


def test_hitung_median_data_belum_urut():
    # pastikan fungsi ikut mengurutkan data dulu, bukan asal ambil index tengah
    data = [50, 10, 30, 20, 40]
    assert hitung_median(data) == statistics.median(data)


# ====== MODE ======
def test_hitung_mode_1_modus():
    data = [1, 2, 2, 3, 4]
    assert hitung_mode(data) == [2]


def test_hitung_mode_lebih_dari_1_modus():
    # 1 muncul 2x, 2 muncul 2x -> keduanya jadi modus
    data = [1, 1, 2, 2, 3]
    assert sorted(hitung_mode(data)) == [1, 2]


def test_hitung_mode_semua_data_unik():
    # kalau semua muncul cuma 1x, semuanya jadi modus
    data = [1, 2, 3]
    assert sorted(hitung_mode(data)) == [1, 2, 3]


# ====== STANDARD DEVIATION ======
def test_hitung_standar_deviasi_populasi():
    data = [80, 120, 300, 400, 520, 225]
    hasil_manual = hitung_standar_deviasi(data, populasi=True)
    hasil_library = statistics.pstdev(data)  # pstdev = population standard deviation
    assert hasil_manual == pytest.approx(hasil_library)


def test_hitung_standar_deviasi_sampel():
    data = [80, 120, 300, 400, 520, 225]
    hasil_manual = hitung_standar_deviasi(data, populasi=False)
    hasil_library = statistics.stdev(data)  # stdev = sample standard deviation
    assert hasil_manual == pytest.approx(hasil_library)


def test_hitung_standar_deviasi_sampel_kurang_dari_2_data_harus_error():
    with pytest.raises(ValueError):
        hitung_standar_deviasi([10], populasi=False)
