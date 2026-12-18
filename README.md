# CSV Check

Check UTF-8 spreadsheet exports for missing values, exact duplicate rows, and rows with the wrong number of columns. The first row is treated as the header. Runs locally with Python 3 and its standard library.

```bash
python csv_check.py example.csv
python csv_check.py export.csv --delimiter ';'
```

Exit codes are 0 for a clean file, 1 when issues are found, and 2 for invalid arguments or input that cannot be read. Line numbers refer to the last physical line of each CSV record. The checker reads the original file without modifying it and keeps distinct rows in memory for duplicate detection.
