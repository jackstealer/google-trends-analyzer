# Example Usage Script for Google Trends Analyzer
# This script demonstrates how to use the GoogleTrendsAnalyzer class programmatically

from main import GoogleTrendsAnalyzer

def example_single_keyword():
    """
    Example 1: Analyze a single keyword
    """
    print("\n" + "="*60)
    print("EXAMPLE 1: Single Keyword Analysis")
    print("="*60)
    
    analyzer = GoogleTrendsAnalyzer()
    
    # Fetch data for "Artificial Intelligence" in the last year
    analyzer.fetch_data(
        keywords=["Artificial Intelligence"],
        timeframe="today 12-m",
        geo=""  # Worldwide
    )
    
    # Clean and analyze
    analyzer.clean_data()
    analyzer.save_data()
    analyzer.perform_eda()
    analyzer.create_visualizations()
    
    # Create forecast
    analyzer.simple_forecast("Artificial Intelligence", days=30)
    
    print("\n✅ Example 1 completed!\n")


def example_multiple_keywords():
    """
    Example 2: Compare multiple keywords
    """
    print("\n" + "="*60)
    print("EXAMPLE 2: Multiple Keywords Comparison")
    print("="*60)
    
    analyzer = GoogleTrendsAnalyzer()
    
    # Compare programming languages
    analyzer.fetch_data(
        keywords=["Python", "JavaScript", "Java"],
        timeframe="today 5-y",
        geo=""
    )
    
    analyzer.clean_data()
    analyzer.save_data()
    analyzer.perform_eda()
    analyzer.create_visualizations()
    
    print("\n✅ Example 2 completed!\n")


def example_regional_analysis():
    """
    Example 3: Regional-specific analysis
    """
    print("\n" + "="*60)
    print("EXAMPLE 3: Regional Analysis")
    print("="*60)
    
    analyzer = GoogleTrendsAnalyzer()
    
    # Analyze "Cricket" in India
    analyzer.fetch_data(
        keywords=["Cricket"],
        timeframe="today 12-m",
        geo="IN"  # India
    )
    
    analyzer.clean_data()
    analyzer.save_data()
    analyzer.perform_eda()
    analyzer.create_visualizations()
    
    print("\n✅ Example 3 completed!\n")


def example_short_term_trend():
    """
    Example 4: Short-term trend analysis
    """
    print("\n" + "="*60)
    print("EXAMPLE 4: Short-term Trend Analysis")
    print("="*60)
    
    analyzer = GoogleTrendsAnalyzer()
    
    # Analyze recent trend for "ChatGPT"
    analyzer.fetch_data(
        keywords=["ChatGPT"],
        timeframe="today 3-m",
        geo="US"
    )
    
    analyzer.clean_data()
    analyzer.save_data()
    analyzer.perform_eda()
    analyzer.create_visualizations()
    analyzer.simple_forecast("ChatGPT", days=14)
    
    print("\n✅ Example 4 completed!\n")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("GOOGLE TRENDS ANALYZER - EXAMPLE USAGE")
    print("="*60)
    print("\nThis script demonstrates different use cases.")
    print("Uncomment the example you want to run.\n")
    
    # Uncomment one of the following to run:
    
    # example_single_keyword()
    # example_multiple_keywords()
    # example_regional_analysis()
    # example_short_term_trend()
    
    print("\n💡 TIP: Edit this file to uncomment and run specific examples.")
    print("Or run 'python main.py' for interactive mode.\n")
