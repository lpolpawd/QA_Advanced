# Test fungsi2 kecil tanpa database & internet
# Test murni itu TIDAK BOLEH sentuh API, database, atau internet sama sekali. Unit test cuma mengetes fungsi pembantu (helper/utility) yang sifatnya independen dan cuma olah data/logika murni.
# seperti salah 1 contoh dibawah yang hanya mengecek satpam penjaga regex (regular expression) tanpa internet, database, dan API
# Contoh :
import pytest
from app.main import UserSchema
from pydantic import ValidationError
from faker import Faker

faker = Faker()

# def=fungsi, test_userschema_nama_valid=namafungsi, ()=parameter, : = kode khusus dimana logika ditulis, ValidationError = module yang diambil dari pydantic, spesifik untuk mengirimkan pesan error.
def test_userschema_nama_valid():
    # Nama alfanumerik + spasi harus lolos
    user = UserSchema(name="Budi 123", email="budi@gmail.com")
    assert user.name == "Budi 123"


# Best Practice Code
# BACA: Bikin 3 nama palsu yang masing-masing ujungnya ditambahin karakter aneh "!-$"
fake_names_aneh = [faker.name() + "!-$^#$!#%&" for _ in range(3)] 
# # Hasilnya berupa list isi 3 data, contoh: ["Budi!-$", "Siti!-$", "Joko!-$"]

# # BACA: Bikin 3 email palsu juga
fake_emails = [faker.email() for _ in range(3)]
# Hasilnya berupa list isi 3 data, contoh: ["a@gmail.com", "b@gmail.com", "c@gmail.com"]

# BACA: Pasangkan nama ke-1 dengan email ke-1, nama ke-2 dengan email ke-2, dst.
data_uji_coba = list(zip(fake_names_aneh, fake_emails))

# BACA: Berikan 3 pasang data ini ke Pytest. Pytest akan otomatis MENJALANKAN TES INI 3 KALI!
@pytest.mark.parametrize("nama_palsu, email_palsu", data_uji_coba)
def test_userschema_nama_simbol_harus_gagal_pakai_pytestmarkparametrize(nama_palsu, email_palsu):
    # BACA: SAYA MAU MAKE SURE! Kalau UserSchema dimasukkan nama aneh, dia HARUS ERROR (ValidationError).
    with pytest.raises(ValidationError):
        UserSchema(name=nama_palsu, email=email_palsu)

# tidak pakai faker alias pure hardcoded
def test_userschema_nama_simbol_harus_gagal_normal():
    # Nama dengan karakter aneh harus melempar ValidationError dari Pydantic
    with pytest.raises(ValidationError):
        UserSchema(name="budi!lo<^", email="emailsay@gmail.com")