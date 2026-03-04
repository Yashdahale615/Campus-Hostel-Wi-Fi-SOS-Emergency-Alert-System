"""
Database operations for Campus SOS Emergency Alert System
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional
import config

class AlertDatabase:
    def __init__(self, db_path: str = config.DATABASE_PATH):
        """Initialize database connection"""
        # Create logs directory if it doesn't exist
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Create tables if they don't exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Alerts table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_name TEXT NOT NULL,
                building TEXT NOT NULL,
                room TEXT,
                emergency_type TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                ip_address TEXT,
                status TEXT DEFAULT 'active',
                resolved_at TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Rate limiting table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS rate_limits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ip_address TEXT NOT NULL,
                alert_count INTEGER DEFAULT 1,
                window_start TEXT NOT NULL,
                last_alert TEXT NOT NULL
            )
        ''')
        
        # Statistics table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS statistics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                total_alerts INTEGER DEFAULT 0,
                medical_alerts INTEGER DEFAULT 0,
                fire_alerts INTEGER DEFAULT 0,
                security_alerts INTEGER DEFAULT 0,
                accident_alerts INTEGER DEFAULT 0,
                other_alerts INTEGER DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_alert(self, alert_data: Dict) -> int:
        """Save alert to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO alerts (user_name, building, room, emergency_type, 
                              message, timestamp, ip_address, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, 'active')
        ''', (
            alert_data.get('user_name'),
            alert_data.get('building'),
            alert_data.get('room', ''),
            alert_data.get('emergency_type'),
            alert_data.get('message'),
            alert_data.get('timestamp'),
            alert_data.get('ip_address')
        ))
        
        alert_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        # Update statistics
        self.update_statistics(alert_data.get('emergency_type'))
        
        return alert_id
    
    def get_recent_alerts(self, limit: int = 50) -> List[Dict]:
        """Get recent alerts"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM alerts 
            ORDER BY created_at DESC 
            LIMIT ?
        ''', (limit,))
        
        alerts = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return alerts
    
    def get_active_alerts(self) -> List[Dict]:
        """Get all active alerts"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM alerts 
            WHERE status = 'active'
            ORDER BY created_at DESC
        ''')
        
        alerts = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return alerts
    
    def resolve_alert(self, alert_id: int):
        """Mark alert as resolved"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE alerts 
            SET status = 'resolved', resolved_at = ?
            WHERE id = ?
        ''', (datetime.now().isoformat(), alert_id))
        
        conn.commit()
        conn.close()
    
    def check_rate_limit(self, ip_address: str) -> bool:
        """Check if IP has exceeded rate limit"""
        if not config.ENABLE_RATE_LIMITING:
            return True
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get current window
        window_start = datetime.now().timestamp() - config.RATE_LIMIT_WINDOW
        
        cursor.execute('''
            SELECT alert_count FROM rate_limits
            WHERE ip_address = ? AND window_start > ?
        ''', (ip_address, datetime.fromtimestamp(window_start).isoformat()))
        
        result = cursor.fetchone()
        
        if result and result[0] >= config.MAX_ALERTS_PER_MINUTE:
            conn.close()
            return False
        
        # Update or insert rate limit record
        if result:
            cursor.execute('''
                UPDATE rate_limits
                SET alert_count = alert_count + 1, last_alert = ?
                WHERE ip_address = ? AND window_start > ?
            ''', (datetime.now().isoformat(), ip_address, 
                  datetime.fromtimestamp(window_start).isoformat()))
        else:
            # Clean old records
            cursor.execute('''
                DELETE FROM rate_limits
                WHERE ip_address = ? AND window_start <= ?
            ''', (ip_address, datetime.fromtimestamp(window_start).isoformat()))
            
            # Insert new record
            cursor.execute('''
                INSERT INTO rate_limits (ip_address, alert_count, window_start, last_alert)
                VALUES (?, 1, ?, ?)
            ''', (ip_address, datetime.now().isoformat(), datetime.now().isoformat()))
        
        conn.commit()
        conn.close()
        
        return True
    
    def update_statistics(self, emergency_type: str):
        """Update daily statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        today = datetime.now().date().isoformat()
        
        # Check if today's record exists
        cursor.execute('SELECT id FROM statistics WHERE date = ?', (today,))
        result = cursor.fetchone()
        
        if result:
            # Update existing record
            column_map = {
                'Medical': 'medical_alerts',
                'Fire': 'fire_alerts',
                'Security': 'security_alerts',
                'Accident': 'accident_alerts',
                'Other': 'other_alerts'
            }
            
            column = column_map.get(emergency_type, 'other_alerts')
            
            cursor.execute(f'''
                UPDATE statistics
                SET total_alerts = total_alerts + 1,
                    {column} = {column} + 1
                WHERE date = ?
            ''', (today,))
        else:
            # Create new record
            cursor.execute('''
                INSERT INTO statistics (date, total_alerts, medical_alerts, 
                                      fire_alerts, security_alerts, accident_alerts, other_alerts)
                VALUES (?, 1, ?, ?, ?, ?, ?)
            ''', (today, 
                  1 if emergency_type == 'Medical' else 0,
                  1 if emergency_type == 'Fire' else 0,
                  1 if emergency_type == 'Security' else 0,
                  1 if emergency_type == 'Accident' else 0,
                  1 if emergency_type == 'Other' else 0))
        
        conn.commit()
        conn.close()
    
    def get_statistics(self, days: int = 7) -> List[Dict]:
        """Get statistics for last N days"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM statistics
            ORDER BY date DESC
            LIMIT ?
        ''', (days,))
        
        stats = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return stats
    
    def get_building_stats(self) -> Dict:
        """Get alert count by building"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT building, COUNT(*) as count
            FROM alerts
            GROUP BY building
            ORDER BY count DESC
        ''')
        
        stats = {row[0]: row[1] for row in cursor.fetchall()}
        conn.close()
        
        return stats
