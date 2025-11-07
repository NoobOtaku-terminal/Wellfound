# OLX Car Cover Scraper

Simple Python script to search and display car cover listings from OLX India.

## Requirements

- Python 3.7+
- beautifulsoup4
- curl (command-line tool)

## Installation

```bash
pip install beautifulsoup4

# Make sure curl is installed
curl --version
```

## Usage

```bash
# Basic search
python olx_car_cover_scraper.py

# Limit results
python olx_car_cover_scraper.py --max-rows 10

# Different search
python olx_car_cover_scraper.py --query "laptop"

# Save HTML
python olx_car_cover_scraper.py --dump-html output.html

# Verbose output
python olx_car_cover_scraper.py -v
```

## Output

```
Title                              | Description                  | Price
-----------------------------------+------------------------------+----------
Car Cover for Renault Kwid...     | N/A                          | ₹ 2,500
ScorpioN 2023 waterproof Body...  | N/A                          | ₹ 2,500
```

# Save raw JSON response

python olx_car_cover_scraper.py --dump-html output.json

Title | Description | Price
-----------------------------------+------------------------------+----------
Car Cover for Renault Kwid... | N/A | ₹ 2,500
ScorpioN 2023 waterproof Body... | N/A | ₹ 2,500

```

```
