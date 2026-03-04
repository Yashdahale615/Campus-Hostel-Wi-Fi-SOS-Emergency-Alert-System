# 🚨 Campus Wi-Fi SOS Emergency Alert System

## 📋 Overview

A real-time emergency alert system designed for college campuses with multiple buildings. Works on local Wi-Fi (LAN) without requiring internet connectivity, ensuring help arrives fast during emergencies.

## 🎯 Problem Statement

In campus/hostel emergencies:
- Internet may be down
- Phone calls may fail
- Need immediate help from nearby people
- Traditional emergency systems require internet/cellular

## 💡 Solution

**Local Wi-Fi Emergency Broadcasting System**
- Uses UDP broadcast for instant alerts
- TCP for reliable message delivery
- Works on LAN without internet
- Multi-building support (5 buildings)
- Real-time alert dashboard

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│                  Campus Network                      │
│                    (Local LAN)                       │
├─────────────────────────────────────────────────────┤
│                                                       │
│  Building 1    Building 2    Building 3              │
│  ┌────────┐   ┌────────┐   ┌────────┐              │
│  │Receiver│   │Receiver│   │Receiver│              │
│  │  Hub   │   │  Hub   │   │  Hub   │              │
│  └────────┘   └────────┘   └────────┘              │
│      ▲            ▲            ▲                     │
│      │            │            │                     │
│  ┌───┴────────────┴────────────┴───┐               │
│  │     UDP Broadcast (Port 5555)    │               │
│  │     TCP Messages (Port 5556)     │               │
│  └───┬────────────┬────────────┬───┘               │
│      │            │            │                     │
│  ┌───▼───┐   ┌───▼───┐   ┌───▼───┐                │
│  │Sender │   │Sender │   │Sender │                │
│  │(User) │   │(User) │   │(User) │                │
│  └───────┘   └───────┘   └───────┘                │
│                                                       │
│  Building 4              Building 5                  │
│  ┌────────┐             ┌────────┐                  │
│  │Receiver│             │Receiver│                  │
│  └────────┘             └────────┘                  │
└─────────────────────────────────────────────────────┘
```

## ✨ Features

### Core Features
- ✅ **UDP Broadcast**: Instant alert propagation
- ✅ **TCP Fallback**: Reliable message delivery
- ✅ **Multi-Building Support**: 5 buildings configured
- ✅ **Real-time Dashboard**: Web-based alert monitoring
- ✅ **Alert Logging**: SQLite database storage
- ✅ **Sound Alarm**: Audio notification on alerts
- ✅ **Rate Limiting**: Spam prevention (max 3 alerts/min)
- ✅ **User Authentication**: Name + Building identification
- ✅ **Emergency Types**: Medical, Fire, Security, Other
- ✅ **Location Tracking**: Building + Room number
- ✅ **Timestamp**: Precise alert timing

### Security Features
- ✅ Rate limiting to prevent spam
- ✅ IP tracking and logging
- ✅ Message validation
- ✅ Building verification
- ✅ Alert history for accountability

## 🚀 Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run the receiver/hub (on admin/security computer)
python receiver_hub.py

# Run the sender (on any student device)
python sos_sender.py
```

### Web Dashboard

```bash
# Start web dashboard
python web_dashboard.py

# Access at: http://localhost:8080
```

## 📁 Project Structure

```
campus-sos-system/
├── sos_sender.py           # SOS sender application (students)
├── receiver_hub.py         # Alert receiver hub (security/admin)
├── web_dashboard.py        # Web-based monitoring dashboard
├── config.py               # Configuration (buildings, ports, etc.)
├── database.py             # Database models and operations
├── utils.py                # Utility functions
├── requirements.txt        # Python dependencies
├── templates/
│   ├── dashboard.html      # Main dashboard UI
│   └── sender.html         # Web-based sender UI
├── static/
│   ├── style.css          # Dashboard styling
│   └── script.js          # Dashboard JavaScript
├── logs/
│   └── alerts.db          # SQLite database
└── README.md              # This file
```

## 🎓 College Configuration

**5 Buildings Configured:**
1. Academic Block A
2. Academic Block B
3. Hostel Block 1
4. Hostel Block 2
5. Administrative Block

## 🔧 Technical Details

### Protocols Used
- **UDP Broadcast (Port 5555)**: Fast, connectionless alert broadcasting
- **TCP (Port 5556)**: Reliable message delivery with acknowledgment
- **HTTP (Port 8080)**: Web dashboard

### Message Format
```json
{
    "type": "SOS",
    "user_name": "John Doe",
    "building": "Hostel Block 1",
    "room": "201",
    "emergency_type": "Medical",
    "message": "Need immediate medical help",
    "timestamp": "2026-03-04 10:30:45",
    "ip_address": "192.168.1.100"
}
```

### Rate Limiting
- Maximum 3 alerts per minute per user
- Prevents spam and false alarms
- Configurable in config.py

## 🎯 Use Cases

1. **Medical Emergency**: Student needs immediate medical attention
2. **Fire Alert**: Fire detected in building
3. **Security Threat**: Suspicious activity or danger
4. **General Help**: Any other emergency situation

## 📊 Interview Topics Covered

### Networking Concepts
- UDP vs TCP protocols
- Broadcast vs Unicast
- Socket programming
- Port management
- Network reliability

### System Design
- Client-server architecture
- Multi-building scalability
- Real-time communication
- Database design
- Web dashboard integration

### Security
- Rate limiting
- Input validation
- IP tracking
- Spam prevention
- Authentication basics

### Software Engineering
- Modular design
- Error handling
- Logging and monitoring
- Configuration management
- Testing strategies

## 🔒 Security Considerations

1. **Rate Limiting**: Prevents spam attacks
2. **IP Logging**: Tracks all alert sources
3. **Message Validation**: Ensures data integrity
4. **Building Verification**: Validates building names
5. **Alert History**: Maintains accountability

## 🚀 Deployment Guide

### For Security Office (Receiver Hub)
```bash
# Run on a dedicated computer in security office
python receiver_hub.py

# Or run web dashboard for better monitoring
python web_dashboard.py
```

### For Students (Sender)
```bash
# Option 1: Desktop application
python sos_sender.py

# Option 2: Web interface
# Access: http://<hub-ip>:8080/sender
```

## 📈 Future Enhancements

- [ ] Mobile app (Android/iOS)
- [ ] GPS location integration
- [ ] Image/video attachment
- [ ] Multi-language support
- [ ] Integration with campus security cameras
- [ ] SMS gateway backup
- [ ] Voice call integration
- [ ] Analytics dashboard
- [ ] Alert priority levels
- [ ] Automatic emergency service notification

## 🧪 Testing

```bash
# Test sender
python test_sender.py

# Test receiver
python test_receiver.py

# Load testing
python load_test.py
```

## 📞 Support

For issues or questions:
- Check logs in `logs/` directory
- Review configuration in `config.py`
- Ensure all devices are on same LAN
- Verify firewall allows UDP/TCP ports

## 📄 License

MIT License - Free for educational use

---

**Built for campus safety. Works without internet. Saves lives.** 🚨
