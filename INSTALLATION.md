# 🔧 Installation & Setup Guide

Complete installation instructions for Google Trends Analyzer on Windows, macOS, and Linux.

## 📋 Prerequisites

### Required Software
- **Python 3.8 or higher** ([Download](https://www.python.org/downloads/))
- **pip** (comes with Python)
- **Internet connection** (for API access)

### Check Your Python Installation
```bash
python --version
# Should show: Python 3.8.x or higher

pip --version
# Should show: pip 20.x.x or higher
```

## 🪟 Windows Installation

### Step 1: Install Python
1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run installer
3. ✅ **IMPORTANT**: Check "Add Python to PATH"
4. Click "Install Now"

### Step 2: Open Command Prompt
- Press `Win + R`
- Type `cmd` and press Enter

### Step 3: Navigate to Project
```cmd
cd path\to\Google_Search_Analysis
```

### Step 4: Install Dependencies
```cmd
pip install -r requirements.txt
```

### Step 5: Run the Project
```cmd
python main.py
```

## 🍎 macOS Installation

### Step 1: Install Python
```bash
# Using Homebrew (recommended)
brew install python3

# Or download from python.org
```

### Step 2: Open Terminal
- Press `Cmd + Space`
- Type "Terminal" and press Enter

### Step 3: Navigate to Project
```bash
cd ~/path/to/Google_Search_Analysis
```

### Step 4: Create Virtual Environment (Optional but Recommended)
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 5: Install Dependencies
```bash
pip3 install -r requirements.txt
```

### Step 6: Run the Project
```bash
python3 main.py
```

## 🐧 Linux Installation

### Step 1: Install Python
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip

# Fedora
sudo dnf install python3 python3-pip

# Arch
sudo pacman -S python python-pip
```

### Step 2: Navigate to Project
```bash
cd ~/path/to/Google_Search_Analysis
```

### Step 3: Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip3 install -r requirements.txt
```

### Step 5: Run the Project
```bash
python3 main.py
```

## 🐍 Using Virtual Environments (Recommended)

Virtual environments keep project dependencies isolated.

### Create Virtual Environment
```bash
# Windows
python -m venv venv

# macOS/Linux
python3 -m venv venv
```

### Activate Virtual Environment
```bash
# Windows (Command Prompt)
venv\Scripts\activate

# Windows (PowerShell)
venv\Scripts\Activate.ps1

# macOS/Linux
source venv/bin/activate
```

### Deactivate Virtual Environment
```bash
deactivate
```

## 📦 Manual Dependency Installation

If `requirements.txt` fails, install packages individually:

```bash
pip install pytrends==4.9.2
pip install pandas==2.0.3
pip install numpy==1.24.3
pip install matplotlib==3.7.2
pip install seaborn==0.12.2
pip install scikit-learn==1.3.0
pip install streamlit==1.28.0
```

## ✅ Verify Installation

### Test 1: Check Imports
```bash
python -c "import pytrends, pandas, numpy, matplotlib, seaborn, sklearn; print('All packages installed successfully!')"
```

### Test 2: Run Quick Test
```bash
python example_usage.py
```

### Test 3: Launch Streamlit Dashboard
```bash
streamlit run streamlit_app.py
```

## 🔍 Troubleshooting

### Problem: "python is not recognized"
**Solution**: Python not in PATH
- Windows: Reinstall Python with "Add to PATH" checked
- macOS/Linux: Use `python3` instead of `python`

### Problem: "pip is not recognized"
**Solution**: pip not installed
```bash
# Windows
python -m ensurepip --upgrade

# macOS/Linux
python3 -m ensurepip --upgrade
```

### Problem: "Permission denied"
**Solution**: Use user installation
```bash
pip install --user -r requirements.txt
```

### Problem: SSL Certificate Error
**Solution**: Update certificates
```bash
pip install --upgrade certifi
```

### Problem: "No module named 'pytrends'"
**Solution**: Install in correct environment
```bash
# Make sure virtual environment is activated
pip list  # Check installed packages
pip install pytrends
```

### Problem: Matplotlib not displaying plots
**Solution**: Install backend
```bash
# Windows
pip install pyqt5

# macOS
brew install python-tk

# Linux
sudo apt-get install python3-tk
```

## 🚀 Running Different Modes

### 1. Interactive CLI Mode
```bash
python main.py
```
Follow the prompts to enter keywords and parameters.

### 2. Streamlit Dashboard
```bash
streamlit run streamlit_app.py
```
Opens in browser at `http://localhost:8501`

### 3. Programmatic Mode
```bash
python example_usage.py
```
Edit the file to uncomment specific examples.

## 🔄 Updating Dependencies

### Update All Packages
```bash
pip install --upgrade -r requirements.txt
```

### Update Specific Package
```bash
pip install --upgrade pytrends
```

### Check Outdated Packages
```bash
pip list --outdated
```

## 🌐 Network Configuration

### Behind a Proxy?
```bash
# Set proxy
set HTTP_PROXY=http://proxy.example.com:8080
set HTTPS_PROXY=http://proxy.example.com:8080

# Install with proxy
pip install --proxy http://proxy.example.com:8080 -r requirements.txt
```

### Firewall Issues?
Ensure these ports are open:
- Port 443 (HTTPS) - for Google Trends API
- Port 8501 (optional) - for Streamlit dashboard

## 📊 Testing the Installation

### Quick Test Script
Create `test_installation.py`:
```python
import sys
print(f"Python version: {sys.version}")

try:
    import pytrends
    print("✅ pytrends installed")
except ImportError:
    print("❌ pytrends not installed")

try:
    import pandas
    print("✅ pandas installed")
except ImportError:
    print("❌ pandas not installed")

try:
    import matplotlib
    print("✅ matplotlib installed")
except ImportError:
    print("❌ matplotlib not installed")

try:
    import seaborn
    print("✅ seaborn installed")
except ImportError:
    print("❌ seaborn not installed")

try:
    import sklearn
    print("✅ scikit-learn installed")
except ImportError:
    print("❌ scikit-learn not installed")

print("\n🎉 Installation test complete!")
```

Run it:
```bash
python test_installation.py
```

## 🎯 Next Steps

After successful installation:

1. ✅ Read [QUICKSTART.md](QUICKSTART.md) for first analysis
2. ✅ Check [TUTORIAL.md](TUTORIAL.md) to understand the code
3. ✅ Review [README.md](README.md) for full documentation
4. ✅ Try [example_usage.py](example_usage.py) for examples

## 💡 Tips

1. **Use virtual environments** to avoid dependency conflicts
2. **Keep packages updated** for security and features
3. **Check Python version** - some features require 3.8+
4. **Read error messages** carefully - they usually tell you what's wrong
5. **Google the error** if stuck - someone has likely solved it

## 📞 Getting Help

If you encounter issues:

1. Check this troubleshooting guide
2. Read error messages carefully
3. Search for the error on Google/Stack Overflow
4. Check package documentation
5. Verify Python and pip versions

## 🎉 Success!

If you see this after running `python main.py`:
```
🔗 Connecting to Google Trends API...
✅ Connected successfully!
```

You're all set! Start analyzing trends! 📊

---

**Installation complete! Happy analyzing! 🚀**
