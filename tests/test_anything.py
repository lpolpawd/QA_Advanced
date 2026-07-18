import sqlite3
from playwright.sync_api import Page

# Best Practice code
def test_tampilkan_daftar_user(client):
    response = client.post("/users", json={"name" : "lpolpawd", "email" : "testing@gmail.com"})
    assert response.status_code == 200
    
    response_get = client.get("/users")
    
    # 1. Kita keluarkan orang pertama dari gerbong, panggil saja dia "user_pertama"
    user_pertama = response_get.json()[0]
    
    # 2. Sekarang kita bisa nanya nama dan emailnya dengan rapi
    assert user_pertama["name"] == "lpolpawd"
    assert user_pertama["email"] == "testing@gmail.com"

def test_apakah_user_tersimpan_di_database(client):
    client.post("/users", json={"name": "lpolpawd", "email": "klakla@gmail.com"})
    
    # Verifikasi langsung ke database
    conn = sqlite3.connect("learnQA.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM isi_form_pendaftaran WHERE name = 'lpolpawd'")
    hasil = cursor.fetchone()
    conn.close()
    
    assert hasil is not None
    assert hasil[1] == "lpolpawd"
    assert hasil[2] == "klakla@gmail.com"

def test_tambah_user_by_brower(page: Page):
    page.goto("file:///home/lpolpawd/qa_automation_learning/2/E2E/UI/index.html")
    page.locator("#name").fill("lpolpawd")
    page.locator("#email").fill("lpolpawd@gmail.com")

    page.locator("#submit-btn").click()
    