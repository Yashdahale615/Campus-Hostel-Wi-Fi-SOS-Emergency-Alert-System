"""
Web Dashboard for Campus Emergency Alert System
Access via browser for monitoring alerts
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import socket
import threading
import json
from datetime import datetime
import config
import utils
from database import AlertDatabase

app = Flask(__name__)
CORS(app)

# Database
db = AlertDatabase()

# Store active alerts in memory
active_alerts = []
alerts_lock = threading.Lock()

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/sender')
def sender():
    """Web-based sender page"""
    return render_template('sender.html', 
                         buildings=config.BUILDINGS,
                         emergency_types=config.EMERGENCY_TYPES)

@app.route('/api/alerts')
def get_alerts():
    """Get all active alerts"""
    with alerts_lock:
        return jsonify({
            'success': True,
            'alerts': active_alerts,
            'count': len(active_alerts)
        })

@app.route('/api/alerts/recent')
def get_recent_alerts():
    """Get recent alerts from database"""
    try:
        alerts = db.get_recent_alerts(limit=50)
        return jsonify({
            'success': True,
            'alerts': alerts
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/alerts/resolve/<int:alert_id>', methods=['POST'])
def resolve_alert(alert_id):
    """Mark alert as resolved"""
    try:
        db.resolve_alert(alert_id)
        
        # Remove from active alerts
        with alerts_lock:
            active_alerts[:] = [a for a in active_alerts if a.get('id') != alert_id]
        
        return jsonify({
            'success': True,
            'message': 'Alert resolved'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/send-alert', methods=['POST'])
def send_alert():
    """Send alert via web interface"""
    try:
        data = request.json
        
        # Validate data
        is_valid, error_msg = utils.validate_alert_data(data)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': error_msg
            }), 400
        
        # Check rate limit
        ip_address = request.remote_addr
        if not db.check_rate_limit(ip_address):
            return jsonify({
                'success': False,
                'error': f'Rate limit exceeded. Maximum {config.MAX_ALERTS_PER_MINUTE} alerts per minute.'
            }), 429
        
        # Create alert message
        alert_data = utils.create_alert_message(
            data['user_name'],
            data['building'],
            data.get('room', ''),
            data['emergency_type'],
            data['message']
        )
        
        # Save to database
        alert_id = db.save_alert(alert_data)
        alert_data['id'] = alert_id
        
        # Send UDP broadcast
        utils.send_udp_broadcast(alert_data)
        
        # Add to active alerts
        with alerts_lock:
            active_alerts.insert(0, alert_data)
        
        return jsonify({
            'success': True,
            'alert_id': alert_id,
            'message': 'Alert sent successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/statistics')
def get_statistics():
    """Get alert statistics"""
    try:
        stats = db.get_statistics(days=7)
        building_stats = db.get_building_stats()
        
        return jsonify({
            'success': True,
            'daily_stats': stats,
            'building_stats': building_stats
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/system-info')
def get_system_info():
    """Get system information"""
    return jsonify({
        'success': True,
        'info': {
            'ip_address': utils.get_local_ip(),
            'udp_port': config.UDP_BROADCAST_PORT,
            'tcp_port': config.TCP_PORT,
            'buildings': config.BUILDINGS,
            'emergency_types': config.EMERGENCY_TYPES,
            'rate_limit': config.MAX_ALERTS_PER_MINUTE
        }
    })

def udp_listener():
    """Listen for UDP broadcast messages"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind(('', config.UDP_BROADCAST_PORT))
        sock.settimeout(1.0)
        
        print(f"UDP listener started on port {config.UDP_BROADCAST_PORT}")
        
        while True:
            try:
                data, addr = sock.recvfrom(4096)
                alert_data = json.loads(data.decode('utf-8'))
                
                # Save to database
                alert_id = db.save_alert(alert_data)
                alert_data['id'] = alert_id
                
                # Add to active alerts
                with alerts_lock:
                    # Check if alert already exists
                    if not any(a.get('timestamp') == alert_data['timestamp'] and 
                             a.get('user_name') == alert_data['user_name'] 
                             for a in active_alerts):
                        active_alerts.insert(0, alert_data)
                        
                        # Keep only recent alerts
                        if len(active_alerts) > config.MAX_ALERTS_DISPLAY:
                            active_alerts.pop()
                
                print(f"Alert received from {addr[0]}: {alert_data['emergency_type']}")
                
            except socket.timeout:
                continue
            except Exception as e:
                print(f"UDP listener error: {e}")
        
    except Exception as e:
        print(f"Failed to start UDP listener: {e}")

def start_background_listeners():
    """Start background listeners"""
    udp_thread = threading.Thread(target=udp_listener, daemon=True)
    udp_thread.start()

if __name__ == '__main__':
    print("=" * 60)
    print("🚨 Campus SOS Emergency Alert System - Web Dashboard")
    print("=" * 60)
    print(f"Dashboard URL: http://{utils.get_local_ip()}:{config.WEB_DASHBOARD_PORT}")
    print(f"Sender URL: http://{utils.get_local_ip()}:{config.WEB_DASHBOARD_PORT}/sender")
    print(f"UDP Port: {config.UDP_BROADCAST_PORT}")
    print(f"TCP Port: {config.TCP_PORT}")
    print("=" * 60)
    
    # Start background listeners
    start_background_listeners()
    
    # Run Flask app
    app.run(
        host='0.0.0.0',
        port=config.WEB_DASHBOARD_PORT,
        debug=False,
        threaded=True
    )
