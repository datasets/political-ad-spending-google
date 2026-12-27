Election ads shown through Google in the United States cost $1.27 billion in 2026, more than in the 2024 presidential election year ($842 million) and more than three times the 2022 midterms ($367 million). Weeks starting in October 2026 alone cost $488 million. The biggest advertiser of the year was not a party or a candidate but the prediction market Kalshi, at $124 million, about a tenth of the total. This dataset gives weekly and monthly spending on election ads for the 12 countries in Google's Political Ads Transparency Report, from January 2020 to the snapshot of 12 December 2026, and up to 25 top advertisers in each.

## What stands out

- **2026 was the biggest year yet.** US spending was $578 million in 2020, $367 million in 2022, $842 million in 2024 and $1.27 billion in 2026. The busiest week was the one starting 25 October 2026: $174 million from 3,372 advertisers. More advertisers took part too: 6,292 in 2026 against 4,375 in 2022.
- **Prediction markets became big election advertisers.** Kalshi spent $124 million on election ads in 2026, against less than $1 million in 2024; over the whole of 2020-2026 it is the largest US advertiser in the data, ahead of Biden for President ($100 million) and Donald J. Trump for President ($79 million). Blockratize Inc, the developer of the Polymarket platform, spent $24 million in 2026. Without the two, 2026 spending was still about $1.12 billion.
- **Presidential campaigns.** In 2020 Biden for President spent $82 million and Biden Victory Fund $16 million; Donald J. Trump for President spent $79 million and the Trump Make America Great Again Committee $37 million. In 2024 Harris Victory Fund spent $75 million, FF PAC $62 million and Harris for President $54 million; Donald J. Trump for President 2024 spent $32 million and Trump National Committee $28 million.
- **India.** Election ads in India cost 3.8 billion rupees in 2024, the general election year. The Bharatiya Janata Party accounts for 26% of all Indian spending since 2020, the government's Central Bureau of Communication 13% and the Indian National Congress 9%.

## Data

- `data/monthly-spend.csv`: spending by country and month, in the country's currency and in millions (716 rows).
- `data/weekly-spend.csv`: spending by country and week (Sunday to Saturday), with the number of advertisers that week (2,969 rows).
- `data/top-advertisers.csv`: up to 25 of the biggest advertisers in each country, January 2020 to December 2026, with their spending and share of the country's total (293 rows; South Africa has 18).

Weeks run Sunday to Saturday and are counted in the month (and year) they start in, so "October" includes a week that ends in early November. Advertiser counts are advertisers with positive reported spending that week.

Countries: the United States, India, the United Kingdom, Australia, New Zealand, Israel, Taiwan, Brazil, Argentina, Chile, Mexico and South Africa. Each country's spending is in its own currency, as Google reports it; amounts are not converted.

## Caveats

- **Only "election ads" served through Google's advertising services.** The figures cover ads that Google classes as election ads and whose advertisers it verified, shown on Google Search, YouTube and partner sites. They exclude other platforms such as Meta and television, and issue ads that do not mention a candidate, party or election may not count. Kalshi's and Polymarket's ads appear because Google classed them as election ads.
- **Coverage starts and stops at different dates.** The data start in January 2020 for the United States, India and the United Kingdom. Google keeps an ad's data for seven years after its last impression, and the file holds little for 2018-2019 (US spending of $0.5 million in 2018 and $46 million in 2019, much of it in December), so those years are left out. Other countries have their first recorded spending later (Brazil November 2021, Argentina September 2022, Chile October 2023, Mexico January 2024 and so on). Brazil's series ends in April 2024 and Taiwan's in December 2023, when Google stopped carrying election ads there. The European Union is not included: Google discontinued its EU political ads report in September 2025 and the EU columns are empty. December 2026 is incomplete.
- **Google revises who spent what.** By 26 December 2026 it had moved most of the spending shown here under Movimiento Ciudadano, the top advertiser in Mexico, to another advertiser, Nauka Comunicacion Estrategica, so treat that ranking with care.
- **Amounts are rounded by Google.** Google reports each advertiser's weekly spending rounded (in the United States to the nearest $100), so small amounts may show as zero.

## Source and licence

Google, [Political Advertising Transparency Report](https://adstransparency.google.com/political), data bundle [google-political-ads-transparency-bundle.zip](https://storage.googleapis.com/political-csv/google-political-ads-transparency-bundle.zip) (file `google-political-ads-advertiser-weekly-spend.csv`), data updated 12 December 2026 12:03 Pacific time, retrieved 12 December 2026.

Terms: the bundle and its README state no licence. Google's Ads Transparency Center Additional Terms (https://adstransparency.google.com/terms) limit use to information or research purposes and say "you will not sell or monetize any part of the Ads Transparency Center, or any of the information or content within it". The tables here are sums computed from the bundle; they are offered for information and research, with credit to the Google Political Ads Transparency Report, and are not to be sold.

## Upkeep

Frozen snapshot of the data published on 12 December 2026. Google updates the report every week; this copy does not update. The bundle's README and update stamp are kept in the repository's `archive/` folder (the full bundle, 316 MB, is not stored; its checksum is), and `scripts/build.py` rebuilds the tables from the weekly-spend file.
