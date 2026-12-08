[![Bounty](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/jinan86/btc-tomorrow-sharpest-call/rank.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/jinan86/btc-tomorrow-sharpest-call/reward.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

An entry for the [make.fun bounty](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94): one program that writes a single sharp BTC call for tomorrow — direction, key catalyst, exact invalidation level.

`main.py` (stdlib only, no network) writes the call to `/output/entry.txt`:

> Tomorrow BTC falls back toward $45,000 as the Fed delivers its expected 25bp hike to 4.00-4.25% and a hawkish 2027 dot plot lifts real yields, extending last week's $1.8B spot-ETF outflow; the call is dead if BTC reclaims $50,000.

The call was written on 8 Dec 2026, with BTC near $48,000 after rebounding from a ~$40,844 low on 6 Dec. Its thesis: the Fed's December decision lands tomorrow (9 Dec, 19:00 GMT), a 25bp hike to 4.00-4.25% is fully expected, and a hawkish 2027 dot plot would lift real yields and keep institutional money flowing out of spot BTC ETFs — which already lost $1.8B last week — so the rebound gives back ground toward $45,000. If BTC instead reclaims the $50,000 round number, the thesis is wrong.

Run it with:

```
python3 main.py
```
