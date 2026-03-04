"""
Receiver Hub Application - Campus Emergency Alert System
Run this on security/admin computers to receive emergency alerts
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import socket
import threading
import json
from datetime import datetime
import config
import utils
from database import AlertDatabase

class ReceiverHubApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚨 Campus SOS - Receiver Hub")
        self.root.geometry("1000x700")
        
        # Set colors
        self.root.configure(bg='#1e272e')
        
        # Database
        self.db = AlertDatabase()
        
        # Running flag
        self.running = True
        
        # Alert list
        self.alerts = []
        
        self.create_ui()
        self.start_listeners()
        
        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def create_ui(self):
        """Create user interface"""
        # Header
        header_frame = tk.Frame(self.root, bg='#e74c3c', height=70)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="🚨 EMERGENCY ALERT RECEIVER HUB",
            font=('Arial', 18, 'bold'),
            bg='#e74c3c',
            fg='white'
        )
        title_label.pack(side='left', padx=20, pady=15)
        
        # Status indicator
        self.status_label = tk.Label(
            header_frame,
            text="● LISTENING",
            font=('Arial', 12, 'bold'),
            bg='#e74c3c',
            fg='#2ecc71'
        )
        self.status_label.pack(side='right', padx=20)
        
        # Info bar
        info_frame = tk.Frame(self.root, bg='#34495e', height=50)
        info_frame.pack(fill='x')
        info_frame.pack_propagate(False)
        
        self.ip_label = tk.Label(
            info_frame,
            text=f"IP: {utils.get_local_ip()}",
            font=('Arial', 10),
            bg='#34495e',
            fg='white'
        )
        self.ip_label.pack(side='left', padx=20, pady=10)
        
        self.port_label = tk.Label(
            info_frame,
            text=f"UDP Port: {config.UDP_BROADCAST_PORT} | TCP Port: {config.TCP_PORT}",
            font=('Arial', 10),
            bg='#34495e',
            fg='white'
        )
        self.port_label.pack(side='left', padx=20)
        
        self.alert_count_label = tk.Label(
            info_frame,
            text="Alerts: 0",
            font=('Arial', 10, 'bold'),
            bg='#34495e',
            fg='#f39c12'
        )
        self.alert_count_label.pack(side='right', padx=20)
        
        # Main content area
        content_frame = tk.Frame(self.root, bg='#2c3e50')
        content_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Alerts list
        alerts_label = tk.Label(
            content_frame,
            text="ACTIVE ALERTS",
            font=('Arial', 14, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        alerts_label.pack(anchor='w', pady=(5, 10))
        
        # Scrollable frame for alerts
        self.alerts_canvas = tk.Canvas(content_frame, bg='#2c3e50', highlightthickness=0)
        scrollbar = ttk.Scrollbar(content_frame, orient='vertical', command=self.alerts_canvas.yview)
        self.alerts_frame = tk.Frame(self.alerts_canvas, bg='#2c3e50')
        
        self.alerts_frame.bind(
            '<Configure>',
            lambda e: self.alerts_canvas.configure(scrollregion=self.alerts_canvas.bbox('all'))
        )
        
        self.alerts_canvas.create_window((0, 0), window=self.alerts_frame, anchor='nw')
        self.alerts_canvas.configure(yscrollcommand=scrollbar.set)
        
        self.alerts_canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Log area
        log_frame = tk.Frame(self.root, bg='#1e272e')
        log_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        log_label = tk.Label(
            log_frame,
            text="SYSTEM LOG",
            font=('Arial', 10, 'bold'),
            bg='#1e272e',
            fg='white'
        )
        log_label.pack(anchor='w', pady=(5, 5))
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            height=6,
            font=('Consolas', 9),
            bg='#0f1419',
            fg='#00ff00',
            insertbackground='white',
            state='disabled'
        )
        self.log_text.pack(fill='x')
    
    def log_message(self, message):
        """Add message to log"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        self.log_text.config(state='normal')
        self.log_text.insert('end', f"[{timestamp}] {message}\n")
        self.log_text.see('end')
        self.log_text.config(state='disabled')
    
    def add_alert_card(self, alert_data):
        """Add alert card to UI"""
        # Create alert card
        card = tk.Frame(
            self.alerts_frame,
            bg=config.ALERT_COLORS.get(alert_data['emergency_type'], '#747d8c'),
            relief='raised',
            bd=2
        )
        card.pack(fill='x', pady=5, padx=5)
        
        # Header
        header_frame = tk.Frame(card, bg=config.ALERT_COLORS.get(alert_data['emergency_type'], '#747d8c'))
        header_frame.pack(fill='x', padx=15, pady=(10, 5))
        
        emergency_label = tk.Label(
            header_frame,
            text=f"🚨 {alert_data['emergency_type'].upper()} EMERGENCY",
            font=('Arial', 14, 'bold'),
            bg=config.ALERT_COLORS.get(alert_data['emergency_type'], '#747d8c'),
            fg='white'
        )
        emergency_label.pack(side='left')
        
        time_label = tk.Label(
            header_frame,
            text=utils.format_timestamp(alert_data['timestamp']),
            font=('Arial', 10),
            bg=config.ALERT_COLORS.get(alert_data['emergency_type'], '#747d8c'),
            fg='white'
        )
        time_label.pack(side='right')
        
        # Details
        details_frame = tk.Frame(card, bg='white')
        details_frame.pack(fill='both', expand=True, padx=15, pady=10)
        
        # User info
        user_text = f"👤 {alert_data['user_name']}"
        tk.Label(
            details_frame,
            text=user_text,
            font=('Arial', 11, 'bold'),
            bg='white',
            fg='#2c3e50',
            anchor='w'
        ).pack(fill='x', pady=2)
        
        # Location
        location_text = f"📍 {alert_data['building']}"
        if alert_data.get('room'):
            location_text += f" - Room {alert_data['room']}"
        
        tk.Label(
            details_frame,
            text=location_text,
            font=('Arial', 10),
            bg='white',
            fg='#34495e',
            anchor='w'
        ).pack(fill='x', pady=2)
        
        # IP Address
        tk.Label(
            details_frame,
            text=f"🌐 IP: {alert_data.get('ip_address', 'Unknown')}",
            font=('Arial', 9),
            bg='white',
            fg='#7f8c8d',
            anchor='w'
        ).pack(fill='x', pady=2)
        
        # Message
        tk.Label(
            details_frame,
            text="Message:",
            font=('Arial', 10, 'bold'),
            bg='white',
            fg='#2c3e50',
            anchor='w'
        ).pack(fill='x', pady=(10, 2))
        
        message_label = tk.Label(
            details_frame,
            text=alert_data['message'],
            font=('Arial', 10),
            bg='#ecf0f1',
            fg='#2c3e50',
            anchor='w',
            justify='left',
            wraplength=850,
            padx=10,
            pady=10
        )
        message_label.pack(fill='x', pady=2)
        
        # Store card reference
        self.alerts.append({'data': alert_data, 'card': card})
        
        # Update count
        self.alert_count_label.config(text=f"Alerts: {len(self.alerts)}")
    
    def start_listeners(self):
        """Start UDP and TCP listeners"""
        # Start UDP listener
        udp_thread = threading.Thread(target=self.udp_listener, daemon=True)
        udp_thread.start()
        
        # Start TCP listener
        tcp_thread = threading.Thread(target=self.tcp_listener, daemon=True)
        tcp_thread.start()
        
        self.log_message("Listeners started successfully")
        self.log_message(f"Listening on UDP port {config.UDP_BROADCAST_PORT}")
        self.log_message(f"Listening on TCP port {config.TCP_PORT}")
    
    def udp_listener(self):
        """Listen for UDP broadcast messages"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            sock.bind(('', config.UDP_BROADCAST_PORT))
            sock.settimeout(1.0)
            
            self.log_message("UDP listener ready")
            
            while self.running:
                try:
                    data, addr = sock.recvfrom(4096)
                    alert_data = json.loads(data.decode('utf-8'))
                    
                    self.log_message(f"UDP alert received from {addr[0]}")
                    self.process_alert(alert_data)
                    
                except socket.timeout:
                    continue
                except Exception as e:
                    self.log_message(f"UDP error: {str(e)}")
            
            sock.close()
        except Exception as e:
            self.log_message(f"UDP listener error: {str(e)}")
    
    def tcp_listener(self):
        """Listen for TCP messages"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            sock.bind(('', config.TCP_PORT))
            sock.listen(5)
            sock.settimeout(1.0)
            
            self.log_message("TCP listener ready")
            
            while self.running:
                try:
                    client_sock, addr = sock.accept()
                    threading.Thread(
                        target=self.handle_tcp_client,
                        args=(client_sock, addr),
                        daemon=True
                    ).start()
                except socket.timeout:
                    continue
                except Exception as e:
                    self.log_message(f"TCP error: {str(e)}")
            
            sock.close()
        except Exception as e:
            self.log_message(f"TCP listener error: {str(e)}")
    
    def handle_tcp_client(self, client_sock, addr):
        """Handle TCP client connection"""
        try:
            data = client_sock.recv(4096)
            alert_data = json.loads(data.decode('utf-8'))
            
            self.log_message(f"TCP alert received from {addr[0]}")
            self.process_alert(alert_data)
            
            # Send acknowledgment
            client_sock.sendall(b"ACK")
            
        except Exception as e:
            self.log_message(f"TCP client error: {str(e)}")
        finally:
            client_sock.close()
    
    def process_alert(self, alert_data):
        """Process received alert"""
        try:
            # Validate alert
            is_valid, error_msg = utils.validate_alert_data(alert_data)
            if not is_valid:
                self.log_message(f"Invalid alert: {error_msg}")
                return
            
            # Save to database
            alert_id = self.db.save_alert(alert_data)
            
            # Add to UI
            self.root.after(0, lambda: self.add_alert_card(alert_data))
            
            # Play alarm sound
            if config.SOUND_ALARM:
                threading.Thread(target=utils.play_alarm_sound, daemon=True).start()
            
            self.log_message(
                f"Alert #{alert_id}: {alert_data['emergency_type']} from "
                f"{alert_data['user_name']} at {alert_data['building']}"
            )
            
        except Exception as e:
            self.log_message(f"Error processing alert: {str(e)}")
    
    def on_closing(self):
        """Handle window close"""
        self.running = False
        self.log_message("Shutting down...")
        self.root.after(500, self.root.destroy)

def main():
    root = tk.Tk()
    app = ReceiverHubApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
