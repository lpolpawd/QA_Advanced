from faker import Faker

fake = Faker()
# tes endpoint API khusus users, pakai TestClient dari FASTAPI
# Contoh :
def test_tambah_dan_get_user_via_api(client):
    # 1. Test POST /users
    nama_palsu = fake.name()
    email_palsu = fake.email()
    response_post = client.post("/users", json={"name": nama_palsu, "email": email_palsu})
    assert response_post.status_code == 200
    data_post = response_post.json()

    assert data_post["name"] == nama_palsu
    assert data_post["email"] == email_palsu
    
    # 2. Test GET /users
    response_get = client.get("/users")
    assert response_get.status_code == 200
    users = response_get.json()
    assert len(users) > 0


def test_edit_dan_get_user_via_api(client):
    # 1. POST User Baru
    response_post = client.post("/users", json={"name": fake.name(), "email": fake.email()})
    assert response_post.status_code == 200
    
    # Ambil ID asli yang dikembalikan oleh database
    user_created = response_post.json()  # Pake kurung ()
    user_id = user_created["id"]

    # 2. Siapkan data baru untuk PUT (Simpan email ke variabel)
    email_baru = fake.email()
    payload_edit = {"name": "lpolpawd", "email": email_baru}

    # 3. Kirim Request PUT ke ID yang tepat (/users/{user_id})
    response_put = client.put(f"/users/{user_id}", json=payload_edit)
    assert response_put.status_code == 200

    # 4. Ambil hasil respon JSON-nya (Pake kurung ())
    # Endpoint PUT di main.py kamu mengembalikan 1 Object Dictionary, BUKAN List![cite: 3]
    data_put = response_put.json()

    # 5. Assert hasilnya
    assert data_put["name"] == "lpolpawd"
    assert data_put["email"] == email_baru

def test_hapus_user_via_api(client):
    nama_palsu = fake.name()
    response_post = client.post("/users", json={"name": nama_palsu, "email": fake.email()})
    assert response_post.status_code == 200

    data_post = response_post.json()
    user_id = data_post["id"]
    assert data_post["name"] == nama_palsu


    response_delete = client.delete(f"/users/{user_id}")
    assert response_delete.status_code == 200