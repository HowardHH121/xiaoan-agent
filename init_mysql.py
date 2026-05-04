# Initialize MySQL database
import sys
import os

sys.path.insert(0, "F:/agent")
os.chdir("F:/agent")
os.environ["USE_SQLITE"] = "false"

from src.db.session import SessionLocal, init_db
from src.models import Role, User, Medication, Reminder, Device
from datetime import time


def main():
    """初始化数据库表和示例数据"""
    # 1. 创建表
    print("Creating tables...")
    init_db()
    print("[OK] Tables created")
    
    db = SessionLocal()
    try:
        # 2. 初始化角色
        roles_data = [
            {"name": "admin", "description": "System Administrator"},
            {"name": "user", "description": "Medication User"},
            {"name": "caregiver", "description": "Caregiver"},
        ]
        for role_data in roles_data:
            existing = db.query(Role).filter(Role.name == role_data["name"]).first()
            if not existing:
                role = Role(**role_data)
                db.add(role)
        db.commit()
        print("[OK] Roles initialized")

        # 3. 初始化药品
        meds_data = [
            {"name": "Aspirin", "specification": "100mg/tablet", "manufacturer": "Bayer", "description": "For preventing cardiovascular diseases"},
            {"name": "Vitamin D", "specification": "400IU/tablet", "manufacturer": "Generic", "description": "For bone health"},
        ]
        for med_data in meds_data:
            existing = db.query(Medication).filter(Medication.name == med_data["name"]).first()
            if not existing:
                med = Medication(**med_data)
                db.add(med)
        db.commit()
        print("[OK] Medications initialized")

        # 4. 初始化用户
        user_role = db.query(Role).filter(Role.name == "user").first()
        existing = db.query(User).filter(User.username == "testuser").first()
        if not existing:
            user = User(
                username="testuser",
                password_hash="$2b$12$dummyhash123456789",
                role_id=user_role.id,
                phone="13800138000",
                email="test@example.com"
            )
            db.add(user)
            db.commit()
            print("[OK] User initialized")

        # 5. 初始化提醒
        user = db.query(User).first()
        med = db.query(Medication).first()
        if user and med:
            existing = db.query(Reminder).filter(Reminder.user_id == user.id).first()
            if not existing:
                reminder = Reminder(
                    user_id=user.id,
                    medication_id=med.id,
                    dose=1,
                    remind_time=time(8, 0),
                    repeat_type="daily",
                    is_active=True
                )
                db.add(reminder)
                db.commit()
                print("[OK] Reminder initialized")

        # 6. 初始化设备
        existing = db.query(Device).filter(Device.name == "Bedroom MedBox").first()
        if not existing:
            device = Device(
                name="Bedroom MedBox",
                device_type="box",
                status="online",
                config={"led_pin": 1, "buzzer_pin": 2}
            )
            db.add(device)
            db.commit()
            print("[OK] Device initialized")

        print("\n=== MySQL Database Initialized ===")
        print(f"Users: {db.query(User).count()}")
        print(f"Roles: {db.query(Role).count()}")
        print(f"Medications: {db.query(Medication).count()}")
        print(f"Reminders: {db.query(Reminder).count()}")
        print(f"Devices: {db.query(Device).count()}")
        
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()