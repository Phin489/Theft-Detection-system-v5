# 🚀 The Eye - Setup Guide for Week 1

## Day-by-Day Installation and Testing Guide

---

## 📅 **MONDAY - Project Setup**

### Step 1: Verify Python Installation
```bash
python --version
# Should show Python 3.8 or higher
```

If Python is not installed:
- Download from https://www.python.org/downloads/
- Check "Add Python to PATH" during installation

### Step 2: Create Project Folder
```bash
mkdir C:\TheEye
cd C:\TheEye
```

### Step 3: Create Virtual Environment
```bash
py -m venv .venv
```

### Step 4: Activate Virtual Environment
```bash
.venv\Scripts\activate
```

You should see `(.venv)` in your command prompt.

### Step 5: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Expected time**: 5-10 minutes (depends on internet speed)

### Step 6: Verify Installation
```bash
python -c "import streamlit; import ultralytics; print('✅ All packages installed!')"
```

---

## 📅 **TUESDAY - Initial Testing**

### Step 1: Test Webcam
1. Open Windows Camera app
2. Verify camera works
3. Note which camera index (usually 0 or 1)

### Step 2: Gather Test Items
Collect 5 household items:
- Water bottle
- Box
- Bag/backpack
- Cup/mug
- Any small item

### Step 3: Run Application
```bash
cd C:\TheEye
.venv\Scripts\activate
streamlit run Home.py
```

### Step 4: First Launch
1. Browser should open automatically
2. If not, go to `http://localhost:8501`
3. Click "🔄 Initialize System" in sidebar
4. Wait for "✅ Model loaded successfully!"

### Step 5: Test Camera Feed
1. Select "Webcam (0)" in sidebar
2. Click "▶️ Start Detection"
3. You should see live camera feed
4. Wave at camera - you should see detection boxes

**Troubleshooting**:
- If camera doesn't open, try "Webcam (1)"
- If errors occur, check terminal for details
- Google the exact error message

---

## 📅 **WEDNESDAY - Detection Testing**

### Step 1: Setup Test Environment
1. Place items on table
2. Position webcam to view items
3. Ensure good lighting

### Step 2: Test Basic Detection
1. Start detection
2. Point camera at items
3. System should detect:
   - Person (you)
   - Bottle
   - Box
   - Other items

### Step 3: Test Hand Movement
1. Wave hand over items
2. System should track hand movement
3. Detection boxes should update in real-time

### Step 4: Capture Screenshot
1. When detection is working, press `Print Screen`
2. Save screenshot as `detection_test_1.png`
3. Or use Streamlit's built-in screenshot feature

### Step 5: Adjust Settings
- Try different confidence thresholds (0.3, 0.5, 0.7)
- See how detection changes
- Find optimal setting for your environment

---

## 📅 **THURSDAY - Concealment Testing**

### Test 1: Pocket Concealment
1. Place item in pocket
2. Walk in front of camera
3. System should detect:
   - Person detected
   - Possible concealment flagged
   - Alert triggered (if WhatsApp configured)

**Expected Result**: System flags suspicious behavior

### Test 2: Bag Concealment
1. Place item in bag/backpack
2. Walk in front of camera with bag
3. System should detect:
   - Person with bag
   - Concealment behavior
   - Alert triggered

**Expected Result**: System detects item in bag as concealment

### Capture Evidence
- Screenshot: `concealment_pocket.png`
- Screenshot: `concealment_bag.png`
- Note detection count in statistics panel

---

## 📅 **FRIDAY - WhatsApp Integration & Validation**

### Step 1: Setup Twilio (If Not Done)
1. Go to https://www.twilio.com/
2. Sign up for free account
3. Get Account SID and Auth Token
4. Join WhatsApp sandbox

### Step 2: Configure WhatsApp
1. Create `.streamlit/secrets.toml`:
```toml
[twilio]
account_sid = "your_sid_here"
auth_token = "your_token_here"
whatsapp_from = "whatsapp:+14155238886"
```

2. In app sidebar:
   - Enable "Enable WhatsApp Alerts"
   - Enter management number: `+254712345678` (your number)

### Step 3: Test WhatsApp Alert
1. Click "🔄 Initialize System"
2. Start detection
3. Trigger detection (wave hand, place item)
4. Check WhatsApp for alert message

### Step 4: Full System Validation
- [ ] Camera feed working
- [ ] Detection working
- [ ] Concealment detection working
- [ ] WhatsApp alerts sending
- [ ] Statistics tracking correctly
- [ ] No crashes or errors

---

## 🆘 **TROUBLESHOOTING GUIDE**

### Problem: `pip install` fails
**Solution**:
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

### Problem: Camera not opening
**Solutions**:
1. Check camera permissions in Windows Settings
2. Try different camera index (0, 1, 2)
3. Close other apps using camera
4. Restart computer

### Problem: Model download fails
**Solution**:
- Check internet connection
- Model will download automatically on first run
- Wait patiently (can take 5-10 minutes)

### Problem: Streamlit app won't start
**Solutions**:
```bash
# Check if port 8501 is in use
netstat -ano | findstr :8501

# Use different port
streamlit run Home.py --server.port 8502
```

### Problem: WhatsApp not sending
**Solutions**:
1. Verify Twilio credentials
2. Check number format (+country code)
3. Ensure you joined Twilio sandbox
4. Check Twilio console for error logs

### Problem: Detection not working
**Solutions**:
1. Lower confidence threshold to 0.3
2. Improve lighting
3. Move closer to camera
4. Check terminal for error messages

---

## ✅ **SUCCESS CRITERIA**

By end of Week 1, you should have:

- [x] System installed and running
- [x] Webcam detection working
- [x] Items detected successfully
- [x] Hand movement tracked
- [x] Concealment detection working
- [x] WhatsApp alerts configured (optional)
- [x] Screenshots of working system
- [x] No critical errors

---

## 📞 **GETTING HELP**

1. **Check Error Messages**: Read terminal output carefully
2. **Google It**: Copy exact error and search
3. **Stack Overflow**: Search for similar issues
4. **Documentation**: Check README.md for details

---

**Good luck with Week 1! You've got this! 🚀**
