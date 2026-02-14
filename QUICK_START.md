# ⚡ Quick Start Guide - The Eye

## 🚀 Fastest Way to Get Started

### Option 1: Automated Installation (Recommended)

1. **Double-click `install.bat`**
   - This will automatically:
     - Create virtual environment
     - Install all dependencies
     - Set everything up

2. **Run the app**:
   ```bash
   .venv\Scripts\activate
   streamlit run Home.py
   ```

### Option 2: Manual Installation

```bash
# 1. Create virtual environment
py -m venv .venv

# 2. Activate it
.venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run Home.py
```

## ✅ Verify Installation

Run the test script to check everything:

```bash
python test_system.py
```

This will test:
- ✅ All packages installed
- ✅ YOLOv11 model loading
- ✅ Camera access
- ✅ WhatsApp service (if configured)

## 🎯 First Run Checklist

1. [ ] Run `install.bat` or manual installation
2. [ ] Run `python test_system.py` to verify
3. [ ] Run `streamlit run Home.py`
4. [ ] Click "🔄 Initialize System" in sidebar
5. [ ] Select camera source
6. [ ] Click "▶️ Start Detection"

## 📱 WhatsApp Setup (Optional)

1. Get Twilio account: https://www.twilio.com/
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
3. Fill in your Twilio credentials
4. Join Twilio WhatsApp sandbox
5. Enter management number in app sidebar

## 🆘 Having Issues?

- **Check**: `SETUP_GUIDE.md` for detailed troubleshooting
- **Test**: Run `python test_system.py` to identify issues
- **Google**: Copy exact error message and search

---

**Ready? Let's detect some theft! 🚀**
