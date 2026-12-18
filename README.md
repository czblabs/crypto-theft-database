# Crypto Theft Database

Major thefts of crypto assets since 2011: who was robbed, how it was done, how much was lost, how much came back, and at least two public sources for every case.

[中文说明](README.zh-CN.md) · [Browse the cases](https://czb.com/en/hacks.html) · [2026 report](https://czb.com/en/hacks/report-2026.html)

<!-- table -->
| Year | Cases | Lost | Returned | Largest case |
|---|---:|---:|---:|---|
| 2026 | 68 | $8.83B | $463.4M | [Binance](https://czb.com/en/hacks/binance-2026.html) $6.34B |
| 2025 | 33 | $3.04B | $284.0M | [Bybit](https://czb.com/en/hacks/bybit-2025.html) $1.50B |
| 2024 | 37 | $2.07B | $190.1M | [DMM Bitcoin](https://czb.com/en/hacks/dmm-bitcoin-2024.html) $308.0M |
| 2023 | 27 | $1.49B | $211.1M | [Mixin Network](https://czb.com/en/hacks/mixin-network-2023.html) $200.0M |
| 2022 | 38 | $3.50B | $290.8M | [Ronin Network](https://czb.com/en/hacks/ronin-network-2022.html) $625.0M |
| 2021 | 31 | $2.18B | $641.2M | [Poly Network](https://czb.com/en/hacks/poly-network-2021.html) $611.0M |
| 2020 | 5 | $3.84B | $266.9M | [LuBian mining pool](https://czb.com/en/hacks/lubian-mining-pool-2020.html) $3.50B |
| 2019 | 7 | $151.9M | $2.7M | [Upbit](https://czb.com/en/hacks/upbit-2019.html) $41.5M |
| 2018 | 11 | $1.12B | $14.0M | [Coincheck](https://czb.com/en/hacks/coincheck-2018.html) $532.6M |
| 2017 | 4 | $94.3M | – | [NiceHash](https://czb.com/en/hacks/nicehash-2017.html) $63.9M |
| 2016 | 3 | $123.0M | $50.1M | [Bitfinex](https://czb.com/en/hacks/bitfinex-2016.html) $71.0M |
| 2015 | 1 | $5.2M | – | [Bitstamp](https://czb.com/en/hacks/bitstamp-2015.html) $5.2M |
| 2014 | 2 | $500.1M | $90K | [Mt. Gox](https://czb.com/en/hacks/mt-gox-2014.html) $500.0M |
| 2013 | 2 | $11K | – | [Bitcoin wallets for Android](https://czb.com/en/hacks/android-bitcoin-wallets-2013.html) $6K |
| 2012 | 2 | $250K | – | [Bitfloor](https://czb.com/en/hacks/bitfloor-2012.html) $250K |
| 2011 | 1 | – | – | [Mt. Gox](https://czb.com/en/hacks/mt-gox-2011.html) – |
| **All** | **272** | **$26.94B** | **$2.41B** | |
<!-- /table -->

Losses are in US dollars at the time of the theft. A year's number depends on how thoroughly that year was covered (see *Limits*).

## Files

| File | Content |
|---|---|
| `data/incidents.csv` | One row per case, UTF-8 |
| `data/incidents.json` | The same, with `chains` and `sources` as lists and empty values as `null` |
| `data/iphone-flaws.csv` | iPhone flaws and attack kits behind wallet thefts, one row per flaw; see *iPhone flaws* |
| `data/iphone-flaws.json` | The same flaws, plus what to do per iOS version, who runs the kits and the wallets named in the reports |

A scheduled job copies the current data from czb.com every Monday, and from here to [Hugging Face](https://huggingface.co/datasets/czbweb3/crypto-theft-database). [Kaggle](https://www.kaggle.com/datasets/czbweb3/crypto-theft-database) reads the two case files from this repository once a week.

## Also on CZB News

- **API:** the same cases as JSON from the [CZB News API](https://news.czb.com/en/api): `GET https://news.czb.com/wp-json/czbnews/v1/open/hacks?lang=en`, with filters for year, victim type, method and chain. A free key comes with a CZB account.
- **News:** when a case is added or changes, [CZB News](https://news.czb.com/) posts a short item. These items and other security news are collected in the [security topic](https://news.czb.com/topic/security) (in Chinese).

## Fields

| Field | Meaning |
|---|---|
| `date` | Day of the theft (UTC), `YYYY-MM-DD`, or `YYYY-MM` when the day is not known |
| `name` | The victim |
| `who` | Type of victim, see below |
| `how` | Way in, see below |
| `chains` | Blockchains the assets were taken from |
| `assets` | What was taken, when published |
| `loss_usd` | Loss in US dollars; empty when nobody has published a total |
| `recovered_usd` | US dollars reported as returned; empty when no amount was published, even if some money came back. Frozen funds that were not returned are not counted |
| `attribution` | Who did it, only where an agency, a firm or the victim said so publicly, and who says it |
| `page` | Case page with the story, what happened next and notes on the amount |
| `sources` | Links to the reports used |

**`who`**: `exchange`, `bridge` (cross-chain bridge), `defi` (DeFi protocol), `wallet` (wallet products and their users), `individual` (one holder), `service` (other company), `chain` (a blockchain or token).

**`how`**

| Value | Meaning |
|---|---|
| `key` | Private keys stolen |
| `signing` | Keys stayed safe, but a signer or signing system approved a manipulated transaction |
| `contract` | Bug in a smart contract |
| `oracle` | Price manipulation |
| `governance` | Hostile proposal or vote |
| `supply_chain` | Tampered software, device or website |
| `phishing` | Phishing and social engineering |
| `weak_key` | Keys or signatures made with weak randomness |
| `insider` | Someone inside |
| `unknown` | Cause not published |

## iPhone flaws

`data/iphone-flaws.csv` and `.json` follow [iPhone flaws used to steal crypto](https://czb.com/en/hacks/iphone.html). They are not theft cases: they list the iOS flaws and attack kits behind thefts from iPhone wallets, and how to be safe. No attack code or attack steps.

| Field (CSV) | Meaning |
|---|---|
| `key` | Short name |
| `name` | Name of the flaw or kit |
| `public` | Day it was made public |
| `needs` | `web`: opening a web page on an old system can be enough; `app`: a malicious app has to run on the phone first |
| `fixed` | `yes`: Apple fixed it; `said`: others say it is closed, Apple has not; `open`: no word of a fix |
| `versions` | iOS versions affected, as the finder or a security firm gives them |
| `way_in` | How a phone gets hit |
| `takes` | What it can reach |
| `fix` | Whether and where it was fixed |
| `stolen` | Whether anyone is known to have been robbed through it |
| `what_to_do` | What to do |
| `case` | Case page in this database, if there is one |
| `page` | The section on czb.com |
| `sources` | Links to the reports used, separated by spaces |

The JSON has the same flaws, with `sources` as a list, and also `by_ios` (what to do for each iOS version), `findings` (what security firms found out about who runs the kits), `wallets_named` (wallet apps those reports name; being named does not mean the app itself has a flaw) and `claims` (claims without evidence, and what the sources say).

## What counts

Someone moved another party's assets without permission. Bankruptcies, exit scams, Ponzi schemes and price crashes are left out. When sources disagree on an amount, the case page says which one is used and why.

## Limits

- The list is not complete. Small, undisclosed and very recent thefts may be missing.
- 2026 includes many cases of one or two million dollars; earlier years are mostly large cases. Compare years only for cases above $10 million.
- Cases added automatically that no editor has read yet are not in these files.

## Cite

> CZB, *Crypto Theft Database*, https://czb.com/en/hacks.html, accessed YYYY-MM-DD.

GitHub's "Cite this repository" button gives APA and BibTeX.

## Corrections

Open an issue with a source, or write to editor@czb.com.

## License

Data and text: [CC BY 4.0](LICENSE). Use it for anything, with credit to CZB and a link to https://czb.com/en/hacks.html. The linked reports belong to their publishers.
