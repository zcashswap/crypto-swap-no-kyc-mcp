# Crypto Swap Quotes

Ask Claude what an amount of one coin converts to in another and get a live rate. The plugin reads conversion rates and minimum amounts for 600+ coins and tokens on 60+ networks from [zcash swap](https://zcashswap.app).

It only reads. It has no tool that places an order, builds or signs a transaction, or moves funds, and it never takes a wallet address.

## What's in it

- **Skill** `crypto-swap-quotes`: how Claude picks the right coin and network, reads the rate and reports it as an estimate.
- **MCP connector** to `https://zcashswap.app/mcp/quotes` (Streamable HTTP, no account and no API key), with three read-only tools:

| Tool | What it does |
|---|---|
| `find_coins` | Looks up a coin or token by name, symbol or network and returns its code |
| `get_quote` | Returns what an amount converts to at the current rate |
| `get_limits` | Returns the smallest and largest amount for a pair |

## Try it

- "How much ETH is 0.05 BTC right now?"
- "What is 1 ZEC worth in USDC?"
- "Compare the rate for 500 USDT to SOL from Tron, Ethereum and BNB Chain."
- "What is the smallest amount for USDT on Tron to XMR?"

Rates float, so each answer is an estimate at the time it was read. They are the rates of one service and can differ from a market index. Nothing here is financial advice.

## What the plugin sends, and where

The plugin talks to one address, `https://zcashswap.app/mcp/quotes`. It runs no local code, reads no files and needs no credentials.

- `find_coins` sends the search words.
- `get_quote` and `get_limits` send the two coin codes, and for a quote the amount. zcash swap passes these to its exchange partner to read the rate, without the IP address.

zcash swap sees the IP address and User-Agent of the connection, like any web service. To limit how many requests one connection can send, it keeps a counter under a one-way hash of the IP address and deletes it within two days. Technical logs record errors, can include the details of a failed request, and are deleted within about three months. The full privacy policy is at https://zcashswap.app/privacy.

## Who runs it

zcash swap runs a crypto swap service at [zcashswap.app](https://zcashswap.app), and these are its rates. The plugin's id, `crypto-swap-no-kyc-mcp`, is the name of its repository. The repository also holds the setup for the service's full MCP server, which is a separate package. This plugin does not include it or connect to it.

## Help

- **A coin is not found:** try its symbol with the network, such as "usdt tron".
- **The amount is below the minimum:** ask for the minimum of the pair, then quote a larger amount.
- **No answer from the service:** try again in a minute.

Questions and problems: [open an issue](https://github.com/zcashswap/crypto-swap-no-kyc-mcp/issues) or write to support@zcashswap.app.

## License

MIT
