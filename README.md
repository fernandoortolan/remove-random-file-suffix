# File Suffix Cleaner

A simple Python utility to analyze and remove unexpected suffixes appended to filenames.

For example, if your files look like this:

```
photo.png.kSvtWR4sji030JF0qjQ9
document.pdf.7Hsd83Jd9L
image.jpg.ABC123XYZ
```

the tool restores them to:

```
photo.png
document.pdf
image.jpg
```

The project consists of two main scripts:

* **analyze_suffixes.py** – Scans all files recursively and exports the detected suffixes for inspection.
* **remove_suffix.py** – Removes unwanted suffixes from filenames and generates a CSV log containing every renamed file.

## How it works

### Step 1 – Analyze suffixes

Run:

```bash
python analyze_suffixes.py
```

The script recursively scans the current directory (or another directory if you change the `Path()` value in the script).

All detected suffixes are separated into two files:

* **small_suffixes.txt** – suffixes with **8 characters or fewer**
* **large_suffixes.txt** – suffixes with **more than 8 characters**

Both files are sorted by suffix length, making it easy to review the results before performing any file renaming.

Example:

```
small_suffixes.txt
------------------
.txt
.png
.jpg
.pdf

large_suffixes.txt
------------------
.kSvtWR4sji030JF0qjQ9
.7Hsd83Jd9L
.ABC123XYZ
```

Review these files to ensure the detected suffixes match your expectations.

---

### Step 2 – Remove unwanted suffixes

Run:

```bash
python remove_suffix.py
```

The script recursively scans all files and removes every suffix that is **not listed in ****`small_suffixes.txt`**.

Each renamed file is recorded in a CSV log, for example:

```
renamed_files_2026_07_10_15_32_18.csv
```

The CSV contains:

* original file path
* new file path
* removed suffix

This log can be used to audit the changes or restore the original filenames if necessary.

## Directory scanned

By default, both scripts scan the current working directory:

```python
directory = Path.cwd()
```

If desired, change it to any directory:

```python
directory = Path("/path/to/your/files")
```

## Example

Before:

```
photo.png.kSvtWR4sji030JF0qjQ9
invoice.pdf.KLm8sQx12
notes.txt
```

After:

```
photo.png
invoice.pdf
notes.txt
```

## Requirements

* Python 3.10+
* No third-party dependencies

## License

MIT
