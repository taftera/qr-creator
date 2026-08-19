# QR Creator

Generate a QR code image from a URL. The output file is named after the
URL's domain, with dots replaced by dashes (e.g. `www.example.com` becomes
`www-example-com.png`).

## Setup

1. Create a virtual environment:

   ```bash
   python3 -m venv venv
   ```

2. Install the dependencies:

   ```bash
   ./venv/bin/pip install -r requirements.txt
   ```

## Usage

```bash
./venv/bin/python qr_creator.py "https://www.example.com/some/path"
```

This saves `qr-codes/www-example-com.png` (the folder is created automatically).

To save the QR code somewhere else, use `-o`:

```bash
./venv/bin/python qr_creator.py "https://www.example.com" -o ./codes
```
