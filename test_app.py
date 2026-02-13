# Test script to diagnose issues with the Google Trends Analyzer

import sys
print("=" * 60)
print("GOOGLE TRENDS ANALYZER - DIAGNOSTIC TEST")
print("=" * 60)

# Test 1: Python version
print("\n1. Testing Python version...")
print(f"   Python version: {sys.version}")
if sys.version_info >= (3, 8):
    print("   ✅ Python version is compatible")
else:
    print("   ❌ Python version too old. Need 3.8+")

# Test 2: Import packages
print("\n2. Testing package imports...")
packages = {
    'pytrends': 'pytrends',
    'pandas': 'pandas',
    'numpy': 'numpy',
    'matplotlib': 'matplotlib.pyplot',
    'seaborn': 'seaborn',
    'sklearn': 'sklearn.linear_model'
}

all_imports_ok = True
for name, module in packages.items():
    try:
        __import__(module)
        print(f"   ✅ {name} imported successfully")
    except ImportError as e:
        print(f"   ❌ {name} import failed: {e}")
        all_imports_ok = False

# Test 3: Create directories
print("\n3. Testing directory creation...")
import os
try:
    os.makedirs('data', exist_ok=True)
    os.makedirs('outputs', exist_ok=True)
    print("   ✅ Directories created successfully")
except Exception as e:
    print(f"   ❌ Directory creation failed: {e}")

# Test 4: Test pytrends connection
print("\n4. Testing Google Trends API connection...")
try:
    from pytrends.request import TrendReq
    pytrends = TrendReq(hl='en-US', tz=360, timeout=(10, 25))
    print("   ✅ API connection initialized")
    
    # Try a simple query
    print("\n5. Testing simple data fetch...")
    pytrends.build_payload(['Python'], cat=0, timeframe='today 1-m', geo='', gprop='')
    df = pytrends.interest_over_time()
    
    if df is not None and not df.empty:
        print(f"   ✅ Data fetched successfully ({len(df)} rows)")
    else:
        print("   ⚠️  No data returned (this might be normal for some keywords)")
        
except Exception as e:
    print(f"   ❌ API test failed: {e}")
    print(f"   Error type: {type(e).__name__}")
    import traceback
    print("\n   Full error traceback:")
    traceback.print_exc()

# Test 6: Test matplotlib
print("\n6. Testing matplotlib...")
try:
    import matplotlib.pyplot as plt
    plt.figure(figsize=(10, 6))
    plt.plot([1, 2, 3], [1, 2, 3])
    plt.savefig('outputs/test_plot.png')
    plt.close()
    print("   ✅ Matplotlib working correctly")
    print("   ✅ Test plot saved to outputs/test_plot.png")
except Exception as e:
    print(f"   ❌ Matplotlib test failed: {e}")

# Summary
print("\n" + "=" * 60)
print("DIAGNOSTIC TEST COMPLETE")
print("=" * 60)

if all_imports_ok:
    print("\n✅ All basic tests passed!")
    print("\nIf you're still experiencing issues, please run:")
    print("   python main.py")
    print("\nAnd share the exact error message you receive.")
else:
    print("\n❌ Some tests failed. Please install missing packages:")
    print("   pip install -r requirements.txt")

print("\n")
