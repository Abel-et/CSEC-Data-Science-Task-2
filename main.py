import json
import os
from src.stat_engine import StatEngine
from src.monte_carlo import simulate_crashes

def run_analysis():
    engine = StatEngine()
    
    # 1. Load the Mock Salary Data
    data_path = 'data/sample_salaries.json'
    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found. Please create it first.")
        return

    with open(data_path, 'r') as f:
        salaries = json.load(f)

    # 2. Run Statistical Engine Analysis
    print("--- Startup Salary Analysis ---")
    print(f"Mean Salary:   ${engine.get_mean(salaries):,.2f}")
    print(f"Median Salary: ${engine.get_median(salaries):,.2f}")
    print(f"Std Deviation: ${engine.get_standard_deviation(salaries):,.2f}")
    
    outliers = engine.get_outliers(salaries, threshold=2)
    print(f"Outliers Found: {len(outliers)}")
    print("-" * 30)

    # 3. Run Monte Carlo Simulation (Law of Large Numbers)
    print("\n--- Server Crash Simulation ---")
    days_to_test = [10, 100, 1000, 10000]
    
    for days in days_to_test:
        prob = simulate_crashes(days)
        print(f"Days: {days:<6} | Simulated Prob: {prob:.4f} (Target: 0.0450)")

if __name__ == "__main__":
    run_analysis()
