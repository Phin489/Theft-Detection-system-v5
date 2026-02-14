# 👁️ The Eye - Real-Time Theft Detection System

**Phase 1: YOLOv11 + CCTV + WhatsApp Alerts**

A real-time retail theft detection system using YOLOv11 for object detection, Streamlit for the interface, and WhatsApp for management alerts.

## 🎯 Week 1 Deliverables

This repository is designed to meet all Phase 1 requirements by end of Week 1:

- ✅ **Monday**: Setup and installation
- ✅ **Tuesday**: Dependencies installation, webcam testing
- ✅ **Wednesday**: Streamlit app running, detection testing
- ✅ **Thursday**: Concealment detection (pocket/bag)
- ✅ **Friday**: Full system validation

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Webcam or CCTV camera
- Twilio account (for WhatsApp alerts - optional)

### Installation (Monday)

```bash
# 1. Navigate to project folder
cd C:\TheEye

# 2. Create virtual environment
py -m venv .venv

# 3. Activate virtual environment
.venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt
```

### Running the Application (Tuesday)

```bash
# Make sure virtual environment is activated
.venv\Scripts\activate

# Run Streamlit app
streamlit run Home.py
```

The app will open automatically in your browser at `http://localhost:8501`

## 📋 Testing Checklist

### Day 1 (Monday) - Setup
- [ ] Python installed and verified
- [ ] Project folder created: `C:\TheEye`
- [ ] Virtual environment created
- [ ] Dependencies installed successfully

### Day 2 (Tuesday) - Initial Testing
- [ ] Webcam tested and working
- [ ] 5 household items gathered (water bottle, box, etc.)
- [ ] Streamlit app runs without errors
- [ ] Camera feed displays in browser

### Day 3 (Wednesday) - Detection Testing
- [ ] Items placed on table
- [ ] Webcam pointed at items
- [ ] Hand waved over items - system detects movement
- [ ] Detection boxes appear on screen
- [ ] Screenshot of working detection captured

### Day 4 (Thursday) - Concealment Testing
- [ ] Item placed in pocket - system flags it
- [ ] Item placed in bag - system flags it
- [ ] Screenshots of concealment detection captured
- [ ] WhatsApp alerts received (if configured)

### Day 5 (Friday) - Validation
- [ ] All features working
- [ ] Documentation reviewed
- [ ] System ready for Phase 2

## ⚙️ Configuration

### Camera Setup

The system supports multiple camera sources:

1. **Webcam**: Select "Webcam (0)" or "Webcam (1)" in sidebar
2. **CCTV RTSP**: Enter RTSP URL format: `rtsp://user:pass@ip:port/stream`
3. **Video File**: Upload MP4, AVI, or MOV file

### WhatsApp Alerts Setup

1. **Create Twilio Account**:
   - Go to https://www.twilio.com/
   - Sign up for free account
   - Get Account SID and Auth Token

2. **Set Up WhatsApp Sandbox**:
   - In Twilio Console, go to Messaging > Try it out > Send a WhatsApp message
   - Follow instructions to join sandbox
   - Get your WhatsApp number: `whatsapp:+14155238886`

3. **Configure Credentials**:

   **Option A: Environment Variables**
   ```bash
   set TWILIO_ACCOUNT_SID=your_account_sid
   set TWILIO_AUTH_TOKEN=your_auth_token
   set TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
   ```

   **Option B: Streamlit Secrets** (Recommended)
   - Create `.streamlit/secrets.toml`:
   ```toml
   [twilio]
   account_sid = "your_account_sid"
   auth_token = "your_auth_token"
   whatsapp_from = "whatsapp:+14155238886"
   ```

4. **Add Management Number**:
   - In the app sidebar, enter management WhatsApp number
   - Format: `+254712345678` (include country code)

## 📁 Project Structure

```
TheEye/
├── Home.py                 # Main Streamlit application
├── detection.py            # YOLOv11 detection module
├── whatsapp_service.py     # WhatsApp notification service
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── .streamlit/            # Streamlit configuration
│   └── config.toml        # Streamlit settings
│   └── secrets.toml       # API keys (create this)
└── .gitignore            # Git ignore rules
```

## 🔧 Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'ultralytics'`
- **Solution**: Run `pip install -r requirements.txt` again

**Issue**: Camera not opening
- **Solution**: 
  - Check camera permissions
  - Try different camera index (0, 1, 2)
  - Restart the app

**Issue**: WhatsApp alerts not sending
- **Solution**:
  - Verify Twilio credentials are correct
  - Check management number format (include country code)
  - Ensure you've joined Twilio WhatsApp sandbox

**Issue**: Detection not working
- **Solution**:
  - Lower confidence threshold in sidebar
  - Ensure good lighting
  - Check that items are visible in frame

### Getting Help

1. **Check Error Messages**: Copy exact error and search on Stack Overflow
2. **Google Error**: Search `"[exact error message]" python streamlit`
3. **Check Logs**: Look at terminal output for detailed error messages

## 🎓 Features

### Detection Capabilities

- ✅ **Real-time Object Detection**: YOLOv11 detects objects in real-time
- ✅ **Person Detection**: Identifies people in frame
- ✅ **Item Detection**: Detects bottles, boxes, bags, etc.
- ✅ **Concealment Detection**: Flags items hidden in pockets/bags
- ✅ **Confidence Scoring**: Adjustable detection sensitivity

### Alert System

- ✅ **WhatsApp Integration**: Instant alerts to management
- ✅ **Alert Cooldown**: Prevents spam (configurable)
- ✅ **Detection Logging**: Tracks all detections
- ✅ **Timestamped Alerts**: Includes time and location

### User Interface

- ✅ **Streamlit Dashboard**: Modern, responsive UI
- ✅ **Live Video Feed**: Real-time camera view
- ✅ **Statistics Panel**: Detection counts and metrics
- ✅ **Configuration Panel**: Easy settings adjustment

## 📊 Performance

- **Detection Speed**: ~30 FPS (depends on hardware)
- **Model Size**: YOLOv11n (nano) - lightweight and fast
- **Accuracy**: Pre-trained on COCO dataset
- **Latency**: <100ms detection time

## 🔄 Next Steps (Phase 2)

- [ ] Custom model training for retail-specific items
- [ ] Multiple camera support
- [ ] Database logging
- [ ] Advanced analytics dashboard
- [ ] Mobile app integration

## 📝 License

MIT License - Feel free to use and modify for your needs.

## 👥 Credits

Built for **The Eye** project - Phase 1
- YOLOv11 by Ultralytics
- Streamlit framework
- Twilio WhatsApp API

---

**Ready to detect theft? Run `streamlit run Home.py` and let's get started!** 🚀
