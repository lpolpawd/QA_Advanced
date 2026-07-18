from fastapi import FastAPI, Depends
from pydantic import BaseModel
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
class UserSchema(BaseModel):
    name: str
    email: str

@app.get("/users")
def get_semua_user(db: Session = Depends(get_db)):
    return db.query(UserModel).all()

@app.post("/users")
def tambah_user(user_data: UserSchema, db: Session = Depends(get_db)):
    db_user = UserModel(name=user_data.name, email=user_data.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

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