# Test CRUD operations
import sys
import os

sys.path.insert(0, "F:/agent")
os.chdir("F:/agent")
os.environ["USE_SQLITE"] = "false"

from src.db.session import SessionLocal
from src.crud import UserCRUD, MedicationCRUD, ReminderCRUD, RecordCRUD, DeviceCRUD
from datetime import datetime


def test_user_crud():
    """测试用户CRUD"""
    print("\n=== Testing UserCRUD ===")
    db = SessionLocal()
    
    # Get all users
    users = UserCRUD.get_all(db)
    print(f"[OK] Get all users: {len(users)}")
    
    # Get by username
    user = UserCRUD.get_by_username(db, "testuser")
    print(f"[OK] Get by username: {user.username if user else 'None'}")
    
    # Count
    count = UserCRUD.count(db)
    print(f"[OK] User count: {count}")
    
    db.close()


def test_medication_crud():
    """测试药品CRUD"""
    print("\n=== Testing MedicationCRUD ===")
    db = SessionLocal()
    
    # Get all medications
    meds = MedicationCRUD.get_all(db)
    print(f"[OK] Get all medications: {len(meds)}")
    for med in meds:
        print(f"   - {med.name} ({med.specification})")
    
    # Count
    count = MedicationCRUD.count(db)
    print(f"[OK] Medication count: {count}")
    
    db.close()


def test_reminder_crud():
    """测试提醒CRUD"""
    print("\n=== Testing ReminderCRUD ===")
    db = SessionLocal()
    
    user = UserCRUD.get_by_username(db, "testuser")
    if user:
        # Get by user
        reminders = ReminderCRUD.get_by_user(db, user.id)
        print(f"[OK] Get reminders by user: {len(reminders)}")
        
        # Get active
        active = ReminderCRUD.get_active_by_user(db, user.id)
        print(f"[OK] Get active reminders: {len(active)}")
        
        # Count by user
        count = ReminderCRUD.count_by_user(db, user.id)
        print(f"[OK] Reminder count for user: {count}")
    
    db.close()


def test_record_crud():
    """测试记录CRUD"""
    print("\n=== Testing RecordCRUD ===")
    db = SessionLocal()
    
    user = UserCRUD.get_by_username(db, "testuser")
    if user:
        # Get today
        records = RecordCRUD.get_today(db, user.id)
        print(f"[OK] Get today's records: {len(records)}")
        
        # Get pending
        pending = RecordCRUD.get_pending(db, user.id)
        print(f"[OK] Get pending records: {len(pending)}")
        
        # Compliance rate
        rate = RecordCRUD.get_compliance_rate(db, user.id, days=7)
        print(f"[OK] Compliance rate (7 days): {rate}%")
    
    db.close()


def test_device_crud():
    """测试设备CRUD"""
    print("\n=== Testing DeviceCRUD ===")
    db = SessionLocal()
    
    # Get all devices
    devices = DeviceCRUD.get_all_devices(db)
    print(f"[OK] Get all devices: {len(devices)}")
    for dev in devices:
        print(f"   - {dev.name} ({dev.device_type}): {dev.status}")
    
    # Get online
    online = DeviceCRUD.get_online_devices(db)
    print(f"[OK] Online devices: {len(online)}")
    
    # Get logs for first device
    if devices:
        logs = DeviceCRUD.get_logs_by_device(db, devices[0].id)
        print(f"[OK] Device logs: {len(logs)}")
    
    # Count
    count = DeviceCRUD.count_devices(db)
    print(f"[OK] Device count: {count}")
    
    db.close()


def main():
    print("=== Testing CRUD Operations ===")
    
    test_user_crud()
    test_medication_crud()
    test_reminder_crud()
    test_record_crud()
    test_device_crud()
    
    print("\n=== All CRUD Tests Passed ===")


if __name__ == "__main__":
    main()