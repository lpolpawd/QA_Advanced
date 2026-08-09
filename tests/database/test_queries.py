# test query & manipulasi data ke DB langsung
# Di tes yang kamu tunjukkan tadi, kamu memasukkan data menggunakan API (`client.post`). Untuk tes yang **khusus database**, praktik yang lebih bersih adalah: masukkan data awalnya langsung lewat perintah database juga (memakai perintah tambah data dari SQLAlchemy), bukan lewat API.
# Contoh:
from app.database import get_db, User as UserModel
from faker import Faker

faker = Faker()

def test_query_database_langsung_1_user_saja(client):
    # Buat user via API dulu
    nama_palsu = faker.name()
    email_palsu = faker.email()

    client.post("/users", json={"name": nama_palsu, "email": email_palsu})
    
    # Ambil sesi DB langsung dari fungsi get_db()
    db = next(get_db())
    
    # Cek query SQLAlchemy langsung
    user_in_db = db.query(UserModel).filter(UserModel.name == nama_palsu).first()
    assert user_in_db is not None
    assert user_in_db.email == email_palsu
    
    db.close()

def test_query_database_langsung_loop_3_user(client):
    # Buat 3 user satu per satu
    for _ in range(3):
        nama = faker.name()
        email = faker.email()
        
        # Kirim ke API (kirim string biasa, bukan list)
        response_post = client.post("/users", json={"name": nama, "email": email})
        assert response_post.status_code == 200

    # Ambil sesi DB
    db = next(get_db())
    
    try:
        # Cek apakah total user di DB ada 3
        total_user = db.query(UserModel).count()
        assert total_user == 3

        # Ambil user pertama
        user_pertama = db.query(UserModel).first()
        assert user_pertama is not None
    finally:
        db.close()

# Pure database code, with sqlalchemy
def test_query_database_langsung_1_user_saja():
    # 1. Buka koneksi/pintu ke database
    db = next(get_db())
    
    try:
        nama_palsu = faker.name()
        email_palsu = faker.email()

        # 2. LANGSUNG BIKIN USER DENGAN SQLALCHEMY (Bukan lewat API lagi!)
        user_baru = UserModel(name=nama_palsu, email=email_palsu)
        db.add(user_baru)      # Masukkan ke keranjang DB
        db.commit()            # Tekan tombol "SAVE" ke Database

        # 3. Cek apakah datanya benar-benar sudah masuk di DB
        user_in_db = db.query(UserModel).filter(UserModel.name == nama_palsu).first()
        assert user_in_db is not None
        assert user_in_db.email == email_palsu

    finally:
        # 4. Selalu tutup pintu database setelah selesai tes
        db.close()


def test_query_database_langsung_loop_3_user():
    # 1. Buka koneksi database
    db = next(get_db())
    
    try:
        # 2. Bikin 3 user sekaligus pakai SQLAlchemy
        daftar_user_baru = []
        for _ in range(3):
            user = UserModel(name=faker.name(), email=faker.email())
            daftar_user_baru.append(user)
        
        # Masukkan 3 user sekaligus (db.add_all jauh lebih cepat daripada satu-satu)
        db.add_all(daftar_user_baru)
        db.commit() # Simpan semuanya ke DB

        # 3. Cek apakah total user di DB benar-benar ada 3
        total_user = db.query(UserModel).count()
        assert total_user == 3

        # 4. Ambil user pertama buat dipastikan ada
        user_pertama = db.query(UserModel).first()
        assert user_pertama is not None

    finally:
        # Selalu tutup pintu DB
        db.close()

def test_ubah_email_user_di_database():
    db = next(get_db())

    try:
        # membuat wadah kosong bertipe list
        daftar_user_baru = []

        # perulangan 3 kali
        for _ in range(3):
            # buat object bernama 'user' berisi library faker untuk membuat 'UserModel'
            user = UserModel(name=faker.name(), email=faker.email())
            # panggil method append untuk memasukkan objek user dikarenakan UserModel hanya bisa memasukkan per 1 data, jadi harus pakai method append
            daftar_user_baru.append(user)

        db.add_all(daftar_user_baru)
        db.commit()

        # Langkah 1: Ambil user pertama yang ada di database
        user_yang_mau_diganti = db.query(UserModel).first()

        # Langkah 2: Buat email baru
        email_baru = "email_baru_super_keren@gmail.com"

        # Langkah 3: Langsung ganti email-nya di dalam objek
        user_yang_mau_diganti.email = email_baru

        # Langkah 4: Simpan perubahannya ke database!
        db.commit()

        # ==========================================
        # 🧪 BUKTI/TEST (Apakah beneran berubah?)
        # ==========================================
        # Cek ulang ke DB apakah email user tadi sudah berubah
        user_di_db = db.query(UserModel).filter(UserModel.id == user_yang_mau_diganti.id).first()
        assert user_di_db.email == email_baru

    finally:
        db.close()

# def test_hapus_user_dari_database_sampai_bersih():

# def test_database_harus_menolak_email_yang_sama():

# test_cari_user_yang_memang_tidak_pernah_ada():
