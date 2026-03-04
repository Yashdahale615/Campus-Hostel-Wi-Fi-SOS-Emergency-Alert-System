"""
Configuration file for Campus SOS Emergency Alert System
"""

# Network Configuration
UDP_BROADCAST_PORT = 5555
TCP_PORT = 5556
WEB_DASHBOARD_PORT = 8080
BROADCAST_IP = '255.255.255.255'  # Broadcast to all devices on LAN

# College Buildings Configuration
BUILDINGS = [
    "Academic Block A",
    "Academic Block B",
    "Hostel Block 1",
    "Hostel Block 2",
    "Administrative Block"
]

# Emergency Types
EMERGENCY_TYPES = [
    "Medical",
    "Fire",
    "Security",
    "Accident",
    "Other"
]

# Rate Limiting Configuration
MAX_ALERTS_PER_MINUTE = 3
RATE_LIMIT_WINDOW = 60  # seconds

# Alert Configuration
ALERT_TIMEOUT = 300  # 5 minutes - how long to show alert as "active"
MAX_MESSAGE_LENGTH = 500
SOUND_ALARM = True
AUTO_SAVE_LOGS = True

# Database Configuration
DATABASE_PATH = 'logs/alerts.db'

# UI Configuration
ALERT_COLORS = {
    "Medical": "#ff4757",      # Red
    "Fire": "#ff6348",         # Orange-Red
    "Security": "#ffa502",     # Orange
    "Accident": "#ff7f50",     # Coral
    "Other": "#747d8c"         # Gray
}

# Sound Configuration
ALARM_SOUND_FILE = "alarm.wav"  # Optional: path to alarm sound file
ALARM_DURATION = 3  # seconds

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FILE = "logs/system.log"

# Security Configuration
ENABLE_RATE_LIMITING = True
LOG_IP_ADDRESSES = True
REQUIRE_BUILDING_VERIFICATION = True

# Network Timeouts
UDP_TIMEOUT = 5  # seconds
TCP_TIMEOUT = 10  # seconds
CONNECTION_RETRY = 3

# Display Configuration
MAX_ALERTS_DISPLAY = 50  # Maximum alerts to show in dashboard
REFRESH_INTERVAL = 1000  # milliseconds - dashboard refresh rate
