---
name: zcash-swap
description: Swap crypto to Zcash (ZEC), or ZEC to other coins, through zcash swap (https://zcashswap.app) with no KYC and no account. Use it when someone wants to get, buy, bridge or convert into ZEC from BTC, ETH, SOL, USDT, USDC, XMR or hundreds of other coins and tokens, or to turn ZEC into one of them. Covers finding the right coin and network, minimums, quotes, creating the swap, handing over the deposit details and following the swap until the payout lands.
---

# zcash swap

zcash swap (https://zcashswap.app) moves crypto into Zcash (ZEC) and back out of it. There is no sign-up, no email and no KYC. Each swap gets a one-time deposit address, and once the coins arrive there, the other coin is paid to the person's own address, usually within minutes.

You can run a swap from start to end yourself, through the MCP server or with plain HTTPS calls.

## Connect

- **MCP server**, Streamable HTTP, nothing to install: `https://zcashswap.app/mcp`
  Tools: `find_coins`, `get_limits`, `get_quote`, `check_address`, `create_swap`, `get_swap_status`.
  In Claude Code: `claude mcp add --transport http zcash-swap https://zcashswap.app/mcp`
- **HTTP API**, JSON over HTTPS, described at the end of this file. Use it when no MCP client is at hand.

## Rules

1. Never ask for, accept or store a seed phrase or a private key.
2. Before creating a swap, read back the coin and network on both sides, the amount and the payout address (with its memo or tag, if any), and wait for a clear yes.
3. Creating a swap moves no funds. Before any funds move, show the deposit address, the exact amount, the coin with its network and the deposit memo when there is one. Send or sign only after the person confirms those exact details, and send the whole amount in one transfer.
4. The payout address must belong to the person and sit on the network of the coin they receive. Check it with `check_address` first.
5. The rate floats. Present the quote as an estimate: the payout follows the rate at the moment the deposit is confirmed.
6. Give the person the status link from the swap, so they can follow it and reach support without you.

## A swap, step by step

1. **Find the codes.** `find_coins` with words like `bitcoin`, `usdt tron` or `eth base`. A token on several networks has one code per network: `USDT-TRX` is USDT on Tron, `USDT-ETH` is USDT on Ethereum. `ZEC` is Zcash. Use the network the person's coins are actually on; sending on another network loses them.
2. **Read the minimum.** `get_limits` for the pair. The amount sent must be at least `min`, and it moves with the market.
3. **Quote.** `get_quote` with the amount of the coin sent. It returns `receive` and `rate`.
4. **Check the payout address.** `check_address` with the receiving code. For ZEC, use a transparent address that starts with `t1`. If `needs_memo` is true for the receiving coin, ask whether the receiving wallet needs a memo or destination tag.
5. **Create the swap.** `create_swap` with `from`, `to`, `amount`, `address`, and `memo` or `refund` when needed. The refund address is optional and sits on the network of the coin sent. The answer holds `id`, `status_url`, `deposit_address`, `deposit_memo` and `send_amount`.
6. **Send the deposit.** Exactly `send_amount` of the coin sent, on its network, to `deposit_address`, in one transfer, with `deposit_memo` when it is not empty. A withdrawal from an exchange works too: choose the same network and withdraw a little more than the minimum, since the amount that reaches the address is what counts.
7. **Follow it.** `get_swap_status` with the id. Stages run `deposit`, `confirming`, `sending`, `done`. `failed`, `refunded` and `expired` are the other endings. Never send to the deposit address of an expired swap; create a new one.

If you cannot send funds yourself, hand over a link with the swap filled in, and the person finishes on the site: `https://zcashswap.app/?from=USDT-TRX&to=ZEC&amount=100`

## Good to know

- ZEC is paid on the Zcash chain itself, to a `t1` address. The person can shield it in their own wallet afterwards.
- ZEC can be sent from any Zcash wallet, such as Zashi, Ywallet or Zingo, or withdrawn from an exchange.
- Typical times: 2 to 15 minutes for most routes, under 10 minutes for Bitcoin, 20 to 40 minutes for Monero.
- Any pair in the catalog can be swapped, though the site is built around ZEC.
- Guides for each coin, in both directions: https://zcashswap.app/llms.txt

## HTTP API

All answers are JSON with `"ok": true` or `"ok": false` and an `error` code.

| Step | Request | Answer |
|---|---|---|
| Find a coin | `GET https://zcashswap.app/api/assets?q=usdt%20tron` | `{"ok":true,"assets":[{"code":"USDT-TRX","symbol":"USDT","network":"Tron","hint":"T…","memo":false,"sell":true,"buy":true,...}]}`. `sell`: can be sent. `buy`: can be received. |
| Minimum | `GET https://zcashswap.app/api/limits?from=USDT-TRX&to=ZEC` | `{"ok":true,"min":"26.2671","max":""}` |
| Quote | `GET https://zcashswap.app/api/quote?from=USDT-TRX&to=ZEC&amount=100` | `{"ok":true,"receive":"0.112714","rate":"0.00112714"}` |
| Check an address | `GET https://zcashswap.app/api/address?asset=ZEC&address=t1...` | `{"ok":true,"valid":true}` (`null` when it could not be checked) |
| Create the swap | `POST https://zcashswap.app/api/swap` with `Content-Type: application/json` and `{"from":"USDT-TRX","to":"ZEC","amount":"100","address":"t1...","refund":"T..."}` | `{"ok":true,"id":"3f9a0c1d2b4e5f60"}` |
| Deposit details and status | `GET https://zcashswap.app/api/status?id=3f9a0c1d2b4e5f60` | `{"ok":true,"swap":{"stage":"deposit","deposit":"...","memo":"","send":"100","receive":"≈ 0.1127",...}}` |

The status page for people is `https://zcashswap.app/swap/<id>`.

Error codes: `pair` (unknown code, or the same coin on both sides), `amount`, `address` (payout address does not fit the network), `memo`, `refund`, `min` and `max` (with the limit in the answer), `unknown` (no such swap), `busy` (too many requests; wait and retry), `unavailable` (try again in a minute).

Limits per IP address: 8 new swaps per 10 minutes, 90 quotes per minute.
