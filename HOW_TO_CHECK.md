# 🚀 HOW TO CHECK YOUR CAMPUS SOS SYSTEM

## ✅ The System is Already Running!

Your web dashboard is currently running. Here's how to check it:

---

## 🌐 METHOD 1: Web Browser (EASIEST)

### Step 1: Open Your Browser
- Chrome, Firefox, Edge, or any browser

### Step 2: Go to this URL:
```
http://localhost:8080
```

### What You'll See:
- 🎨 Beautiful dashboard with statistics
- 📊 Real-time alert monitoring
- 🚨 Any emergency alerts sent
- 📈 Alert counts by type (Medical, Fire, Security, etc.)

### To Send a Test Alert from Browser:
```
http://localhost:8080/sender
```
Fill the form and click "SEND EMERGENCY ALERT"

---

## 🖥️ METHOD 2: Desktop GUI Application

### Open Command Prompt and run:
```bash
python receiver_hub.py
```

### What You'll See:
- Beautiful desktop window
- Real-time alerts appearing
- Sound notifications
- Alert details with user info

---

## 📱 METHOD 3: Send Test Alert (Desktop App)

### Open Command Prompt and run:
```bash
python sos_sender.py
```

### What You'll See:
- Emergency alert form
- Fill in your details
- Click "SEND EMERGENCY ALERT"
- Alert will appear on dashboard instantly!

---

## ✅ METHOD 4: Quick Test (Command Line)

### Run this to send a test alert:
```bash
python test_sender_cli.py
```

### What Happens:
- Creates a test emergency alert
- Saves to database
- Broadcasts to all receivers
- You'll see success message

---

## 🎯 COMPLETE DEMO (Recommended)

### Step 1: Open Web Dashboard
```bash
# Already running! Just open browser:
http://localhost:8080
```

### Step 2: Send Test Alert
Open another command prompt:
```bash
python test_sender_cli.py
```

### Step 3: Watch the Magic!
- Go back to your browser
- Refresh the page (or wait 2 seconds)
- You'll see the test alert appear!

---

## 📊 CHECK SYSTEM STATUS

### Run All Tests:
```bash
python test_system.py
```

### You Should See:
```
✅ Configuration tests passed!
✅ Database tests passed!
✅ Network tests passed!
✅ Alert flow test passed!
✅ Rate limiting test passed!
✅ ALL TESTS PASSED!
```

---

## 🔍 CHECK WHAT'S RUNNING

### See Active Alerts in Database:
```bash
python -c "from database import AlertDatabase; db = AlertDatabase(); alerts = db.get_recent_alerts(10); print(f'Total alerts: {len(alerts)}'); [print(f'{i+1}. {a[\"user_name\"]} - {a[\"emergency_type\"]} - {a[\"building\"]}') for i, a in enumerate(alerts)]"
```

---

## 🎬 FULL DEMO SCENARIO

### Scenario: Medical Emergency in Hostel

**Step 1:** Open browser to dashboard
```
http://localhost:8080
```

**Step 2:** Open sender page in new tab
```
http://localhost:8080/sender
```

**Step 3:** Fill the form:
- Name: "John Doe"
- Building: "Hostel Block 1"
- Room: "201"
- Emergency Type: "Medical"
- Message: "Severe headache, need help"

**Step 4:** Click "SEND EMERGENCY ALERT"

**Step 5:** Go back to dashboard tab
- Alert appears instantly!
- See user details
- See location
- See message
- Statistics update

---

## 📱 CHECK ON YOUR PHONE

### If on same Wi-Fi network:

**Step 1:** Find your computer's IP address:
```bash
python -c "import utils; print(f'Open this on your phone: http://{utils.get_local_ip()}:8080')"
```

**Step 2:** Open that URL on your phone browser

**Step 3:** You can now:
- View alerts on phone
- Send alerts from phone
- Monitor from anywhere on campus!

---

## 🎯 QUICK CHECK COMMANDS

### 1. Is web dashboard running?
```bash
# Open browser: http://localhost:8080
# You should see the dashboard
```

### 2. Test database:
```bash
python -c "from database import AlertDatabase; db = AlertDatabase(); print(f'Database working! Total alerts: {len(db.get_recent_alerts())}')"
```

### 3. Test network:
```bash
python -c "import utils; print(f'Your IP: {utils.get_local_ip()}'); print('Network ready!')"
```

### 4. Send quick test:
```bash
python test_sender_cli.py
```

---

## 🐛 TROUBLESHOOTING

### Can't access http://localhost:8080?

**Try:**
```bash
# Stop current dashboard
# Then restart:
python web_dashboard.py
```

### Want to see GUI instead?

**Run:**
```bash
python receiver_hub.py
```

### Want to send alert from desktop?

**Run:**
```bash
python sos_sender.py
```

---

## 📊 WHAT TO LOOK FOR

### ✅ Dashboard Should Show:
- System status (LIVE)
- Your IP address
- Port numbers (UDP: 5555, TCP: 5556)
- Alert statistics (Medical, Fire, Security, Other)
- Active alerts list
- "No active alerts" message (if no alerts yet)

### ✅ After Sending Test Alert:
- Alert count increases
- New alert card appears
- Shows user name
- Shows building and room
- Shows emergency type
- Shows message
- Shows IP address
- Shows time ago

---

## 🎉 SUCCESS INDICATORS

You'll know it's working when:

1. ✅ Browser opens dashboard at http://localhost:8080
2. ✅ Dashboard shows "LIVE" status
3. ✅ Test alert appears on dashboard
4. ✅ Statistics update in real-time
5. ✅ All tests pass (python test_system.py)

---

## 🚀 NEXT STEPS

### For Demo:
1. Open dashboard in browser
2. Open sender in another tab
3. Send test alert
4. Show instant delivery
5. Explain features

### For Interview:
1. Show architecture diagram (in README.md)
2. Explain UDP vs TCP
3. Demonstrate rate limiting
4. Show database logging
5. Discuss security features

### For Deployment:
1. Configure firewall (see LAUNCH_GUIDE.md)
2. Set up on security office computer
3. Share sender URL with students
4. Train security personnel
5. Go live!

---

## 📞 QUICK HELP

### Command Not Working?
- Make sure you're in the project folder
- Check Python is installed: `python --version`
- Install dependencies: `pip install -r requirements.txt`

### Browser Not Loading?
- Check web dashboard is running
- Try: http://127.0.0.1:8080
- Or try your IP: http://10.25.30.5:8080

### Need More Help?
- Read START_HERE.md
- Read LAUNCH_GUIDE.md
- Check logs/system.log

---

## ✨ YOU'RE READY!

Your Campus SOS Emergency Alert System is:
- ✅ Running
- ✅ Tested
- ✅ Working perfectly
- ✅ Ready to demo
- ✅ Ready to deploy

**Just open your browser and go to: http://localhost:8080**

🎉 Enjoy your emergency alert system!
