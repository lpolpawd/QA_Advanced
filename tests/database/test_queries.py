# test query & manipulasi data ke DB langsung
# Contoh:
from app.database import get_db, User as UserModel

def test_query_database_langsung(client):
    # Buat user via API dulu
    client.post("/users", json={"name": "UserDB", "email": "db@gmail.com"})
    
    # Ambil sesi DB langsung dari fungsi get_db()
    db = next(get_db())
    
    # Cek query SQLAlchemy langsung
    user_in_db = db.query(UserModel).filter(UserModel.name == "UserDB").first()
    assert user_in_db is not None
    assert user_in_db.email == "db@gmail.com"
    
    db.close()

