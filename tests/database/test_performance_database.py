import time
from tests.algorithms.stats import hitung_mean
from app.database import get_db, User as UserModel
from faker import Faker

faker = Faker()

def ukur_waktu_database(tugas_database):
    """Stopwatch khusus untuk tugas-tugas database."""
    waktu_mulai = time.perf_counter()
    tugas_database()  # Jalankan apapun tugas yang diminta
    waktu_selesai = time.perf_counter()

    waktu_ms = (waktu_selesai - waktu_mulai) * 1000
    return waktu_ms

# test_performa_insert_user_database yang salah START
# def test_performa_insert_user_database():
#     db = next(get_db())

#     try:
#         # Loop untuk buat data 20 x
#         daftar_user_baru = []

#         for _ in range (20):
#             user = UserModel(name=faker.name(), email=faker.email())
#             # Kumpulkan data dalam sebuuah list
#             daftar_user_baru.append(user)

#         db.add.all(daftar_user_baru)
#         db.commit()

#         # analisis (hitung wwaktu rata-rata mean)
#         for _ in range(20):
#             waktu_ms = ukur_waktu_database (
#                 lambda:
#             )

#         # (Ambang Batas): Berikan ambang maksimal 100 ms (lebih lambat dari unit test, tapi harus lebih cepat dari browser atau API). Kenapa ? karena ini performance_test untuk database
#         rata_rata = hitung_mean(daftar_waktu_ms)
        
#         print(f"\n--- Analisis Waktu Muat Halaman Browser ({JUMLAH_PERCOBAAN}x) ---")
#         print(f"Rata-rata waktu muat: {rata_rata:.2f} ms")
    
#         ambang_maksimal = 2000
#         assert rata_rata < ambang_maksimal, (
#             f"Gagal! penambahan user lewat database terlalu lambat. Rata-rata: {rata_rata:.2f} ms"
#         )
#     finally:
#         db.close()
# test_performa_insert_user_database yabg salah End

# MISTAKE
# apa kesalahan saya ?
# saya membuat variabel di dalam loop, yang harus nya di luar, 1 variabel untuk menampung berapa kali loop dan 1 lagi untuk stopwatch

# START test_performa_insert_user_database yang benar 
def test_performa_insert_user_database():
    db = next(get_db())
    JUMLAH_PERCOBAAN = 20
    
    # PERSIAPAN: Buat wadah kosong khusus untuk menampung hasil waktu stopwatch
    daftar_waktu_ms = []

    try:
        # KUMPULKAN DATA: Kita lakukan loop 20x. 
        # Tiap putaran, kita buat 1 user dan langsung ukur kecepatannya.
        for i in range(JUMLAH_PERCOBAAN):
            
            # Kita buat "tugas kecil" dulu untuk memasukkan 1 user.
            def simpan_satu_user():
                # 1. Bikin data palsu
                user = UserModel(name=faker.name(), email=faker.email())
                # 2. Masukkan ke database
                db.add(user)
                # 3. Simpan permanen (garis finisnya di sini)
                db.commit()

            # Sekarang, kita minta stopwatch mengukur "tugas kecil" di atas.
            # Karena tugasnya sudah lengkap, kita bungkus pakai kotak lambda.
            waktu_ms = ukur_waktu_database(lambda: simpan_satu_user())
            
            # Masukkan hasil waktunya ke dalam kotak wadah
            daftar_waktu_ms.append(waktu_ms)

            print(f"Putaran ke-{i + 1} berhasil! Waktu: {waktu_ms:.2f} ms")

        # ANALISIS: Menghitung rata-rata dari kotak wadah yang sekarang sudah berisi 20 angka
        rata_rata = hitung_mean(daftar_waktu_ms)
        
        print(f"\n--- Analisis Waktu Insert Database ({JUMLAH_PERCOBAAN}x) ---")
        print(f"Rata-rata waktu insert: {rata_rata:.2f} ms")
    
        # HAKIM (Ambang Batas): Pastikan di bawah 100 milidetik
        ambang_maksimal = 100
        assert rata_rata < ambang_maksimal, (
            f"Gagal! Penambahan user lewat database terlalu lambat. Rata-rata: {rata_rata:.2f} ms"
        )
        
    finally:
        # FINALLY: Ini adalah tukang bersih-bersih. 
        # Apa pun yang terjadi (entah tesnya sukses atau error/gagal di tengah jalan),
        # pintu koneksi database harus selalu ditutup agar komputer tidak berat.
        db.close()

# END test_performa_insert_user_database yang benar 

# disini untuk buat test_performa_delete_user_database tidak perlu 2 fungsi didalam loop 
def test_performa_delete_user_database():
    db = next(get_db())

    JUMLAH_PERCOBAAN = 20
    daftar_waktu_ms = []

    try:
        for i in range(JUMLAH_PERCOBAAN):
            # 1. Bikin data palsu
            user_target = UserModel(name=faker.name(), email=faker.email())
            # 2. Masukkan ke database
            db.add(user_target)
            # 3. Simpan permanen (garis finisnya di sini)
            db.commit()

            def hapus_satu_user():
                db.delete(user_target)
                db.commit()
            
            waktu_ms = ukur_waktu_database(lambda: hapus_satu_user())
            daftar_waktu_ms.append(waktu_ms)

            print(f"Putaran ke - {i + 1} Berhasil ! Waktu: {waktu_ms:.2f} ms")

        rata_rata = hitung_mean(daftar_waktu_ms)

        print(f"\n--- Analisis Waktu Delete Database ({JUMLAH_PERCOBAAN}x) ---")
        print(f"Rata-rata waktu delete: {rata_rata:.2f} ms")

        ambang_maksimal = 100
        assert rata_rata < ambang_maksimal, (
            f"Gagal! Hapus user lewat database terlalu lambat. Rata-rata: {rata_rata:.2f} ms"
        )
    finally:
        db.close()