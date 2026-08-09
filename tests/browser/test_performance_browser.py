import time, os
from tests.algorithms.stats import hitung_mean

# BEST PRACTICE
# ============ POLA LOGIKA ANTI-NYASAR (FIXED) ============

# 1. BACA: Dapatkan lokasi fisik file ini
# Hasil: .../qa_automation_learning/2/E2E/tests/browser/test_performance_browser.py
lokasi_script_ini = os.path.abspath(__file__) 

# 2. HANCURKAN: Buang nama filenya, ambil nama foldernya
# Hasil: .../qa_automation_learning/2/E2E/tests/browser
folder_browser = os.path.dirname(lokasi_script_ini) 

# 3. MUNDUR 1X: Keluar dari folder 'browser' ke folder 'tests'
# Hasil: .../qa_automation_learning/2/E2E/tests
folder_tests = os.path.dirname(folder_browser) 

# 4. MUNDUR 2X: Keluar dari folder 'tests' ke folder 'E2E' (Tempat index.html berada)
# Hasil: .../qa_automation_learning/2/E2E
folder_e2e = os.path.dirname(folder_tests)   

# 5. RANGKAI: Tempelkan folder E2E langsung dengan nama filenya
# Hasil Akhir: .../qa_automation_learning/2/E2E/index.html
lokasi_file = os.path.join(folder_e2e, "index.html")

def ukur_waktu_browser(tugas_browser):
    """Stopwatch khusus untuk tugas-tugas browser."""
    waktu_mulai = time.perf_counter()
    tugas_browser()  # Jalankan apapun tugas yang diminta
    waktu_selesai = time.perf_counter()

    waktu_ms = (waktu_selesai - waktu_mulai) * 1000
    return waktu_ms

def test_performa_buka_halaman_users(page):
    # ============ 1. PERSIAPAN ============
    # Browser itu berat, jadi kita tes 5 kali saja agar komputermu tidak ngos-ngosan
    JUMLAH_PERCOBAAN = 5 
    daftar_waktu_ms = []

    # ============ 2. KUMPULKAN DATA ============
    for i in range(JUMLAH_PERCOBAAN):
        # Kita bungkus perintah page.goto pakai 'lambda' supaya tertahan 
        # dan tidak langsung jalan sebelum stopwatch ditekan.
        # Catatan: Sesuaikan URL "http://localhost:8000" dengan URL aplikasimu.
        waktu_ms = ukur_waktu_browser(
            lambda: page.goto(f"file://{lokasi_file}")
        )
        daftar_waktu_ms.append(waktu_ms)

        print(f"\n Putaran membuka halaman ke -{i + 1} Berhasil ! Waktu: {waktu_ms:.2f} ms")

    # ============ 3. ANALISIS ============
    rata_rata = hitung_mean(daftar_waktu_ms)

    print(f"\n--- Analisis Waktu Muat Halaman Browser ({JUMLAH_PERCOBAAN}x) ---")
    print(f"Rata-rata waktu muat: {rata_rata:.2f} ms")

    # ============ 4. HAKIM (ASSERTION) ============
    # Karena browser butuh waktu melukis layar, batas toleransinya kita buat lebih besar.
    # 2000 ms = 2 detik.
    AMBANG_MAKSIMAL_MS = 2000
    assert rata_rata < AMBANG_MAKSIMAL_MS, (
        f"Gagal! Halaman terlalu lambat. Rata-rata: {rata_rata:.2f} ms"
    )