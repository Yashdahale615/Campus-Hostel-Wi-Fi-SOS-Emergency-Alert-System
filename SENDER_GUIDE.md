# 🚨 HOW TO SEND EMERGENCY ALERTS

## ✅ 3 WAYS TO SEND ALERTS

Your Campus SOS system has **3 different ways** to send emergency alerts. Choose the one that works best for you!

---

## 🌐 METHOD 1: Web Browser (EASIEST & RECOMMENDED) ⭐

### Step 1: Open Your Browser
Go to:
```
http://localhost:8080/sender
```

### Step 2: Fill the Form
- **Your Name:** Enter your full name
- **Building:** Select from dropdown (5 buildings available)
- **Room Number:** Optional - enter if applicable
- **Emergency Type:** Select: Medical, Fire, Security, Accident, or Other
- **Message:** Describe the emergency (max 500 characters)

### Step 3: Send Alert
- Click "🚨 SEND EMERGENCY ALERT" button
- Confirm when prompted
- Alert sent instantly!

### ✅ Advantages:
- Works on any device (computer, phone, tablet)
- No installation needed
- Beautiful interface
- Easy to use
- Mobile-friendly

---

## 💻 METHOD 2: Interactive Command Line

### Step 1: Open Command Prompt
Navigate to project folder

### Step 2: Run Interactive Sender
```bash
python send_alert.py
```

### Step 3: Follow the Prompts
The program will ask you:
1. Your name
2. Building (choose 1-5)
3. Room number (optional)
4. Emergency type (choose 1-5)
5. Emergency message
6. Confirmation (yes/no)

### Step 4: Alert Sent!
You'll see confirmation with Alert ID

### ✅ Advantages:
- Works without GUI
- Step-by-step guidance
- Clear prompts
- No browser needed

---

## 🖥️ METHOD 3: Desktop GUI Application

### Step 1: Open Command Prompt
Navigate to project folder

### Step 2: Run GUI Sender
```bash
python sos_sender.py
```

### Step 3: Fill the Form
Beautiful desktop window opens with form

### Step 4: Click Send Button
Alert sent instantly!

### ⚠️ Note:
If GUI doesn't open (Tkinter issues), use Method 1 or 2 instead.

### ✅ Advantages:
- Native desktop app
- Offline capable
- Professional interface

---

## 🚀 QUICK TEST (Automated)

Want to test without filling forms?

```bash
python test_sender_cli.py
```

This sends a pre-filled test alert automatically!

---

## 📊 COMPARISON

| Feature | Web Browser | Command Line | Desktop GUI |
|---------|-------------|--------------|-------------|
| Ease of Use | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Mobile Support | ✅ Yes | ❌ No | ❌ No |
| Installation | ❌ None | ❌ None | ⚠️ Tkinter |
| Internet Required | ❌ No (LAN only) | ❌ No | ❌ No |
| Best For | Everyone | Tech users | Desktop users |

---

## 🎯 RECOMMENDED APPROACH

### For Students:
**Use Web Browser** (Method 1)
- Open: http://localhost:8080/sender
- Works on phones
- Easiest to use

### For Testing:
**Use Automated Test** (Quick Test)
- Run: python test_sender_cli.py
- Instant test alert

### For Developers:
**Use Command Line** (Method 2)
- Run: python send_alert.py
- Full control

---

## 🔧 TROUBLESHOOTING

### Problem: Can't access web sender

**Solution:**
1. Check if web dashboard is running
2. Run: `python web_dashboard.py`
3. Then go to: http://localhost:8080/sender

### Problem: GUI won't open (sos_sender.py)

**Solution:**
Use web browser instead:
```
http://localhost:8080/sender
```

Or use command line:
```bash
python send_alert.py
```

### Problem: "Rate limit exceeded"

**Solution:**
- You can only send 3 alerts per minute
- Wait 60 seconds and try again
- This prevents spam

### Problem: "Invalid building"

**Solution:**
- Select from the dropdown/list
- Don't type custom building names
- Use one of the 5 configured buildings

---

## 📱 SEND FROM YOUR PHONE

### Step 1: Find Computer's IP
On computer, run:
```bash
python -c "import utils; print(f'Phone URL: http://{utils.get_local_ip()}:8080/sender')"
```

### Step 2: Open on Phone
- Connect phone to same Wi-Fi
- Open browser on phone
- Go to the URL shown above
- Fill form and send!

---

## ✅ WHAT HAPPENS WHEN YOU SEND

1. **Validation** - System checks your input
2. **Rate Limiting** - Ensures you're not spamming
3. **Database** - Alert saved with ID
4. **UDP Broadcast** - Sent to all receivers instantly
5. **Confirmation** - You see success message
6. **Notification** - Security personnel notified

---

## 🎬 DEMO SCENARIO

### Medical Emergency Example:

**Using Web Browser:**
1. Open: http://localhost:8080/sender
2. Fill form:
   - Name: "John Doe"
   - Building: "Hostel Block 1"
   - Room: "201"
   - Type: "Medical"
   - Message: "Severe chest pain, need ambulance"
3. Click "SEND EMERGENCY ALERT"
4. Confirm
5. Done! Alert sent in < 100ms

**Using Command Line:**
1. Run: `python send_alert.py`
2. Follow prompts:
   - Name: John Doe
   - Building: 3 (Hostel Block 1)
   - Room: 201
   - Type: 1 (Medical)
   - Message: Severe chest pain, need ambulance
   - Confirm: yes
3. Done! Alert sent

---

## 🔒 SECURITY FEATURES

### Rate Limiting
- Maximum 3 alerts per minute
- Prevents spam and false alarms
- Tracked by IP address

### Input Validation
- All inputs sanitized
- XSS prevention
- SQL injection prevention

### Logging
- Every alert logged to database
- IP address tracked
- Timestamp recorded
- Accountability maintained

---

## 📊 ALERT INFORMATION CAPTURED

Every alert includes:
- ✓ User name
- ✓ Building location
- ✓ Room number (if provided)
- ✓ Emergency type
- ✓ Detailed message
- ✓ Timestamp
- ✓ IP address
- ✓ Unique alert ID

---

## 🎯 BEST PRACTICES

### DO:
✅ Use for real emergencies only
✅ Provide accurate information
✅ Include room number if possible
✅ Write clear, concise messages
✅ Confirm before sending

### DON'T:
❌ Send false alarms
❌ Spam the system
❌ Use for non-emergencies
❌ Provide fake information
❌ Test on production system

---

## 📞 NEED HELP?

### Can't send alert?
1. Check web dashboard is running
2. Try web browser method
3. Check network connection
4. Review logs: logs/system.log

### Alert not appearing?
1. Check receiver is running
2. Refresh dashboard
3. Check database: logs/alerts.db
4. Verify same network

---

## ✨ SUMMARY

**EASIEST WAY:**
```
Open browser → http://localhost:8080/sender → Fill form → Send!
```

**ALTERNATIVE:**
```
python send_alert.py → Follow prompts → Done!
```

**QUICK TEST:**
```
python test_sender_cli.py → Instant test alert!
```

---

🎉 **You're ready to send emergency alerts!**

Choose the method that works best for you and stay safe! 🚨
