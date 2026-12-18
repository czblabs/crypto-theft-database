# 加密资产被盗事件库

2011 年以来的加密资产大额被盗案：谁被盗、怎么被盗、损失多少、追回多少，每起至少两个公开出处。

[English](README.md) · [在网站上查看](https://czb.com/hacks.html) · [2026 年报告](https://czb.com/hacks/report-2026.html)

<!-- table -->
| 年份 | 起数 | 损失 | 已归还 | 最大的一起 |
|---|---:|---:|---:|---|
| 2026 | 68 | $8.83B | $463.4M | [Binance](https://czb.com/hacks/binance-2026.html) $6.34B |
| 2025 | 33 | $3.04B | $284.0M | [Bybit](https://czb.com/hacks/bybit-2025.html) $1.50B |
| 2024 | 37 | $2.07B | $190.1M | [DMM Bitcoin](https://czb.com/hacks/dmm-bitcoin-2024.html) $308.0M |
| 2023 | 27 | $1.49B | $211.1M | [Mixin Network](https://czb.com/hacks/mixin-network-2023.html) $200.0M |
| 2022 | 38 | $3.50B | $290.8M | [Ronin Network](https://czb.com/hacks/ronin-network-2022.html) $625.0M |
| 2021 | 31 | $2.18B | $641.2M | [Poly Network](https://czb.com/hacks/poly-network-2021.html) $611.0M |
| 2020 | 5 | $3.84B | $266.9M | [LuBian mining pool](https://czb.com/hacks/lubian-mining-pool-2020.html) $3.50B |
| 2019 | 7 | $151.9M | $2.7M | [Upbit](https://czb.com/hacks/upbit-2019.html) $41.5M |
| 2018 | 11 | $1.12B | $14.0M | [Coincheck](https://czb.com/hacks/coincheck-2018.html) $532.6M |
| 2017 | 4 | $94.3M | – | [NiceHash](https://czb.com/hacks/nicehash-2017.html) $63.9M |
| 2016 | 3 | $123.0M | $50.1M | [Bitfinex](https://czb.com/hacks/bitfinex-2016.html) $71.0M |
| 2015 | 1 | $5.2M | – | [Bitstamp](https://czb.com/hacks/bitstamp-2015.html) $5.2M |
| 2014 | 2 | $500.1M | $90K | [Mt. Gox](https://czb.com/hacks/mt-gox-2014.html) $500.0M |
| 2013 | 2 | $11K | – | [Bitcoin wallets for Android](https://czb.com/hacks/android-bitcoin-wallets-2013.html) $6K |
| 2012 | 2 | $250K | – | [Bitfloor](https://czb.com/hacks/bitfloor-2012.html) $250K |
| 2011 | 1 | – | – | [Mt. Gox](https://czb.com/hacks/mt-gox-2011.html) – |
| **合计** | **272** | **$26.94B** | **$2.41B** | |
<!-- /table -->

损失按出事时的美元价值计算。各年收录的细致程度不同，见「局限」。

## 文件

| 文件 | 内容 |
|---|---|
| `data/incidents.csv` | 每起一行，UTF-8 |
| `data/incidents.json` | 内容相同，`chains` 和 `sources` 是列表，空值写成 `null` |
| `data/iphone-flaws.csv` | iPhone 钱包被盗背后的系统漏洞和攻击工具，每个一行，见「iPhone 漏洞」 |
| `data/iphone-flaws.json` | 同样的漏洞，另有各 iOS 版本该做什么、谁在用这些工具、报告里点名的钱包 |

每周一自动从 czb.com 同步一次，再同步到 [Hugging Face](https://huggingface.co/datasets/czbweb3/crypto-theft-database)；[Kaggle](https://www.kaggle.com/datasets/czbweb3/crypto-theft-database) 每周从这个仓库取一次两个案件文件。文件内容是英文，中文的经过写在网站的详情页里。

## 在 CZB 资讯上

- **接口**：同样的案件可以从 [CZB 资讯 API](https://news.czb.com/api) 按 JSON 取：`GET https://news.czb.com/wp-json/czbnews/v1/open/hacks`，能按年份、受害方类型、被盗方式和链筛选。登录 CZB 账号就能免费领密钥。
- **快讯**：新收录或有进展的案子，[CZB 资讯](https://news.czb.com/)会发一条快讯，和其他安全新闻一起收在[「安全事件」专题](https://news.czb.com/topic/security)。
- **词条**：数据里常见的说法，比如[私钥](https://news.czb.com/glossary/private-key)、[助记词](https://news.czb.com/glossary/seed-phrase)、[钓鱼攻击](https://news.czb.com/glossary/phishing)、[闪电贷](https://news.czb.com/glossary/flash-loan)，在 CZB 资讯的词条库里有解释。

## 字段

| 字段 | 含义 |
|---|---|
| `date` | 发生日期（UTC），`YYYY-MM-DD`；不知道哪一天的写 `YYYY-MM` |
| `name` | 受害方 |
| `who` | 受害方类型 |
| `how` | 怎么被盗 |
| `chains` | 涉及的链 |
| `assets` | 被盗的资产，有公开信息才写 |
| `loss_usd` | 损失（美元）；没有人公布总额的留空 |
| `recovered_usd` | 公开说过已归还的美元金额；空着表示没有公布金额，个别案子还了一部分但没说数目。冻结了但没归还的不算 |
| `attribution` | 谁干的；只有机构或当事方公开认定时才写，并写明是谁认定的 |
| `page` | 详情页（英文）；去掉地址里的 `/en` 就是中文页 |
| `sources` | 出处链接 |

**`who`**：`exchange` 交易所，`bridge` 跨链桥，`defi` DeFi 协议，`wallet` 钱包，`individual` 个人与大户，`service` 其他公司，`chain` 公链与代币。

**`how`**：`key` 私钥泄露，`signing` 签名环节被利用（私钥没丢，但签名的人或系统批准了被动过手脚的交易），`contract` 合约漏洞，`oracle` 价格操纵，`governance` 治理攻击，`supply_chain` 供应链与前端劫持，`phishing` 钓鱼与社工，`weak_key` 弱随机数，`insider` 内部人员，`unknown` 原因未公开。

## iPhone 漏洞

`data/iphone-flaws.csv` 和 `.json` 来自 [iPhone 盗币漏洞一览](https://czb.com/hacks/iphone.html)。它们不是被盗案件，列的是 iPhone 钱包被盗背后的系统漏洞和攻击工具，以及怎么防。不含攻击代码和攻击步骤。内容是英文。

| 字段（CSV） | 含义 |
|---|---|
| `key` | 简称 |
| `name` | 漏洞或工具的名字 |
| `public` | 公开的日期 |
| `needs` | `web`：旧系统打开网页就可能中招；`app`：手机里要先有恶意应用在运行 |
| `fixed` | `yes`：苹果修了；`said`：别人说已堵上，苹果没说；`open`：没有修复消息 |
| `versions` | 影响的 iOS 版本，按发现者或安全公司公布的写 |
| `way_in` | 怎么中招 |
| `takes` | 能拿到什么 |
| `fix` | 修好没有、在哪个版本修的 |
| `stolen` | 有没有已知的被盗 |
| `what_to_do` | 该做什么 |
| `case` | 本库里对应的案件页，没有就空着 |
| `page` | czb.com 上对应的段落 |
| `sources` | 出处链接，用空格隔开 |

JSON 里除了这些漏洞（`sources` 是列表），还有 `by_ios`（各 iOS 版本该做什么）、`findings`（安全公司查到的、谁在用这些工具）、`wallets_named`（这些报告点名的钱包应用；被点名不代表应用本身有漏洞）和 `claims`（还没有证据的说法，以及出处怎么说）。

## 收录标准

有人未经许可转走了别人的资产才算。破产、跑路、庞氏骗局和币价下跌不算。各家金额不一致时，详情页写明用了哪个、为什么。

## 局限

- 不是完整名单，金额小、没公开或刚发生的案子可能没有。
- 2026 年收了不少一两百万美元的案子，往年大多只收大案。跨年比较请只比 1,000 万美元以上的。
- 程序刚收录、编辑还没看过的案子，不在这些文件里。

## 引用

> CZB，《加密资产被盗事件库》，https://czb.com/hacks.html ，访问日期 YYYY-MM-DD。

## 更正

请提 issue 并附上出处，或写信到 editor@czb.com。

## 授权

数据和文字采用 [CC BY 4.0](LICENSE)：可以用于任何用途，注明 CZB 并链接 https://czb.com/hacks.html 。出处里的报道归原发布者所有。
