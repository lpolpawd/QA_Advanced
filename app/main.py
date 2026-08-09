from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.database import get_db, init_db, User as UserModel
from fastapi.middleware.cors import CORSMiddleware

# Inisialisasi database saat aplikasi jalan
init_db()

app = FastAPI()

# Perbaikan cara memasang CORS agar HTML bisa terhubung
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Sesuaikan dengan apa yang dikirim HTML
# disini UserSchema Itu bertipe str dan bukan list[] jadi dia hanya bisa mengirim 1 object
class UserSchema(BaseModel):
    # "DARI AWAL TEKS (^), isinya HARUS berupa kumpulan huruf, angka, atau spasi ([a-zA-Z0-9 ]), boleh sebanyak 1 karakter atau lebih (+), dan HARUS BEGITU SAMPAI AKHIR TEKS ($). Tidak boleh ada simbol aneh di mana pun!"
    name: str = Field(..., min_length=1, max_length=50, pattern=r"^[a-zA-Z0-9 ]+$")
    email: str

@app.get("/users")
def get_semua_user(db: Session = Depends(get_db)):
    semua_daftar_user = db.query(UserModel).all()
    return semua_daftar_user

@app.post("/users")
def tambah_user(user_data: UserSchema, db: Session = Depends(get_db)):
    db_user = UserModel(name=user_data.name, email=user_data.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users/cari")
def cari_user(name: str, db: Session = Depends(get_db)):
    hasil = db.query(UserModel).filter(
        UserModel.name.ilike(f"%{name}%")
    ).all()
    if not hasil:
        raise HTTPException(status_code=204, detail=f"user '{name}' tidak ditemukan")
    return hasil

@app.put("/users/{id}")
def edit_user(id: int, user_data: UserSchema, db: Session = Depends(get_db)):
    db_user = db.query(UserModel).filter(UserModel.id == id).first()
    if db_user:
        db_user.name = user_data.name
        db_user.email = user_data.email
        db.commit()
        db.refresh(db_user)
    return db_user

@app.delete("/users/{id}")
def hapus_user(id: int, db: Session = Depends(get_db)):
    db_user = db.query(UserModel).filter(UserModel.id == id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
    return {"status": "sukses dihapus"}