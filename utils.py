"""
Utility functions for Campus SOS Emergency Alert System
"""

import json
import socket
import logging
import os
from datetime import datetime
from typing import Dict, Optional
import config

# Setup logging
os.makedirs('logs', exist_ok=True)
logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(config.LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def get_local_ip() -> str:
    """Get local IP address"""
    try:
        # Create a socket to determine local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except Exception as e:
        logger.error(f"Error getting local IP: {e}")
        return "127.0.0.1"

def validate_alert_data(data: Dict) -> tuple[bool, Optional[str]]:
    """Validate alert data"""
    required_fields = ['user_name', 'building', 'emergency_type', 'message']
    
    # Check required fields
    for field in required_fields:
        if field not in data or not data[field]:
            return False, f"Missing required field: {field}"
    
    # Validate building
    if config.REQUIRE_BUILDING_VERIFICATION:
        if data['building'] not in config.BUILDINGS:
            return False, f"Invalid building: {data['building']}"
    
    # Validate emergency type
    if data['emergency_type'] not in config.EMERGENCY_TYPES:
        return False, f"Invalid emergency type: {data['emergency_type']}"
    
    # Validate message length
    if len(data['message']) > config.MAX_MESSAGE_LENGTH:
        return False, f"Message too long (max {config.MAX_MESSAGE_LENGTH} characters)"
    
    # Validate user name
    if len(data['user_name']) < 2:
        return False, "User name too short"
    
    return True, None

def create_alert_message(user_name: str, building: str, room: str, 
                        emergency_type: str, message: str) -> Dict:
    """Create formatted alert message"""
    return {
        'type': 'SOS',
        'user_name': user_name,
        'building': building,
        'room': room,
        'emergency_type': emergency_type,
        'message': message,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'ip_address': get_local_ip()
    }

def send_udp_broadcast(message: Dict) -> bool:
    """Send UDP broadcast message"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        
        message_json = json.dumps(message).encode('utf-8')
        sock.sendto(message_json, (config.BROADCAST_IP, config.UDP_BROADCAST_PORT))
        sock.close()
        
        logger.info(f"UDP broadcast sent: {message['emergency_type']} from {message['user_name']}")
        return True
    except Exception as e:
        logger.error(f"Error sending UDP broadcast: {e}")
        return False

def send_tcp_message(message: Dict, host: str) -> bool:
    """Send TCP message to specific host"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(config.TCP_TIMEOUT)
        sock.connect((host, config.TCP_PORT))
        
        message_json = json.dumps(message).encode('utf-8')
        sock.sendall(message_json)
        
        # Wait for acknowledgment
        ack = sock.recv(1024).decode('utf-8')
        sock.close()
        
        logger.info(f"TCP message sent to {host}: {ack}")
        return True
    except Exception as e:
        logger.error(f"Error sending TCP message to {host}: {e}")
        return False

def play_alarm_sound():
    """Play alarm sound"""
    if not config.SOUND_ALARM:
        return
    
    try:
        # Try to use winsound on Windows
        import winsound
        frequency = 2500  # Hz
        duration = config.ALARM_DURATION * 1000  # milliseconds
        winsound.Beep(frequency, duration)
        logger.info("Alarm sound played")
    except ImportError:
        # Fallback for non-Windows systems
        try:
            import os
            # Use system beep
            for _ in range(3):
                print('\a')  # Bell character
            logger.info("System beep played")
        except Exception as e:
            logger.warning(f"Could not play alarm sound: {e}")

def format_timestamp(timestamp_str: str) -> str:
    """Format timestamp for display"""
    try:
        dt = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
        return dt.strftime('%I:%M:%S %p')
    except:
        return timestamp_str

def get_time_ago(timestamp_str: str) -> str:
    """Get human-readable time ago"""
    try:
        dt = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
        diff = datetime.now() - dt
        
        seconds = diff.total_seconds()
        
        if seconds < 60:
            return f"{int(seconds)}s ago"
        elif seconds < 3600:
            return f"{int(seconds / 60)}m ago"
        elif seconds < 86400:
            return f"{int(seconds / 3600)}h ago"
        else:
            return f"{int(seconds / 86400)}d ago"
    except:
        return "Unknown"

def sanitize_input(text: str) -> str:
    """Sanitize user input"""
    # Remove potentially dangerous characters
    dangerous_chars = ['<', '>', '"', "'", '&', ';', '|']
    for char in dangerous_chars:
        text = text.replace(char, '')
    return text.strip()

def get_network_interfaces() -> list:
    """Get all network interfaces"""
    interfaces = []
    try:
        import netifaces
        for interface in netifaces.interfaces():
            addrs = netifaces.ifaddresses(interface)
            if netifaces.AF_INET in addrs:
                for addr in addrs[netifaces.AF_INET]:
                    interfaces.append({
                        'interface': interface,
                        'ip': addr['addr'],
                        'netmask': addr.get('netmask', '')
                    })
    except ImportError:
        logger.warning("netifaces not installed, using basic network detection")
        interfaces.append({
            'interface': 'default',
            'ip': get_local_ip(),
            'netmask': '255.255.255.0'
        })
    
    return interfaces

def check_port_available(port: int) -> bool:
    """Check if port is available"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        return result != 0
    except:
        return False
