# 🎯 START HERE - PaperIQ Setup Index

Welcome! Your PaperIQ project is ready. Use this index to navigate the setup process.

---

## 📚 Documentation Files (Read These)

### For Immediate Setup:
1. **[QUICK_START.md](QUICK_START.md)** ⭐ **START HERE**
   - Fast setup instructions
   - Copy-paste commands
   - 5-minute setup

2. **[SETUP_COMPLETE.md](SETUP_COMPLETE.md)**
   - What was prepared
   - Feature checklist
   - Verification steps

### For Detailed Information:
3. **[SETUP_GUIDE.md](SETUP_GUIDE.md)**
   - Comprehensive guide
   - Troubleshooting
   - API examples
   - All features explained

### Original Project:
4. **[README.md](README.md)**
   - Original project README
   - Feature overview
   - Project description

---

## 🔧 Helper Scripts (Run These)

### Before Starting:
```bash
# Verify everything is set up correctly
python health_check.py

# Get complete system diagnostics
python diagnostics.py
```

### After Starting Services:
```bash
# Run end-to-end integration tests
python integration_test.py
```

### Windows Users (Automated):
```bash
# One-click setup (creates venv + installs dependencies)
setup_and_run.bat

# Then start all services
start_all.bat
```

---

## ⚡ Quick Commands

### Setup (Do This First):
```bash
# Create virtual environment
python -m venv .venv

# Activate it
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt
```

### Run (Do This Second):
```bash
# Terminal 1 - Backend
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2 - Frontend
streamlit run frontend/streamlit_app_auth.py --server.port=8501

# Terminal 3 - Optional Verification
python integration_test.py
```

### Access:
```
Frontend: http://localhost:8501
API Docs: http://localhost:8000/docs
```

---

## 📊 What's Been Prepared

### ✅ Databases Created:
- `frontend/data/users.json` - User accounts
- `frontend/data/history.json` - Analysis history

### ✅ Helper Scripts Created:
- `setup_and_run.bat` - Automated Windows setup
- `start_all.bat` - Launch both services
- `health_check.py` - System verification
- `integration_test.py` - Functionality testing
- `diagnostics.py` - Detailed diagnostics

### ✅ Documentation Created:
- `QUICK_START.md` - Fast setup
- `SETUP_GUIDE.md` - Complete guide
- `SETUP_COMPLETE.md` - Summary & checklist
- `START_HERE.md` - This file

---

## 🚀 Three Ways to Start

### Way 1: Fastest (Windows Only)
```bash
setup_and_run.bat    # Install everything
start_all.bat        # Launch both services
```

### Way 2: Manual (All Platforms)
```bash
.venv\Scripts\activate
pip install -r requirements.txt

# Terminal 1:
python -m uvicorn backend.main:app --port 8000 --reload

# Terminal 2:
streamlit run frontend/streamlit_app_auth.py --port 8501
```

### Way 3: With Verification
```bash
# Before starting, verify:
python diagnostics.py

# Start services, then test:
python integration_test.py
```

---

## ❓ Common Questions

### Q: Where do I start?
**A:** Read [QUICK_START.md](QUICK_START.md) - it has all commands you need.

### Q: Something's not working?
**A:** Run `python diagnostics.py` or `python health_check.py`

### Q: How do I create an account?
**A:** Once frontend loads (localhost:8501), click Sign Up on login page.

### Q: What are the ports?
**A:** Backend on 8000, Frontend on 8501.

### Q: Can I use different ports?
**A:** Yes! See [SETUP_GUIDE.md](SETUP_GUIDE.md) for details.

### Q: How do I verify everything works?
**A:** Run `python integration_test.py` after starting services.

---

## 📋 Checklist Before First Run

- [ ] Read [QUICK_START.md](QUICK_START.md)
- [ ] Create virtual environment: `python -m venv .venv`
- [ ] Activate virtual environment
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Run verification: `python diagnostics.py`
- [ ] Start backend on port 8000
- [ ] Start frontend on port 8501
- [ ] Open http://localhost:8501
- [ ] Create test account
- [ ] Test document analysis
- [ ] Run integration tests: `python integration_test.py`

---

## 🎓 Learning Path

1. **First Time?** → [QUICK_START.md](QUICK_START.md)
2. **Need Details?** → [SETUP_GUIDE.md](SETUP_GUIDE.md)
3. **Something Wrong?** → `python diagnostics.py`
4. **Test Everything?** → `python integration_test.py`

---

## 🎯 Success Indicators

When everything works, you'll see:
- ✓ Backend starts: "Uvicorn running on http://0.0.0.0:8000"
- ✓ Frontend loads: "Local URL: http://localhost:8501"
- ✓ Login page appears in browser
- ✓ Can create account and login
- ✓ Can paste/upload text for analysis
- ✓ Analysis completes in <5 seconds
- ✓ Scores and charts display
- ✓ Analysis appears in history

---

## 📞 Help Resources

| Issue | Command |
|-------|---------|
| System check | `python diagnostics.py` |
| Health check | `python health_check.py` |
| Run tests | `python integration_test.py` |
| Full guide | See `SETUP_GUIDE.md` |
| Quick start | See `QUICK_START.md` |

---

## 🚀 Ready? Start Here:

**→ Open [QUICK_START.md](QUICK_START.md) and follow the commands**

That's it! You'll have everything running in 10 minutes.

---

**Questions? Everything is documented. Happy analyzing! 🎉**
