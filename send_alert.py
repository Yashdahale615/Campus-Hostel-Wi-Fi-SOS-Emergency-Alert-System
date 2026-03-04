"""
Interactive Command-Line SOS Sender
Simple alternative to GUI - works on all systems
"""

import config
import utils
from database import AlertDatabase

def print_header():
    """Print header"""
    print("\n" + "="*60)
    print("🚨 CAMPUS SOS - EMERGENCY ALERT SENDER 🚨")
    print("="*60)
    print()

def print_buildings():
    """Print available buildings"""
    print("Available Buildings:")
    for i, building in enumerate(config.BUILDINGS, 1):
        print(f"  {i}. {building}")
    print()

def print_emergency_types():
    """Print emergency types"""
    print("Emergency Types:")
    for i, etype in enumerate(config.EMERGENCY_TYPES, 1):
        print(f"  {i}. {etype}")
    print()

def get_input(prompt, required=True):
    """Get user input with validation"""
    while True:
        value = input(prompt).strip()
        if value or not required:
            return value
        print("❌ This field is required. Please try again.")

def get_choice(prompt, options, required=True):
    """Get user choice from list"""
    while True:
        try:
            choice = input(prompt).strip()
            if not choice and not required:
                return None
            
            choice_num = int(choice)
            if 1 <= choice_num <= len(options):
                return options[choice_num - 1]
            else:
                print(f"❌ Please enter a number between 1 and {len(options)}")
        except ValueError:
            print("❌ Please enter a valid number")

def send_alert():
    """Interactive alert sending"""
    print_header()
    
    print("⚠️  WARNING: Use only for real emergencies!")
    print("    False alarms will be tracked and logged.\n")
    
    # Get user information
    print("📝 STEP 1: Your Information")
    print("-" * 60)
    user_name = get_input("Your Name: ")
    
    print("\n📍 STEP 2: Location")
    print("-" * 60)
    print_buildings()
    building = get_choice(f"Select Building (1-{len(config.BUILDINGS)}): ", config.BUILDINGS)
    room = get_input("Room Number (optional, press Enter to skip): ", required=False)
    
    print("\n🚨 STEP 3: Emergency Type")
    print("-" * 60)
    print_emergency_types()
    emergency_type = get_choice(f"Select Emergency Type (1-{len(config.EMERGENCY_TYPES)}): ", config.EMERGENCY_TYPES)
    
    print("\n💬 STEP 4: Emergency Message")
    print("-" * 60)
    print(f"Describe the emergency (max {config.MAX_MESSAGE_LENGTH} characters):")
    message = get_input("> ")
    
    if len(message) > config.MAX_MESSAGE_LENGTH:
        print(f"\n❌ Message too long! Maximum {config.MAX_MESSAGE_LENGTH} characters.")
        print(f"   Your message: {len(message)} characters")
        return False
    
    # Show summary
    print("\n" + "="*60)
    print("📋 ALERT SUMMARY")
    print("="*60)
    print(f"Name:      {user_name}")
    print(f"Building:  {building}")
    if room:
        print(f"Room:      {room}")
    print(f"Type:      {emergency_type}")
    print(f"Message:   {message}")
    print("="*60)
    
    # Confirm
    confirm = input("\n⚠️  Send this emergency alert? (yes/no): ").strip().lower()
    if confirm not in ['yes', 'y']:
        print("\n❌ Alert cancelled.")
        return False
    
    # Sanitize inputs
    user_name = utils.sanitize_input(user_name)
    room = utils.sanitize_input(room) if room else ""
    message = utils.sanitize_input(message)
    
    # Check rate limit
    db = AlertDatabase()
    if not db.check_rate_limit(utils.get_local_ip()):
        print(f"\n❌ RATE LIMIT EXCEEDED!")
        print(f"   You can only send {config.MAX_ALERTS_PER_MINUTE} alerts per minute.")
        print(f"   Please wait before sending another alert.")
        return False
    
    # Create and send alert
    print("\n📡 Sending alert...")
    
    try:
        # Create alert message
        alert_data = utils.create_alert_message(
            user_name, building, room, emergency_type, message
        )
        
        # Validate
        is_valid, error_msg = utils.validate_alert_data(alert_data)
        if not is_valid:
            print(f"\n❌ Validation failed: {error_msg}")
            return False
        
        # Save to database
        alert_id = db.save_alert(alert_data)
        print(f"✓ Alert saved to database (ID: {alert_id})")
        
        # Send UDP broadcast
        udp_success = utils.send_udp_broadcast(alert_data)
        if udp_success:
            print("✓ Alert broadcast via UDP")
        else:
            print("⚠️  UDP broadcast may have failed")
        
        # Success
        print("\n" + "="*60)
        print("✅ ALERT SENT SUCCESSFULLY!")
        print("="*60)
        print(f"\nAlert ID: {alert_id}")
        print(f"Timestamp: {alert_data['timestamp']}")
        print(f"IP Address: {alert_data['ip_address']}")
        print("\n🚨 Security personnel have been notified!")
        print("   Help is on the way.")
        print("\n" + "="*60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: Failed to send alert")
        print(f"   Details: {str(e)}")
        return False

def main():
    """Main function"""
    try:
        success = send_alert()
        
        if success:
            print("\n✅ Alert sent successfully!")
        else:
            print("\n❌ Alert not sent.")
        
        print("\nPress Enter to exit...")
        input()
        
    except KeyboardInterrupt:
        print("\n\n❌ Cancelled by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
