# Implementasi manual algoritma statistika dasar.
# Tujuannya belajar LOGIKA di balik mean/median/mode/SD, makanya
# sengaja TIDAK pakai library `statistics` bawaan Python di sini.
# Library `statistics` cuma dipakai di file test (tests/unit/test_stats.py)
# sebagai "kunci jawaban" untuk verifikasi hasil kita benar atau tidak.

# jadi kenapa fungsi hitung mean ini keliatan tidak lengkap, bukan dikarenakan disengaja. dia dibuat seperti ini agar bbisa dipakai berulang-ulang, jadi nanti dia akan sesuai dengan arsitekrut qa automation yang bbersih. soal data list, parameter, dan logika tambahan akan di buat di masing-masing file direktori
# dan ini merupakan best practice untuk bbelajar implementasi algoritma statistik di qa automatiion
def hitung_mean(data: list[float]) -> float:
    """Rata-rata = total semua angka / banyaknya angka."""
    if not data:
        raise ValueError("data tidak boleh kosong")

    total = 0
    for angka in data:
        total += angka

    return total / len(data)


def hitung_median(data: list[float]) -> float:
    """Nilai tengah setelah data diurutkan.
    - Kalau jumlah data GANJIL -> ambil 1 elemen paling tengah.
    - Kalau jumlah data GENAP  -> rata-ratakan 2 elemen paling tengah.
    """
    if not data:
        raise ValueError("data tidak boleh kosong")

    data_urut = sorted(data)
    n = len(data_urut)
    tengah = n // 2  # index tengah (pembagian bulat)

    if n % 2 == 0:
        # genap -> ambil 2 elemen tengah lalu rata-ratakan
        return (data_urut[tengah - 1] + data_urut[tengah]) / 2
    else:
        # ganjil -> langsung ambil elemen tengah
        return data_urut[tengah]


def hitung_mode(data: list) -> list:
    """Nilai yang paling sering muncul.
    Dikembalikan sebagai list karena modus bisa lebih dari 1
    (misal: [1, 1, 2, 2, 3] -> modusnya [1, 2]).
    """
    if not data:
        raise ValueError("data tidak boleh kosong")

    # Langkah 1: hitung berapa kali tiap angka muncul
    frekuensi = {}
    for angka in data:
        # .get(angka, 0) -> kalau belum pernah muncul, anggap 0 dulu
        frekuensi[angka] = frekuensi.get(angka, 0) + 1

    # Langkah 2: cari frekuensi tertinggi
    frekuensi_tertinggi = max(frekuensi.values())

    # Langkah 3: ambil semua angka yang frekuensinya = frekuensi tertinggi
    modus = [angka for angka, jumlah in frekuensi.items() if jumlah == frekuensi_tertinggi]

    return modus


def hitung_standar_deviasi(data: list[float], populasi: bool = True) -> float:
    """Mengukur seberapa jauh data menyebar dari mean-nya.

    populasi=True  -> dibagi n     (dipakai kalau data = SELURUH populasi)
    populasi=False -> dibagi (n-1) (dipakai kalau data = SAMPEL dari populasi lebih besar)
    """
    n = len(data)
    if n == 0:
        raise ValueError("data tidak boleh kosong")
    if not populasi and n < 2:
        raise ValueError("standar deviasi sampel butuh minimal 2 data")

    rata_rata = hitung_mean(data)

    # Langkah 1: jumlahkan kuadrat selisih tiap angka terhadap rata-rata
    total_kuadrat_selisih = 0
    for angka in data:
        selisih = angka - rata_rata
        total_kuadrat_selisih += selisih ** 2

    # Langkah 2: bagi dengan n (populasi) atau n-1 (sampel) -> ini namanya varians
    pembagi = n if populasi else (n - 1)
    varians = total_kuadrat_selisih / pembagi

    # Langkah 3: akar-kan varians -> jadi standar deviasi
    return varians ** 0.5
