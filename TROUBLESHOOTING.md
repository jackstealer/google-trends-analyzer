# 🔧 Troubleshooting Guide

## ✅ Issue Fixed: TypeError with Retry

**Error Message:**
```
TypeError: Retry.__init__() got an unexpected keyword argument 'method_whitelist'
```

**Solution:** This has been fixed in the latest version of main.py. The issue was with incompatible retry parameters in the TrendReq initialization.

**What was changed:**
- Removed `timeout`, `retries`, and `backoff_factor` parameters from TrendReq
- Using simple initialization: `TrendReq(hl='en-US', tz=360)`

## 🐛 Common Issues & Solutions

### 1. Rate Limit Error

**Error:**
```
ResponseError: The request failed: Google returned a response with code 429
```

**Solution:**
- Google Trends has rate limits
- Wait 1-2 minutes between requests
- Don't make too many requests in a short time
- Try again after waiting

### 2. No Data Available

**Message:**
```
⚠️  No interest over time data available for these keywords.
```

**Reasons:**
- Keyword has very low search volume
- Invalid keyword or typo
- Timeframe/region combination has no data

**Solutions:**
- Try popular keywords: "Python", "COVID", "iPhone"
- Use different timeframe: "today 12-m" instead of "today 1-m"
- Try worldwide region (leave empty) instead of specific country
- Check spelling of keywords

### 3. Import Errors

**Error:**
```
ModuleNotFoundError: No module named 'pytrends'
```

**Solution:**
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install pytrends pandas numpy matplotlib seaborn scikit-learn
```

### 4. Connection Timeout

**Error:**
```
ConnectionError: HTTPSConnectionPool
```

**Solutions:**
- Check internet connection
- Check if firewall is blocking Python
- Try using a VPN if Google Trends is blocked
- Wait and try again later

### 5. Matplotlib Display Issues

**Error:**
```
UserWarning: Matplotlib is currently using agg, which is a non-GUI backend
```

**Solution:**
This is not an error! The plots are being saved to files correctly. If you want to display plots:

```python
# Add this before plt.savefig()
plt.show()
```

### 6. Permission Denied (Windows)

**Error:**
```
PermissionError: [Errno 13] Permission denied: 'data/cleaned_data.csv'
```

**Solutions:**
- Close Excel or any program that has the CSV file open
- Run terminal as Administrator
- Check folder permissions

### 7. Unicode Errors (Windows)

**Error:**
```
UnicodeEncodeError: 'charmap' codec can't encode character
```

**Solution:**
Add encoding parameter:
```python
df.to_csv('file.csv', encoding='utf-8-sig', index=False)
```

### 8. Empty Related Queries

**Message:**
```
⚠️  Could not fetch related topics: list index out of range
```

**Explanation:**
- This is normal for some keywords
- Not all keywords have related topics/queries
- The main analysis will still work
- This is a warning, not an error

## 🧪 Testing Your Installation

### Quick Test
```bash
python quick_test.py
```

### Full Diagnostic
```bash
python test_app.py
```

### Manual Test
```bash
python -c "from main import GoogleTrendsAnalyzer; print('Import successful')"
```

## 📋 Verification Checklist

Before running the application, verify:

- [ ] Python 3.8+ installed: `python --version`
- [ ] All packages installed: `pip list | grep pytrends`
- [ ] Internet connection working
- [ ] Folders exist: `data/` and `outputs/`
- [ ] No files are open in Excel or other programs
- [ ] Not behind a restrictive firewall

## 🔍 Getting Detailed Error Information

If you encounter an error, get more details:

```python
import traceback

try:
    # Your code here
    pass
except Exception as e:
    print(f"Error: {e}")
    traceback.print_exc()
```

## 💡 Best Practices

1. **Wait Between Requests**: Don't run the script multiple times quickly
2. **Use Popular Keywords**: Test with well-known terms first
3. **Start Simple**: Use single keyword before trying multiple
4. **Check Outputs**: Verify files are created in data/ and outputs/
5. **Read Messages**: The application provides helpful warnings and tips

## 🆘 Still Having Issues?

If none of these solutions work:

1. **Check Python Version**
   ```bash
   python --version
   ```
   Should be 3.8 or higher

2. **Reinstall Dependencies**
   ```bash
   pip uninstall pytrends pandas numpy matplotlib seaborn scikit-learn
   pip install -r requirements.txt
   ```

3. **Try Virtual Environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   
   pip install -r requirements.txt
   python main.py
   ```

4. **Check pytrends Version**
   ```bash
   pip show pytrends
   ```
   Should be version 4.9.0 or higher

5. **Update pip**
   ```bash
   python -m pip install --upgrade pip
   ```

## 📞 Error Reporting

When reporting an error, please include:

1. Full error message and traceback
2. Python version: `python --version`
3. Operating system (Windows/macOS/Linux)
4. What you were trying to do
5. Output of: `pip list`

## ✅ Success Indicators

You'll know it's working when you see:

```
🔗 Connecting to Google Trends API...
✅ Connected successfully!

📊 GOOGLE TRENDS SEARCH ANALYSIS
============================================================

🔍 Enter keyword(s) (comma-separated for multiple): 
```

And after running:
- CSV files appear in `data/` folder
- PNG images appear in `outputs/` folder
- No red error messages (warnings in yellow are OK)

---

**Most issues are resolved by:**
1. Waiting 1-2 minutes (rate limit)
2. Reinstalling packages
3. Using popular keywords
4. Checking internet connection

**The application is now working correctly! 🎉**
