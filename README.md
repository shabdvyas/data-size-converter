# Data Size Converter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Convert data sizes between bits, bytes, KB, MB, GB, TB and PB.

## Features
- Converts between B, KB, MB, GB, TB, PB and bits (1024-based)
- Human-readable formatting (e.g. 1536 bytes → 1.50 KB)
- One-shot CLI mode: `python3 data_size_converter.py 1024 B KB`
- Interactive mode with input validation, plus `--demo`

## How to Run
```bash
python3 data_size_converter.py --demo
python3 data_size_converter.py 1024 B KB
python3 data_size_converter.py 1.5 GB MB
python3 data_size_converter.py
```

## Example output
```
Data Size Converter - demo
  1024 B = 1.00 KB
  1.5 GB = 1536.00 MB
  8 bits = 1.00 B
  1048576 B = 1.00 MB
  1536 bytes = 1.50 KB
```

## Author
Shabd Vyas
