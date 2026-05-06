# Amazon CLI Product Scraper

## Description
A Python command-line tool that extracts product details from Amazon product pages.

## Features
- Extracts product price
- Extracts product description
- Extracts main product image URL
- Handles CAPTCHA detection
- Graceful error handling
- Optional JSON output

## Requirements
- Python 3.x

## Install
```bash
pip install -r requirements.txt
```

## Usage
```bash
python scraper.py "<amazon-product-url>"
```

## JSON Output
```bash
python scraper.py "<amazon-product-url>" --json
```