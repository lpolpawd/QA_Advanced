**Contoh**

ID : TC-001
Judul : Tambah produk dengan data valid
Precondition : Database kosong
Langkah : 1. Kirim POST /produk dengan nama, harga, stok yang valid
Ekspektasi : Status 201, response berisi data produk yang ditambahkan
Hasil Aktual : Status 201, response berisi data produk yang ditambahkan
Status : Pass

---

ID : TC-002
Judul : ambil semua produk saat database kosong
Precondition : Database kosong
Langkah : 1. Kirim GET /produk
Ekspektasi : Status 200, response berisi array kosong []
Hasil Aktual : Status 200, response berisi []
Status : Pass

---

ID : TC-003
Judul : ambil produk dengan ID
Precondition : Database kosong
Langkah : 1. Kirim POST /produk dengan data yang valid, 2. Kirim GET /produk/0
Ekspektasi : Status 200, response berisi data dengan id nomor 0
Hasil Aktual : Status 200, response berisi data dengan id nomor 0
Status : Pass

---