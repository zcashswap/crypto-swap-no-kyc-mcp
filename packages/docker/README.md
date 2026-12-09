# crypto-swap-no-kyc-mcp

Swap crypto with No KYC from any AI agent, through [zcashswap.app](https://zcashswap.app). This image runs the [Crypto Swap No KYC](https://github.com/zcashswap/crypto-swap-no-kyc-mcp) MCP server over stdio, for MCP clients that start local servers with Docker. More than 600 coins and tokens on 69 networks can be swapped in any pair, such as BTC to ETH, USDT on Tron to SOL or ETH to XMR, and a token can be bridged from one chain to another.

The image passes every message to the hosted server at `https://zcashswap.app/mcp`, so the tools and the coin list are always current. Clients that accept a server URL can connect to that address directly and skip this image.

## Use it

Most clients take the same JSON block (Claude Desktop, Cursor, Windsurf, Cline and others):

```json
{
  "mcpServers": {
    "crypto-swap-no-kyc-mcp": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "easymancrypto/crypto-swap-no-kyc-mcp"]
    }
  }
}
```

The image is built for `linux/amd64` and `linux/arm64`. It runs as an unprivileged user and needs no volume, port, API key or account, only outgoing HTTPS.

## Tools

| Tool | What it does |
|---|---|
| `find_coins` | Looks up a coin or token by name, symbol or network and returns its code. |
| `get_limits` | Smallest and largest amount one swap accepts for a pair. |
| `get_quote` | What an amount brings at the current rate. |
| `check_address` | Checks that an address fits the network of a coin. |
| `create_swap` | Creates the swap and returns a one-time deposit address, the amount to send and a status link. |
| `get_swap_status` | Follows the swap through deposit, confirming, sending and done. |

`create_swap` opens a deposit address for real funds. Confirm the pair, the network, the amount and the payout address with the person before calling it.

## Links

- Website: [zcashswap.app](https://zcashswap.app)
- Source, setup for every client and the agent skill: [github.com/zcashswap/crypto-swap-no-kyc-mcp](https://github.com/zcashswap/crypto-swap-no-kyc-mcp)
- npm: [crypto-swap-no-kyc-mcp](https://www.npmjs.com/package/crypto-swap-no-kyc-mcp)
- PyPI: [crypto-swap-no-kyc-mcp](https://pypi.org/project/crypto-swap-no-kyc-mcp/)

## License

MIT
