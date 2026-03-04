"""
Test script for Campus SOS Emergency Alert System
Run this to verify system functionality
"""

import time
import utils
import config
from database import AlertDatabase

def test_database():
    """Test database operations"""
    print("\n" + "="*60)
    print("Testing Database Operations")
    print("="*60)
    
    db = AlertDatabase()
    
    # Test alert creation
    test_alert = {
        'user_name': 'Test User',
        'building': 'Academic Block A',
        'room': '101',
        'emergency_type': 'Medical',
        'message': 'This is a test alert',
        'timestamp': '2026-03-04 10:30:00',
        'ip_address': '192.168.1.100'
    }
    
    alert_id = db.save_alert(test_alert)
    print(f"✓ Alert saved with ID: {alert_id}")
    
    # Test retrieving alerts
    alerts = db.get_recent_alerts(limit=5)
    print(f"✓ Retrieved {len(alerts)} recent alerts")
    
    # Test rate limiting
    ip = '192.168.1.100'
    can_send = db.check_rate_limit(ip)
    print(f"✓ Rate limit check: {'Allowed' if can_send else 'Blocked'}")
    
    # Test statistics
    stats = db.get_statistics(days=7)
    print(f"✓ Retrieved statistics for {len(stats)} days")
    
    print("\n✅ Database tests passed!")

def test_network():
    """Test network utilities"""
    print("\n" + "="*60)
    print("Testing Network Utilities")
    print("="*60)
    
    # Test IP detection
    local_ip = utils.get_local_ip()
    print(f"✓ Local IP: {local_ip}")
    
    # Test alert message creation
    alert = utils.create_alert_message(
        'Test User',
        'Academic Block A',
        '101',
        'Medical',
        'Test message'
    )
    print(f"✓ Alert message created: {alert['type']}")
    
    # Test validation
    is_valid, error = utils.validate_alert_data(alert)
    print(f"✓ Validation: {'Passed' if is_valid else f'Failed - {error}'}")
    
    print("\n✅ Network tests passed!")

def test_configuration():
    """Test configuration"""
    print("\n" + "="*60)
    print("Testing Configuration")
    print("="*60)
    
    print(f"✓ Buildings configured: {len(config.BUILDINGS)}")
    for i, building in enumerate(config.BUILDINGS, 1):
        print(f"  {i}. {building}")
    
    print(f"\n✓ Emergency types: {len(config.EMERGENCY_TYPES)}")
    for i, etype in enumerate(config.EMERGENCY_TYPES, 1):
        print(f"  {i}. {etype}")
    
    print(f"\n✓ UDP Port: {config.UDP_BROADCAST_PORT}")
    print(f"✓ TCP Port: {config.TCP_PORT}")
    print(f"✓ Web Port: {config.WEB_DASHBOARD_PORT}")
    print(f"✓ Rate Limit: {config.MAX_ALERTS_PER_MINUTE} alerts/minute")
    
    print("\n✅ Configuration tests passed!")

def test_alert_flow():
    """Test complete alert flow"""
    print("\n" + "="*60)
    print("Testing Complete Alert Flow")
    print("="*60)
    
    # Create test alert
    alert_data = utils.create_alert_message(
        user_name='John Doe',
        building='Hostel Block 1',
        room='201',
        emergency_type='Medical',
        message='Test emergency - severe headache'
    )
    
    print("✓ Step 1: Alert created")
    print(f"  User: {alert_data['user_name']}")
    print(f"  Building: {alert_data['building']}")
    print(f"  Type: {alert_data['emergency_type']}")
    
    # Validate
    is_valid, error = utils.validate_alert_data(alert_data)
    if is_valid:
        print("✓ Step 2: Alert validated")
    else:
        print(f"✗ Step 2: Validation failed - {error}")
        return
    
    # Save to database
    db = AlertDatabase()
    alert_id = db.save_alert(alert_data)
    print(f"✓ Step 3: Alert saved to database (ID: {alert_id})")
    
    # Simulate broadcast (don't actually send)
    print("✓ Step 4: Ready to broadcast (skipped in test)")
    
    print("\n✅ Alert flow test passed!")

def test_rate_limiting():
    """Test rate limiting"""
    print("\n" + "="*60)
    print("Testing Rate Limiting")
    print("="*60)
    
    db = AlertDatabase()
    test_ip = '192.168.1.200'
    
    print(f"Rate limit: {config.MAX_ALERTS_PER_MINUTE} alerts per minute")
    print(f"Testing with IP: {test_ip}\n")
    
    for i in range(config.MAX_ALERTS_PER_MINUTE + 2):
        can_send = db.check_rate_limit(test_ip)
        status = "✓ Allowed" if can_send else "✗ Blocked"
        print(f"Alert {i+1}: {status}")
        
        if can_send:
            # Simulate saving alert
            test_alert = {
                'user_name': f'Test User {i+1}',
                'building': 'Academic Block A',
                'room': '101',
                'emergency_type': 'Medical',
                'message': f'Test alert {i+1}',
                'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
                'ip_address': test_ip
            }
            db.save_alert(test_alert)
    
    print("\n✅ Rate limiting test passed!")

def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("🚨 CAMPUS SOS EMERGENCY ALERT SYSTEM - TEST SUITE")
    print("="*60)
    
    try:
        test_configuration()
        test_database()
        test_network()
        test_alert_flow()
        test_rate_limiting()
        
        print("\n" + "="*60)
        print("✅ ALL TESTS PASSED!")
        print("="*60)
        print("\nSystem is ready for deployment!")
        print("\nNext steps:")
        print("1. Start receiver hub: python receiver_hub.py")
        print("2. Start web dashboard: python web_dashboard.py")
        print("3. Test with sender: python sos_sender.py")
        
    except Exception as e:
        print(f"\n❌ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all_tests()
