# Smart Medication Box - Test Script
# Test if data models work correctly
import sys
sys.path.insert(0, '.')

# Set environment variable (use SQLite)
import os
os.environ["USE_SQLITE"] = "true"

def test_models():
    """Test model imports"""
    try:
        from src.db.session import Base, engine, init_db
        from src.models import Role, User, Medication, Reminder, MedicationRecord, Device, DeviceLog
        
        # Initialize database
        init_db()
        print("[OK] Database tables created successfully")
        
        # Test imports
        print(f"[OK] Role: {Role.__tablename__}")
        print(f"[OK] User: {User.__tablename__}")
        print(f"[OK] Medication: {Medication.__tablename__}")
        print(f"[OK] Reminder: {Reminder.__tablename__}")
        print(f"[OK] MedicationRecord: {MedicationRecord.__tablename__}")
        print(f"[OK] Device: {Device.__tablename__}")
        print(f"[OK] DeviceLog: {DeviceLog.__tablename__}")
        
        print("\nAll models created successfully!")
        return True
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    test_models()