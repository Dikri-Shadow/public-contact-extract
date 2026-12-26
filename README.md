<p align="center"><img src="assets/logo.svg" alt="Public Contact Extract logo" width="96"></p>

# Public Contact Extract

Extract publicly listed WhatsApp, Instagram, and email contacts from page text, each with its source line.

![License: MIT](https://img.shields.io/badge/license-MIT-2A9D8F?style=flat-square) ![Python 3](https://img.shields.io/badge/Python-3-16324F?style=flat-square) ![No dependencies](https://img.shields.io/badge/dependencies-none-2A9D8F?style=flat-square)

## Features

- Extracts WhatsApp numbers, Instagram handles, and email addresses from local text or HTML files.
- Every contact carries the source line number where it was found, so results can be re-checked.
- Indonesian WhatsApp normalization for +62 and 08 formats, including `(+62) 812-...`.
- Only plausible mobile numbers are accepted, so order numbers, landlines, and trailing digits such as a year are not misread as WhatsApp numbers.
- Contacts that are not written down are reported as not found, never invented.
- Python 3 standard library only, with unit tests.

## Usage

```bash
python3 extractor.py contoh.html
python3 extractor.py contoh.html --json
python3 -m unittest -v
```

`contoh.html` contains fictional sample data, labeled as an example.

## How it works

The tool scans the file line by line with pattern matching, normalizes Indonesian phone numbers, deduplicates results, and attaches the line number of each match as provenance.

## Limitations

It only reads local text or HTML files. It does not fetch pages from the internet and does not run JavaScript, so contacts rendered only by scripts will be missed.

Use it only for contacts a business has published to be reached at. Respect refusals, and do not use it for spam or mass collection of personal data.

## License

MIT. See [LICENSE](LICENSE).
