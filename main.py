
import runpy

print("================================")
print(" FINANCIAL STOCK ANALYSIS")
print("================================")

print("\nSTEP 1: DATA COLLECTION")
runpy.run_path("Data collection main.py")

print("\nSTEP 2: DATA CLEANING")
runpy.run_path("Data cleaning main.py")

print("\nSTEP 3: BASIC ANALYSIS")
runpy.run_path("Basic_Analysis main.py")

print("\nSTEP 4: RETURNS ANALYSIS")
runpy.run_path("Return Analysis main.py")

print("\nSTEP 5: MOVING AVERAGE")
runpy.run_path("Moving_average main.py")

print("\nSTEP 6: TREND ANALYSIS")
runpy.run_path("Trend_analysis main.py")

print("\nSTEP 7: VISUALIZATION")
runpy.run_path("Visualization main.py")

print("\n================================")
print(" PROJECT COMPLETED SUCCESSFULLY!")
print("================================")

