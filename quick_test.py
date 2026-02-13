# Quick test to verify the application works

print("Testing Google Trends Analyzer...")
print("=" * 60)

try:
    from main import GoogleTrendsAnalyzer
    
    print("\n✅ Import successful")
    
    # Create analyzer instance
    analyzer = GoogleTrendsAnalyzer()
    print("✅ Analyzer initialized")
    
    # Test with a simple keyword
    print("\n📊 Testing with keyword 'Python'...")
    analyzer.fetch_data(['Python'], timeframe='today 1-m', geo='')
    
    if analyzer.interest_over_time_df is not None and not analyzer.interest_over_time_df.empty:
        print(f"✅ Data fetched successfully! ({len(analyzer.interest_over_time_df)} rows)")
        
        # Test cleaning
        analyzer.clean_data()
        print("✅ Data cleaned successfully")
        
        # Test saving
        analyzer.save_data()
        print("✅ Data saved successfully")
        
        print("\n" + "=" * 60)
        print("🎉 ALL TESTS PASSED!")
        print("=" * 60)
        print("\nYou can now run: python main.py")
    else:
        print("⚠️  No data returned. This might be due to rate limiting.")
        print("   Wait a minute and try again.")
        
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    print("\nPlease ensure all dependencies are installed:")
    print("  pip install -r requirements.txt")
