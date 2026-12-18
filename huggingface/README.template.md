---
license: cc-by-4.0
language:
- en
pretty_name: Crypto Theft Database
size_categories:
- n<1K
tags:
- tabular
- cryptocurrency
- blockchain
- security
- hacks
- finance
configs:
- config_name: incidents
  data_files: "data/incidents.csv"
  default: true
- config_name: iphone_flaws
  data_files: "data/iphone-flaws.csv"
---

# Crypto Theft Database

@@N@@ major thefts of crypto assets from 2011 to @@MONTH@@: who was robbed, how it was done, how much was lost, how much came back, and at least two public sources for every case.

Reported losses add up to $@@LOST@@ billion at the time of each theft; $@@BACK@@ billion is publicly reported as returned.

This copy follows the GitHub repository, which is updated every Monday. Last change: @@DATE@@.

- GitHub: https://github.com/czblabs/crypto-theft-database
- Kaggle: https://www.kaggle.com/datasets/czbweb3/crypto-theft-database
- Case pages, with the story and notes on each amount: https://czb.com/en/hacks.html
- The same cases as JSON from the CZB News API: https://news.czb.com/en/api
- News items on new cases and updates (in Chinese): https://news.czb.com/topic/security
- Publisher: CZB, https://czb.com/en/

## Load it

```python
from datasets import load_dataset

ds = load_dataset("czbweb3/crypto-theft-database", split="train")
```

`data/incidents.json` has the same cases, with `chains` and `sources` as lists and empty values as `null`. In the CSV, `chains` are separated by "; " and `sources` by spaces.

## iPhone flaws

The second part, `iphone_flaws`, is not a list of thefts. It lists the iOS flaws and attack kits behind thefts from iPhone wallets: affected versions, whether opening a web page is enough, whether Apple has fixed it, whether anyone is known to have been robbed, what to do, and the sources. It follows https://czb.com/en/hacks/iphone.html. No attack code or attack steps.

```python
flaws = load_dataset("czbweb3/crypto-theft-database", "iphone_flaws", split="train")
```

`data/iphone-flaws.json` also has what to do for each iOS version, what security firms found out about who runs the attack kits, the wallet apps their reports name, and claims without evidence. Field meanings are in the GitHub README.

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

## What counts

Someone moved another party's assets without permission. Bankruptcies, exit scams, Ponzi schemes and price crashes are left out. When sources disagree on an amount, the case page says which one is used and why.

## Limits

- The list is not complete. Small, undisclosed and very recent thefts may be missing.
- 2026 includes many cases of one or two million dollars; earlier years are mostly large cases. Compare years only for cases above $10 million.
- Cases added automatically that no editor has read yet are not in these files.

## How it was compiled

Cases come from public reports: statements by the victims, court and agency documents, security firms and news media. The reports used are listed in `sources`. Corrections go to GitHub first.

`attribution` repeats what an agency, a firm or the victim said, and names who said it. A charge or an allegation is not a conviction.

## Cite

```bibtex
@misc{czb_crypto_theft_database,
  author = {{CZB}},
  title  = {Crypto Theft Database},
  year   = {2026},
  url    = {https://czb.com/en/hacks.html}
}
```

## Corrections

Open an issue on GitHub with a source, or write to editor@czb.com.

## License

CC BY 4.0. Use it for anything, with credit to CZB and a link to https://czb.com/en/hacks.html. The linked reports belong to their publishers.
