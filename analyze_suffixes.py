from pathlib import Path
import time

start_time = time.perf_counter()

# Current directory
directory = Path.cwd()

print("Starting suffix analysis...")
print(f"Scanning directory: {directory}")

small_suffixes = set()
large_suffixes = set()

for file in directory.rglob("*"):
    if file.is_file():
        for suffix in file.suffixes:
            if len(suffix) > 8:
                large_suffixes.add(suffix)
            else:
                small_suffixes.add(suffix)

print("Writing results...")

with open('large_suffixes.txt', 'w') as file:
    suffixes_ordered_by_len = sorted(large_suffixes, key=len)
    for suffix in suffixes_ordered_by_len:
        file.write(str(suffix))
        file.write("\n")

with open('small_suffixes.txt', 'w') as file:
    suffixes_ordered_by_len = sorted(small_suffixes, key=len)
    for suffix in suffixes_ordered_by_len:
        file.write(str(suffix))
        file.write("\n")

print("Saved: small_suffixes.txt")
print("Saved: large_suffixes.txt")

end_time = time.perf_counter()
execution_time = end_time - start_time

print(f"Execution completed in {execution_time:.2f} seconds.")
