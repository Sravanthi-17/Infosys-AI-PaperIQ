# PaperIQ - Complete Setup & Run Guide

## 📋 Project Overview

**PaperIQ** is an AI-powered research insight analyzer that evaluates research papers, essays, and abstracts with quality metrics.

### Architecture:
- **Backend**: FastAPI server on port 8000
- **Frontend**: Streamlit application on port 8501
- **Database**: JSON-based file storage for users and analysis history
- **Analysis Engine**: Advanced NLP metrics computation

---

## 🚀 Quick Start (Recommended)

### Option 1: Automated Setup (Windows)
```bash
# Run setup script (creates venv and installs dependencies)
setup_and_run.bat

# Then run both services
start_all.bat
```

### Option 2: Manual Setup

#### Step 1: Create Virtual Environment
```bash
python -m venv .venv
```

#### Step 2: Activate Virtual Environment
```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 4: Start Backend Server (Terminal 1)
```bash
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

#### Step 5: Start Frontend (Terminal 2)
```bash
streamlit run frontend/streamlit_app_auth.py --server.port=8501
```

You should see:
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

---

## 🧪 Verification & Testing

### Run Health Check
```bash
python health_check.py
```

This checks:
- ✓ All dependencies installed
- ✓ Project structure intact
- ✓ Backend running and healthy
- ✓ Backend analysis endpoint works
- ✓ Frontend files present

### Run Integration Tests
```bash
python integration_test.py
```

This tests:
- ✓ Backend module imports
- ✓ Feature computation pipeline
- ✓ Frontend module imports
- ✓ Authentication system (register/login)
- ✓ Document processor

---

## 📱 Access URLs

| Component | URL | Purpose |
|-----------|-----|---------|
| Frontend | http://localhost:8501 | User interface |
| Backend API | http://localhost:8000 | API endpoints |
| API Docs | http://localhost:8000/docs | Interactive API documentation |
| API Redoc | http://localhost:8000/redoc | Alternative API documentation |

---

## 🔐 First Time Usage

### 1. Create an Account
1. Open http://localhost:8501
2. Click **Sign Up** tab
3. Fill in:
   - Username (minimum 3 characters)
   - Email (any valid email format)
   - Password (minimum 6 characters)
4. Click **Sign Up**

### 2. Login
1. Click **Login** tab
2. Enter your username and password
3. Click **Login**

### 3. Analyze a Document
1. Go to **📝 Analyze** in sidebar
2. Choose input method:
   - **Paste Text**: Directly paste research text
   - **Upload File**: Upload PDF, DOCX, or TXT file
3. Click **Analyze**
4. View results with scores and visualizations

### 4. View History
1. Click **📚 History** in sidebar
2. See all past analyses
3. Click on any analysis to view details
4. Delete entries as needed

---

## 🛠️ Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
netstat -ano | findstr :8000  # Windows
lsof -i :8000  # Mac/Linux

# If port in use, either:
# 1. Kill the process using the port
# 2. Use different port: python -m uvicorn backend.main:app --port 8001
```

### Frontend shows "API connection failed"
```bash
# Make sure backend is running first!
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

# Check API is healthy:
curl http://localhost:8000/health  # Windows PowerShell/Mac/Linux
python -c "import requests; print(requests.get('http://localhost:8000/health').json())"
```

### Dependencies installation fails
```bash
# Update pip first
python -m pip install --upgrade pip

# Try installing with specific versions
pip install -r requirements.txt --force-reinstall

# Or install minimal dependencies
pip install -r requirements_fast.txt
```

### "Module not found" errors
```bash
# Make sure you're in the project root directory
cd Infosys-PaperIQ

# Verify virtual environment is activated
# Windows: You should see (.venv) in your terminal prompt
```

### Frontend shows blank page
1. Hard refresh: Press `Ctrl+Shift+R` (Windows) or `Cmd+Shift+R` (Mac)
2. Check browser console for errors (F12)
3. Check Streamlit logs in terminal
4. Ensure backend is running

---

## 📊 Key Features

### Analysis Metrics
1. **Language Quality** (0-100)
   - Vocabulary sophistication
   - Word length statistics
   - Type-Token Ratio

2. **Coherence & Flow** (0-100)
   - Sentence length consistency
   - Structural analysis
   - Flow quality

3. **Reasoning Assessment** (0-100)
   - Logical connectors (because, therefore, etc.)
   - Modal verbs (may, might, could, etc.)
   - Argumentative structure

4. **Composite Score** (0-100)
   - Overall quality metric
   - Weighted average of all dimensions

### Additional Insights
- Sentiment analysis (polarity and subjectivity)
- Flagged sentences for improvement
- Detailed diagnostics
- Visual radar charts
- Historical tracking

---

## 📁 Project Structure
```
Infosys-PaperIQ/
├── backend/
│   ├── main.py           # FastAPI application with NLP analysis
│   ├── flask_app.py      # Alternative Flask implementation
│   └── __init__.py
├── frontend/
│   ├── streamlit_app_auth.py      # Main app with authentication
│   ├── streamlit_app.py           # App without authentication
│   ├── auth.py                    # User authentication logic
│   ├── document_processor.py       # File processing utilities
│   ├── google_auth.py            # Google authentication
│   ├── data/
│   │   ├── users.json           # User database
│   │   └── history.json         # Analysis history
│   └── __pycache__/
├── scripts/
│   └── check_services.py        # Service monitoring
├── requirements.txt             # Full dependencies
├── requirements_fast.txt        # Minimal dependencies
├── health_check.py              # System verification script
├── integration_test.py          # End-to-end tests
├── setup_and_run.bat           # Windows setup script
├── start_all.bat               # Windows start both services
├── README.md                   # This file
└── LICENSE

```

---

## 🔧 Development Tips

### Enable Debug Mode
```bash
# Backend with debug logging
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload --log-level debug

# Frontend with debug
streamlit run frontend/streamlit_app_auth.py --logger.level=debug
```

### Test Backend Directly
```bash
# Using Python requests
python -c "
import requests
text = 'This is a sample research paper abstract about machine learning and AI applications.'
response = requests.post('http://localhost:8000/analyze', json={'text': text})
print(response.json())
"
```

### Check Running Services
```bash
# View all Python processes
tasklist | findstr python  # Windows
ps aux | grep python       # Mac/Linux

# Check specific ports
netstat -ano | findstr :8000  # Windows
lsof -i :8000                  # Mac/Linux
```

---

## 📝 Environment Variables (Optional)

Create `.env` file in project root:
```bash
# Backend configuration
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000

# Frontend configuration
FRONTEND_PORT=8501
API_URL=http://localhost:8000/analyze

# API Documentation
API_TITLE=PaperIQ
API_VERSION=0.1
```

Load in your scripts:
```bash
# Windows
# Add to setup_and_run.bat or set manually

# Linux/Mac
set -a
source .env
set +a
```

---

## 🔍 API Examples

### Health Check
```bash
curl http://localhost:8000/health
```

Response:
```json
{
  "status": "ok"
}
```

### Analyze Text
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "text": "This research paper explores innovative approaches to natural language processing."
  }'
```

Response:
```json
{
  "composite": 72.45,
  "language": 75.32,
  "coherence": 68.90,
  "reasoning": 73.21,
  "diagnostics": { ... },
  "top_flagged_sentences": [ ... ],
  "sentiment_analysis": [ ... ]
}
```

---

## 🐛 Debugging Commands

### Check Python Version
```bash
python --version  # Should be 3.10 or higher
```

### List Installed Packages
```bash
pip list
```

### Check Virtual Environment
```bash
# Windows
echo %VIRTUAL_ENV%

# Mac/Linux
echo $VIRTUAL_ENV
```

### View Logs
```bash
# Backend logs are in terminal running uvicorn
# Frontend logs are in terminal running streamlit

# To save logs:
# Backend
python -m uvicorn backend.main:app --port 8000 > backend.log 2>&1

# Frontend
streamlit run frontend/streamlit_app_auth.py > frontend.log 2>&1
```

---

## 📊 Performance Monitoring

### Monitor Resource Usage
```bash
# Windows (Task Manager)
tasklist /fi "imagename eq python.exe" /v

# Mac/Linux
top  # or htop if installed
```

### API Response Times
The health check and analysis endpoints should respond in <1 second typically.

---

## 🆘 Getting Help

### Check Logs
1. Look at terminal output for error messages
2. Check browser console (F12) for frontend errors
3. Review health_check.py and integration_test.py output

### Common Issues Checklist
- [ ] Virtual environment is activated?
- [ ] Dependencies installed with `pip install -r requirements.txt`?
- [ ] Both backend and frontend terminals open?
- [ ] No port conflicts (8000 and 8501)?
- [ ] Python 3.10+ installed?
- [ ] All files present in project directory?

### Test Command Sequence
```bash
# 1. Check health
python health_check.py

# 2. Run integration tests
python integration_test.py

# 3. If tests pass, run services
# Terminal 1:
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2:
streamlit run frontend/streamlit_app_auth.py --server.port=8501

# 4. Access http://localhost:8501
```

---

## ✅ Success Criteria

The project is working correctly when:

✓ Backend starts without errors  
✓ Frontend loads and shows login page  
✓ Can create account and login  
✓ Can paste/upload text for analysis  
✓ Analysis completes in <5 seconds  
✓ Scores display correctly  
✓ Analysis appears in history  
✓ Can view past analyses  

---

## 📄 License

See LICENSE file for details.

---

**Happy analyzing! 🎉**
