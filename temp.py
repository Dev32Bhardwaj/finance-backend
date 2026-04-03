from app.database import SessionLocal
from app import models
from passlib.context import CryptContext

# Initialize bcrypt context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Create DB session
db = SessionLocal()

# Check if admin already exists
admin = db.query(models.User).filter(models.User.username == "admin").first()
if not admin:
    admin_user = models.User(
        username="admin",
        password_hash=pwd_context.hash("admin123"),  # safe bcrypt hash
        role="admin"
    )
    db.add(admin_user)
    db.commit()
    print("Default admin created: username=admin, password=admin123")
else:
    print("Admin already exists")

db.close()
