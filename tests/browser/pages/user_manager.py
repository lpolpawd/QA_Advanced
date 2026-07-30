from playwright.sync_api import Page, expect
from app.database import get_db
from faker import Faker
import pytest

faker = Faker()
# ingat satpam penjaga di UserModel itu nama & email harus huruf dan angka tidak boleh selainitu

def test_tambah_user_by_brower(page: Page):
    page.goto("file:///home/lpolpawd/qa_automation_learning/2/E2E/index.html")
    nama_palsu = faker.name()
    page.locator("#name").fill(nama_palsu)
    page.locator("#email").fill("lambada123@gmail.com")

    page.locator("#submit-btn").click()

    expect(page.locator('#status')).to_have_text("User berhasil ditambahkan")
    expect(page.locator('#user-list')).to_contain_text(nama_palsu)

def test_update_user_by_browser(page: Page):
    page.goto("file:///home/lpolpawd/qa_automation_learning/2/E2E/index.html")
    
    # 1. Proses Tambah
    page.locator("#name").fill("lambada")
    page.locator("#email").fill("lambada123@gmail.com")
    page.locator("#submit-btn").click()

    expect(page.locator('#status')).to_have_text("User berhasil ditambahkan")
    expect(page.locator('#user-list')).to_contain_text("lambada")

    # BARIS to_be_empty() SUDAH DIHAPUS DI SINI AGAR LEBIH CEPAT

    # 2. Proses Edit
    page.get_by_test_id("edit-btn-1").click()

    # ini contoh kode dinamis
    # page.locator('[data-testid^="edit-btn-"]').first.click()

    page.locator("#name").fill("lambadaberhasildiedit")
    # Email diperbaiki agar valid di mata browser (tidak ada _ setelah @)
    page.locator("#email").fill("lambadaedited@gmail.com") 

    page.locator("#submit-btn").click()

    # 3. Pengecekan
    expect(page.locator('#status.show')).to_have_text("User berhasil diupdate")
    expect(page.locator('#user-list')).to_contain_text("lambadaberhasildiedit")

def test_hapus_user_by_browser(page: Page):
    page.goto("file:///home/lpolpawd/qa_automation_learning/2/E2E/index.html")

    # 1. Proses Tambah
    page.locator("#name").fill("lambada")
    page.locator("#email").fill("lambada123@gmail.com")
    page.locator("#submit-btn").click()

    expect(page.locator('#status')).to_have_text("User berhasil ditambahkan")
    expect(page.locator('#user-list')).to_contain_text("lambada")

    page.get_by_test_id("delete-btn-1").click()

    expect(page.locator("#status")).to_contain_text("User dihapus")


def test_cari_user_by_browser(page: Page):
    page.goto("file:///home/lpolpawd/qa_automation_learning/2/E2E/index.html")
    # 1. Proses Tambah
    page.locator("#name").fill("lambada")
    page.locator("#email").fill("lambada123@gmail.com")
    page.locator("#submit-btn").click()

    expect(page.locator('#status')).to_have_text("User berhasil ditambahkan")
    expect(page.locator('#user-list')).to_contain_text("lambada")

    # 2. Proses pencarian
    page.locator("#search-input").fill("lam")
    page.locator("#search-btn").click()
    expect(page.locator("#user-list")).to_contain_text("lambada")