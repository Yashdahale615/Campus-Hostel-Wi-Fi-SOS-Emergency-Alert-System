"""
Command-line test for SOS sender functionality
"""

import utils
import config
from database import AlertDatabase

def test_send_alert():
    """Test sending an alert without GUI"""
    print("\n" + "="*60)
    print("Testing SOS Sender Functionality")
    print("="*60)
    
    # Create test alert
    user_name = "Test Student"
    building = "Hostel Block 1"
    room = "201"
    emergency_type = "Medical"
    message = "This is a test emergency alert"
    
    print(f"\nCreating alert:")
    print(f"  User: {user_name}")
    print(f"  Building: {building}")
    print(f"  Room: {room}")
    print(f"  Type: {emergency_type}")
    print(f"  Message: {message}")
    
    # Create alert message
    alert_data = utils.create_alert_message(
        user_name, building, room, emergency_type, message
    )
    
    print(f"\n✓ Alert created with timestamp: {alert_data['timestamp']}")
    print(f"✓ IP Address: {alert_data['ip_address']}")
    
    # Validate
    is_valid, error = utils.validate_alert_data(alert_data)
    if is_valid:
        print("✓ Alert validation passed")
    else:
        print(f"✗ Validation failed: {error}")
        return False
    
    # Check rate limit
    db = AlertDatabase()
    can_send = db.check_rate_limit(alert_data['ip_address'])
    if can_send:
        print("✓ Rate limit check passed")
    else:
        print("✗ Rate limit exceeded")
        return False
    
    # Save to database
    alert_id = db.save_alert(alert_data)
    print(f"✓ Alert saved to database (ID: {alert_id})")
    
    # Send UDP broadcast
    print("\n✓ Broadcasting alert via UDP...")
    success = utils.send_udp_broadcast(alert_data)
    
    if success:
        print("✓ UDP broadcast sent successfully!")
    else:
        print("✗ UDP broadcast failed")
        return False
    
    print("\n" + "="*60)
    print("✅ SENDER TEST PASSED!")
    print("="*60)
    print("\nThe alert has been:")
    print("  1. Created and validated")
    print("  2. Saved to database")
    print("  3. Broadcast via UDP")
    print("\nIf receiver_hub.py or web_dashboard.py is running,")
    print("they should have received this alert!")
    
    return True

if __name__ == "__main__":
    try:
        test_send_alert()
    except Exception as e:
        print(f"\n❌ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
