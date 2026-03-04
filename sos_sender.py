"""
SOS Sender Application - Campus Emergency Alert System
Run this on student devices to send emergency alerts
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import config
import utils
from database import AlertDatabase

class SOSSenderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚨 Campus SOS - Emergency Alert")
        self.root.geometry("500x650")
        self.root.resizable(False, False)
        
        # Set icon and colors
        self.root.configure(bg='#2c3e50')
        
        # Database
        self.db = AlertDatabase()
        
        # Rate limiting tracking
        self.last_alert_time = 0
        
        self.create_ui()
        
    def create_ui(self):
        """Create user interface"""
        # Header
        header_frame = tk.Frame(self.root, bg='#e74c3c', height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="🚨 EMERGENCY ALERT SYSTEM",
            font=('Arial', 20, 'bold'),
            bg='#e74c3c',
            fg='white'
        )
        title_label.pack(pady=20)
        
        # Main form frame
        form_frame = tk.Frame(self.root, bg='#34495e', padx=30, pady=20)
        form_frame.pack(fill='both', expand=True)
        
        # Your Name
        tk.Label(
            form_frame,
            text="Your Name:",
            font=('Arial', 12, 'bold'),
            bg='#34495e',
            fg='white'
        ).pack(anchor='w', pady=(10, 5))
        
        self.name_entry = tk.Entry(
            form_frame,
            font=('Arial', 12),
            bg='white',
            relief='flat',
            bd=5
        )
        self.name_entry.pack(fill='x', ipady=8)
        
        # Building Selection
        tk.Label(
            form_frame,
            text="Building:",
            font=('Arial', 12, 'bold'),
            bg='#34495e',
            fg='white'
        ).pack(anchor='w', pady=(15, 5))
        
        self.building_var = tk.StringVar()
        self.building_combo = ttk.Combobox(
            form_frame,
            textvariable=self.building_var,
            values=config.BUILDINGS,
            font=('Arial', 11),
            state='readonly'
        )
        self.building_combo.pack(fill='x', ipady=8)
        self.building_combo.current(0)
        
        # Room Number
        tk.Label(
            form_frame,
            text="Room Number (Optional):",
            font=('Arial', 12, 'bold'),
            bg='#34495e',
            fg='white'
        ).pack(anchor='w', pady=(15, 5))
        
        self.room_entry = tk.Entry(
            form_frame,
            font=('Arial', 12),
            bg='white',
            relief='flat',
            bd=5
        )
        self.room_entry.pack(fill='x', ipady=8)
        
        # Emergency Type
        tk.Label(
            form_frame,
            text="Emergency Type:",
            font=('Arial', 12, 'bold'),
            bg='#34495e',
            fg='white'
        ).pack(anchor='w', pady=(15, 5))
        
        self.emergency_var = tk.StringVar()
        self.emergency_combo = ttk.Combobox(
            form_frame,
            textvariable=self.emergency_var,
            values=config.EMERGENCY_TYPES,
            font=('Arial', 11),
            state='readonly'
        )
        self.emergency_combo.pack(fill='x', ipady=8)
        self.emergency_combo.current(0)
        
        # Message
        tk.Label(
            form_frame,
            text="Emergency Message:",
            font=('Arial', 12, 'bold'),
            bg='#34495e',
            fg='white'
        ).pack(anchor='w', pady=(15, 5))
        
        self.message_text = tk.Text(
            form_frame,
            font=('Arial', 11),
            bg='white',
            relief='flat',
            bd=5,
            height=5,
            wrap='word'
        )
        self.message_text.pack(fill='x')
        
        # Character count
        self.char_count_label = tk.Label(
            form_frame,
            text=f"0/{config.MAX_MESSAGE_LENGTH} characters",
            font=('Arial', 9),
            bg='#34495e',
            fg='#95a5a6'
        )
        self.char_count_label.pack(anchor='e', pady=(2, 0))
        
        self.message_text.bind('<KeyRelease>', self.update_char_count)
        
        # Send Button
        self.send_button = tk.Button(
            form_frame,
            text="🚨 SEND EMERGENCY ALERT",
            font=('Arial', 14, 'bold'),
            bg='#e74c3c',
            fg='white',
            activebackground='#c0392b',
            activeforeground='white',
            relief='flat',
            bd=0,
            cursor='hand2',
            command=self.send_alert
        )
        self.send_button.pack(fill='x', pady=(20, 10), ipady=15)
        
        # Status Label
        self.status_label = tk.Label(
            form_frame,
            text="Ready to send alert",
            font=('Arial', 10),
            bg='#34495e',
            fg='#95a5a6'
        )
        self.status_label.pack(pady=(5, 0))
        
        # Info Label
        info_label = tk.Label(
            form_frame,
            text="⚠️ Use only for real emergencies\nFalse alarms will be tracked",
            font=('Arial', 9),
            bg='#34495e',
            fg='#e67e22',
            justify='center'
        )
        info_label.pack(pady=(10, 0))
    
    def update_char_count(self, event=None):
        """Update character count"""
        count = len(self.message_text.get('1.0', 'end-1c'))
        self.char_count_label.config(
            text=f"{count}/{config.MAX_MESSAGE_LENGTH} characters",
            fg='#e74c3c' if count > config.MAX_MESSAGE_LENGTH else '#95a5a6'
        )
    
    def send_alert(self):
        """Send emergency alert"""
        # Get form data
        user_name = self.name_entry.get().strip()
        building = self.building_var.get()
        room = self.room_entry.get().strip()
        emergency_type = self.emergency_var.get()
        message = self.message_text.get('1.0', 'end-1c').strip()
        
        # Validate inputs
        if not user_name:
            messagebox.showerror("Error", "Please enter your name")
            return
        
        if not building:
            messagebox.showerror("Error", "Please select a building")
            return
        
        if not emergency_type:
            messagebox.showerror("Error", "Please select emergency type")
            return
        
        if not message:
            messagebox.showerror("Error", "Please enter an emergency message")
            return
        
        if len(message) > config.MAX_MESSAGE_LENGTH:
            messagebox.showerror("Error", f"Message too long (max {config.MAX_MESSAGE_LENGTH} characters)")
            return
        
        # Sanitize inputs
        user_name = utils.sanitize_input(user_name)
        room = utils.sanitize_input(room)
        message = utils.sanitize_input(message)
        
        # Check rate limit
        if not self.db.check_rate_limit(utils.get_local_ip()):
            messagebox.showwarning(
                "Rate Limit Exceeded",
                f"You can only send {config.MAX_ALERTS_PER_MINUTE} alerts per minute.\nPlease wait before sending another alert."
            )
            return
        
        # Confirm before sending
        confirm = messagebox.askyesno(
            "Confirm Emergency Alert",
            f"Send emergency alert?\n\nType: {emergency_type}\nBuilding: {building}\n\nThis will notify all security personnel immediately.",
            icon='warning'
        )
        
        if not confirm:
            return
        
        # Disable button
        self.send_button.config(state='disabled', text='SENDING...')
        self.status_label.config(text='Sending alert...', fg='#f39c12')
        
        # Send in background thread
        thread = threading.Thread(
            target=self._send_alert_thread,
            args=(user_name, building, room, emergency_type, message)
        )
        thread.daemon = True
        thread.start()
    
    def _send_alert_thread(self, user_name, building, room, emergency_type, message):
        """Send alert in background thread"""
        try:
            # Create alert message
            alert_data = utils.create_alert_message(
                user_name, building, room, emergency_type, message
            )
            
            # Validate alert data
            is_valid, error_msg = utils.validate_alert_data(alert_data)
            if not is_valid:
                self.root.after(0, lambda: self._show_error(error_msg))
                return
            
            # Save to database
            alert_id = self.db.save_alert(alert_data)
            
            # Send UDP broadcast
            udp_success = utils.send_udp_broadcast(alert_data)
            
            # Send TCP to known receivers (optional - add receiver IPs here)
            # tcp_success = utils.send_tcp_message(alert_data, "192.168.1.100")
            
            if udp_success:
                self.root.after(0, lambda: self._show_success(alert_id))
            else:
                self.root.after(0, lambda: self._show_error("Failed to send alert"))
                
        except Exception as e:
            self.root.after(0, lambda: self._show_error(str(e)))
    
    def _show_success(self, alert_id):
        """Show success message"""
        self.send_button.config(state='normal', text='🚨 SEND EMERGENCY ALERT')
        self.status_label.config(text='Alert sent successfully!', fg='#27ae60')
        
        messagebox.showinfo(
            "Alert Sent",
            f"Emergency alert sent successfully!\n\nAlert ID: {alert_id}\n\nSecurity personnel have been notified."
        )
        
        # Clear form
        self.message_text.delete('1.0', 'end')
        self.room_entry.delete(0, 'end')
        self.update_char_count()
    
    def _show_error(self, error_msg):
        """Show error message"""
        self.send_button.config(state='normal', text='🚨 SEND EMERGENCY ALERT')
        self.status_label.config(text='Failed to send alert', fg='#e74c3c')
        
        messagebox.showerror("Error", f"Failed to send alert:\n{error_msg}")

def main():
    try:
        root = tk.Tk()
        app = SOSSenderApp(root)
        root.mainloop()
    except Exception as e:
        print(f"\n❌ ERROR: Failed to start GUI application")
        print(f"Error details: {str(e)}")
        print("\n" + "="*60)
        print("ALTERNATIVE: Use the web-based sender instead!")
        print("="*60)
        print("\n1. Open your browser")
        print("2. Go to: http://localhost:8080/sender")
        print("3. Fill the form and send alert")
        print("\nOr use command-line sender:")
        print("   python test_sender_cli.py")
        print("\n" + "="*60)
        input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
