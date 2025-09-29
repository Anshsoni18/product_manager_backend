from sqlalchemy.orm import Session
from app.db.database import SessionLocal, engine
from app.db.models import Base, User, Category
from app.core.auth import get_password_hash

def init_database():
    """Initialize database with default data"""
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Check if users already exist
        existing_users = db.query(User).count()
        if existing_users == 0:
            # Create default users
            admin_user = User(
                email="admin@gmail.com",
                username="admin",
                hashed_password=get_password_hash("123456"),
                role="admin"
            )
            
            regular_user = User(
                email="user@gmail.com",
                username="user",
                hashed_password=get_password_hash("123456"),
                role="user"
            )
            
            db.add(admin_user)
            db.add(regular_user)
            print("✅ Default users created")
        
        # Check if categories already exist
        existing_categories = db.query(Category).count()
        if existing_categories == 0:
            # Create default categories
            categories = [
                Category(name="Electronics", description="Electronic gadgets and devices"),
                Category(name="Clothing", description="Fashion and apparel items"),
                Category(name="Home & Garden", description="Home improvement and garden supplies")
            ]
            
            for category in categories:
                db.add(category)
            print("✅ Default categories created")
        
        db.commit()
        print("✅ Database initialized successfully!")
        
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_database()