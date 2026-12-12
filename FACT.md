# Fact check: political-ad-spending-google

Claims to check: README lede, "What stands out", caveats, `description` and the view (title, annotations) against `data/*.csv`.

Recompute from the source: download the bundle (URL in `archive/sources.json`), unzip `google-political-ads-advertiser-weekly-spend.csv`, run `python3 scripts/build.py <that file>`. The bundle changes weekly, so expect small differences from the 12 December 2026 snapshot; the checksum of the file used is in `archive/sources.json`.

Cross-check: Google's Ads Transparency Center (https://adstransparency.google.com/political?region=US) shows advertiser totals, e.g. Kalshi Inc.
