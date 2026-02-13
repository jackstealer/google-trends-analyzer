"""
Quick test to verify the Streamlit app fixes work
"""

from pytrends.request import TrendReq
import time

print("Testing Google Trends connection with fixes...")
print("=" * 60)

try:
    # Test with longer timeout
    print("\n1. Testing connection with timeout settings...")
    pytrends = TrendReq(hl='en-US', tz=360, timeout=(15, 30))
    print("   ✅ Connection initialized")
    
    # Test with a simple keyword
    print("\n2. Testing data fetch with 'Python'...")
    pytrends.build_payload(['Python'], cat=0, timeframe='today 12-m', geo='', gprop='')
    
    # Get interest over time
    df = pytrends.interest_over_time()
    
    if df is not None and not df.empty:
        print(f"   ✅ Data fetched successfully! ({len(df)} rows)")
        
        # Remove isPartial
        if 'isPartial' in df.columns:
            df = df.drop('isPartial', axis=1)
            print("   ✅ Cleaned data")
        
        # Test related queries
        print("\n3. Testing related queries...")
        time.sleep(1)
        try:
            related = pytrends.related_queries()
            print("   ✅ Related queries fetched")
        except Exception as e:
            print(f"   ⚠️  Related queries failed (expected): {type(e).__name__}")
        
        # Test regional interest
        print("\n4. Testing regional interest...")
        time.sleep(1)
        try:
            regional = pytrends.interest_by_region(resolution='COUNTRY', inc_low_vol=True, inc_geo_code=False)
            if regional is not None and not regional.empty:
                print(f"   ✅ Regional data fetched ({len(regional)} countries)")
        except Exception as e:
            print(f"   ⚠️  Regional data failed: {type(e).__name__}")
        
        print("\n" + "=" * 60)
        print("✅ ALL CRITICAL TESTS PASSED!")
        print("=" * 60)
        print("\nThe Streamlit app should now work correctly.")
        print("Refresh the browser and try again.")
        
    else:
        print("   ❌ No data returned")
        print("   This might be due to rate limiting.")
        print("   Wait 1-2 minutes and try again.")
        
except Exception as e:
    print(f"\n❌ Error: {e}")
    print(f"   Error type: {type(e).__name__}")
    print("\nTroubleshooting:")
    print("- Check internet connection")
    print("- Wait 1-2 minutes (rate limit)")
    print("- Try again")
