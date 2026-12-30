
import subprocess
import sys

print("Step 1: Converting CSV files to JSON...")
subprocess.run(
    [sys.executable, "convert.py"],
    check=True
)

print("\nStep 2: Generating printable booklet...")
subprocess.run(
    [sys.executable, "generate_booklet.py"],
    check=True
)

print("\nBooklet generated successfully!")

