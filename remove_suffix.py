import csv
import datetime
import time
from pathlib import Path

import helpers

start_time = time.perf_counter()

# Current directory
directory = Path.cwd()

print("Starting file rename process...")
print(f"Scanning directory: {directory}")

valid_suffixes = helpers.read_file_to_list("small_suffixes.txt")

renamed_files = []
renamed_files_count = 0

# Iterates through all files in all subdirectories
for file in directory.rglob("*"):
    if file.is_file():
        # print(f"file: {file}")
        file_name = file.name
        # print(f"file_name: {file_name}")

        for suffix in file.suffixes:
            # print(f"suffix: {suffix}")
            if suffix not in valid_suffixes:
                new_file_name = file_name.replace(suffix, "")
                # print(f"new_file_name: {new_file_name}")
                new_file_path = file.with_name(new_file_name)
                # print(f"new_file_path: {new_file_path}")
                renamed_files.append(
                    {
                        "original_file_path": file,
                        "new_file_path": new_file_path,
                        "suffix_removed": suffix,
                    }
                )
                file.rename(new_file_path)
                renamed_files_count += 1

csv_header = ["original_file_path", "new_file_path", "suffix_removed"]
current_datetime_str = datetime.datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
csv_file = f"renamed_files_{current_datetime_str}.csv"

with open(csv_file, "w") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=csv_header)
    writer.writeheader()
    writer.writerows(renamed_files)

# for file in renamed_files:
#     for key, value in file.items():
#         print(f"{key}: {value}")

print(f"Successfully renamed {renamed_files_count:,} files.")
print(f"Log saved to '{csv_file}'.")

end_time = time.perf_counter()
execution_time = end_time - start_time

print(f"Execution completed in {execution_time:.2f} seconds.")
