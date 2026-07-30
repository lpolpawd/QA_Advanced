from playwright.sync_api import Page

def test_isi_form(page: Page):
    page.goto("https://demoqa.com/text-box")
    
    # Isi form
    page.locator("#userName").fill("Budi Santoso")
    page.locator("#userEmail").fill("budi@gmail.com")
    page.locator("#currentAddress").fill("Jl. Merdeka No. 1, Jakarta")
    
    # Klik submit
    page.locator("#submit").click()
    
    # Verifikasi output muncul
    assert "Budi Santoso" in page.locator("#output").text_content()
    assert "budi@gmail.com" in page.locator("#output").text_content()

def test_isi_automation_practice_form(page: Page):
    page.goto("https://demoqa.com/automation-practice-form")

    page.locator("#firstName").fill("krab")
    page.locator("#lastName").fill("2302")

    page.locator("#userEmail").fill("krab@gmail.com")
    # 1. Ketik huruf depannya di kolom Subject
    page.locator("#subjectsInput").fill("Math")

    # 2. Klik pilihan yang muncul di bawahnya (kita cari elemen yang punya teks "Math")
    page.locator(".subjects-auto-complete__menu").get_by_text("Math").click()

    page.locator("#userNumber").fill("1245782356")

    # 1. Klik dulu kolom tanggalnya
    page.locator("#dateOfBirthInput").click()

    # 2. Tekan tombol Ctrl + A (buat Windows) atau Meta + A (buat Mac) untuk nge-blok semua teks tanggal bawaan
    page.locator("#dateOfBirthInput").press("Control+a")

    # 3. Ketik tanggal baru yang kamu mau (Formatnya: DD MMM YYYY, contoh: 28 Jan 2026)
    page.locator("#dateOfBirthInput").fill("28 Jan 2026")

    # 4. Tekan Enter untuk konfirmasi
    page.locator("#dateOfBirthInput").press("Enter")

    # Memilih Gender (Klik label tulisan "Male")
    page.get_by_text("Male", exact=True).click()

    # Memilih Hobbies (Klik label tulisan "Sports" dan "Music")
    page.get_by_text("Sports", exact=True).click()
    page.get_by_text("Music", exact=True).click()

    # 1. Klik dropdown "Select State"
    page.locator("#state").click()

    # 2. Klik pilihan "NCR" yang muncul di dalamnya
    page.locator("#state").get_by_text("NCR", exact=True).click()

    # 3. Klik dropdown "Select City" (baru kebuka setelah State diisi)
    page.locator("#city").click()

    # 4. Klik pilihan "Delhi"
    page.locator("#city").get_by_text("Delhi", exact=True).click()
    # Arahkan ke file yang ada di komputermu
    page.locator("#uploadPicture").set_input_files("/home/lpolpawd/Pictures/sidooh.png")

    page.locator("#submit").click()

    assert page.locator("#example-modal-sizes-title-lg").is_visible()
    assert "Thanks for submitting the form" in page.locator("#example-modal-sizes-title-lg").text_content()