# Ep. 015 — The Binance hack (29 Oct 2026): where did the $6.3 billion go?

Information date: **30 December 2026**. Attribution language: "the FBI says / attributed to North Korea (TraderTraitor)". Nobody has been charged; no person is named as the thief.

## Sources

- **S1** Binance, "29 October 2026 Binance Security Incident: Initial Findings and Response Update" (Binance blog / Square, ~3 Nov 2026): https://www.binance.com/en/blog/community/3229153443759566763
- **S2** FBI public alert, 31 Oct 2026, "North Korea Responsible for $6 Billion+ Binance Attack" (TraderTraitor; with USSS and IRS-CI; 608 ETH + 19 BTC + 1 SOL addresses). Reported by Bloomberg Government, Korea Times, Cointelegraph (1 Nov 2026), BetaNews.
- **S3** TRM Labs investigation, 29 Oct 2026 (≈$6.36B, ten blockchains, from 20:05 UTC), as reported by Securities.io / Korea Times.
- **S4** Elliptic, Dr. Tom Robinson, "How North Korea is laundering the $6.4 billion stolen from Binance" (published 3 Nov 2026, last updated 14 Dec 2026): https://www.elliptic.co/insights/how-north-korea-is-laundering-the-6-4-billion-stolen-from-binance/
- **S5** Tether CEO Paolo Ardoino and Circle CEO Jeremy Allaire on X (30 Oct 2026), reported by CoinMarketCap Academy / Finance Magnates / ForkLog.
- **S6** Lookonchain posts on X, 8–15 Dec 2026 (Arkham entity "Binance Hacker 2"), reported by Cryptopolitan, CoinCentral, The Coin Republic (15 Dec 2026).
- **S7** Chainalysis, 2027 Crypto Crime Report — stolen funds chapter (17 Dec 2026), via TechFlow translation and CryptoSlate.
- **S8** Axios, "Binance halts trading after biggest-ever crypto hack" (29 Oct 2026); Yi He on X.
- **S9** CryptoSlate (Dec 2026): Binance said it covered affected customer assets on 12 Nov; last hack-related withdrawal restriction lifted 26 Nov. Wikipedia "2026 Binance hack": withdrawals resumed 1 Nov.
- **S10** Bybit hack, Feb 2025, ~$1.5B (previous record) — Wikipedia / FBI 2025.

## Facts (with source)

### How they got in (S1)
- June 2026: Engineer A (Wallets DevOps) downloaded a tampered Homebrew installation while looking for an AI coding tool. Detected; device replaced; credentials rotated. The team stayed exposed.
- Throughout 2026 Binance says it detected and prevented **57** suspected North Korea-linked cyber threats.
- September 2026: Engineer B approached on a job platform by someone posing as a "Project Director". First interview: video call with a purported HR representative (social media account with personal content to build trust). Second interview: in a chat app, someone claiming to be CEO of a fictitious company. Asked to download an "assignment" repository onto his **work computer**.
- The repository's setup script replaced a legitimate development component (pyenv) with a malicious one that connected to the attacker's server. The custom 0-day malware was not detected by endpoint protection.
- 20 Oct 2026: from Engineer B's machine, the attacker used an **internal AI tool** to take control of Engineers A and C. Engineer A had a **container deployment permission token**.
- 29 Oct 2026, 17:15–19:56: attacker logged into Engineer C's computer, used A's stolen credentials, deployed a container and ran a malicious script against the internal **wallet signing service**.

### The four hours (S1, S3, S4)
- 20:05–20:09 UTC: five hot wallets sent **233.46 million XRP** to an attacker address.
- Hot wallets on Solana and Optimism sent ~**970,500 SOL** and **44.2 million OP**. A hot wallet sent **18,270 BTC**.
- The attacker abused **EIP-7702**: via **50** signing transactions, they gave an attacker-controlled smart contract partial execution rights over a Binance hot wallet. These delegations lived on-chain, independent of Binance's withdrawal system: suspending withdrawals did not cancel them. The hot wallet used MPC, so no single key could revoke them immediately; Binance had to build a special revocation procedure.
- Final unauthorized transfer: **2,961.9 ETH at 23:56 UTC**. At **00:10 UTC 30 Oct**, Binance cleared the delegation. ~4 h 05 min from first outflow to clearing.
- Totals: Binance **$6.34B** impacted (S1); TRM **$6.36B**, ten blockchains (S3); Elliptic **$6.43B**, 11 blockchains (S4). Script uses "about six point three billion".
- Largest crypto theft on record, over four times Bybit's ~$1.5B (Feb 2025) (S10, S1 comparison widely reported).

### The race against the freeze (S4, S5, S1)
- $3.46B (54%) of the stolen value was **stablecoins** (S4).
- Tether froze USDT **37 minutes** after it arrived on Ethereum (S4). Tether: more than **1.567 billion USDT** frozen (S5). Circle froze **all 823 million USDC** (S4/S5). Ripple, World Liberty also froze.
- About **$786M** of stablecoins was converted before the freezes (S4): ~434M USDT swapped for ETH on DEXs; 234M USDT swapped to TRX on Tron.
- Total frozen or intercepted: **$2.85B** (S1) ≈ 44% (S4).
- Binance: trading/withdrawals halted; Yi He: "User funds are safe… Binance will cover all hacking losses." (S8). 98% of impacted token assets replenished by 31 Oct (S1); withdrawals resumed from 1 Nov; customers covered 12 Nov; last restriction lifted 26 Nov (S9).
- FBI, 31 Oct: North Korea responsible; "TraderTraitor"; observed converting stolen assets primarily into ETH; published 608 Ethereum, 19 Bitcoin and 1 Solana addresses; asked services to block them (S2).

### The laundering (S4)
- 30 Oct, 02:19 UTC: 684.6 million TRX sent in small amounts to hundreds of new addresses, eventually ~**7,700**. Six cross-chain bridges in 2.5 hours. Tron peak ~**1,300 transactions an hour** (about one every three seconds).
- 31 Oct, 11:34 UTC: THORChain halted most chains (technical issue). Halts again for XRP (7, 10, 12 Nov), ETH (5 Dec).
- XRP: 233M XRP moved to six addresses; ~86M XRP left via THORChain by 7 Nov.
- SOL: sold for USDC, bridged, swapped into BTC.
- ~11,000 ETH to **Tornado Cash** from 8 Nov; ~$6.7M into Privacy Cash (3–4 Nov) before it paused deposits.
- 17–20 Nov: ~**488,000 ETH (~$860M)** moved out of five of the nine largest ETH addresses, in batches of 12,000 ETH, in a fixed morning window (06:50–08:30 UTC).
- ETH → BTC, then **coinjoins** (Wasabi/WabiSabi), almost all coordinated by **Kruw**: at least **14,330 BTC (~$830M)** since 1 Nov (as of 14 Dec); ~75% came from ETH, 20% XRP, 5% SOL.
- Scale: **27,000+ wallets, 16+ blockchains, ~55 services, ~90,000 transactions**; each dollar on Tron moved about **nine times**.
- **~$16M** went to addresses also holding **Bitget exploit** proceeds.
- **No cash-out confirmed** on-chain; North Korea has used Chinese money-laundering networks before, but on-chain data can't confirm it here (S4). Bloomberg/Chainalysis (5 Nov) traced "hundreds of thousands of dollars" into Chinese laundering networks — a fraction (S7 context).

### December: the selling (S6)
- 8 Dec: 17,321 ETH sold ($24.8M, avg ~$1,432). 9 Dec: 12,626 ETH ($18.54M). 15 Dec (24 h): **26,487 ETH ($38.07M)**. Route: ETH → USDT → BTC via THORChain → WabiSabi coinjoin. Wallet still held **158,872 ETH (~$219M)** on 15 Dec.

### What's left (S4, S7)
- Frozen/seized: **$2.85B** (~44%).
- **18,270 BTC** taken directly from Binance: **unmoved** as of 14 Dec, in 19 addresses (split on 29 Oct). Worth ~$1.5B on the day (Wikipedia).
- Remaining ETH: ~60,000 ETH untouched since 20 Nov + ~41,000 ETH in four large addresses (S4, 14 Dec); 158,872 ETH in the selling wallet (S6, 15 Dec) — different counting bases; script says "more than a hundred thousand ether".
- Chainalysis: >$10B stolen in crypto in 2026 (vs $4.34B in 2025); Binance ≈ 65%; North Korea suspected of ~$8B across 41 incidents (~86% of value); cash-out "may extend into 2027".
