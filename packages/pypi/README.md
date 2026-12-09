# crypto-swap-no-kyc-mcp

Swap crypto with No KYC from any AI agent, through [zcashswap.app](https://zcashswap.app). This package runs the [Crypto Swap No KYC](https://github.com/zcashswap/crypto-swap-no-kyc-mcp) MCP server over stdio, for MCP clients that start local servers by command. More than 600 coins and tokens on 69 networks can be swapped in any pair, such as BTC to ETH, USDT on Tron to SOL or ETH to XMR, and a token can be bridged from one chain to another.

The package uses only the Python standard library. It passes every message to the hosted server at `https://zcashswap.app/mcp`, so the tools and the coin list are always current. Clients that accept a server URL can connect to that address directly and skip this package.

## Use it

```
uvx crypto-swap-no-kyc-mcp
```

or `pip install crypto-swap-no-kyc-mcp` and run `crypto-swap-no-kyc-mcp`.

Most clients take the same JSON block (Claude Desktop, Cursor, Windsurf, Cline and others):

```json
{
  "mcpServers": {
    "crypto-swap-no-kyc-mcp": {
      "command": "uvx",
      "args": ["crypto-swap-no-kyc-mcp"]
    }
  }
}
```

Python 3.9 or newer is needed. No API key or account.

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
- Official MCP Registry name: `app.zcashswap/crypto-swap-no-kyc-mcp`

## License

MIT

<!-- mcp-name: app.zcashswap/crypto-swap-no-kyc-mcp -->
