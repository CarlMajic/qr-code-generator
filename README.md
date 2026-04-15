# QR Code Generator

Generates QR codes from URLs and saves them as PNG files. Built for tagging scenic inventory pieces with links to their Google Sites info pages.

QR codes are generated locally — no third-party service, no expiration, no subscription required.

## Requirements

- [Python 3.8+](https://www.python.org/downloads/) — during install, check **"Add Python to PATH"**

## Setup

Do this once after installing Python:

```
pip install -r requirements.txt
```

## Usage

```
python generate_qr.py
```

You will be prompted for:
1. **URL** — the full Google Sites page URL (e.g. `https://sites.google.com/...`)
2. **Filename** — what to name the output file (e.g. `spray_booth` or `spray_booth.png`)

The QR code will be saved to the `output/` folder in the project directory.

## Notes

- Output files are PNG format
- High error correction is enabled — up to 30% of the QR code can be damaged and it will still scan
- The `output/` folder is not tracked by git — generated images stay local
