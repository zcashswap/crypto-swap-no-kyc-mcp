# zcash swap for AI agents

Let an AI agent swap crypto to Zcash (ZEC), or ZEC to other coins, on [zcash swap](https://zcashswap.app). There is no KYC, no account and nothing to install: the MCP server runs at

```
https://zcashswap.app/mcp
```

This repository holds the agent skill, a Claude Code plugin that bundles the skill with the server, and the listing file for MCP registries.

## What an agent can do

| Tool | What it does |
|---|---|
| `find_coins` | Looks up a coin or token by name, symbol or network and returns its code. USDT on Tron is `USDT-TRX`, USDT on Ethereum is `USDT-ETH`, Zcash is `ZEC`. |
| `get_limits` | Smallest and largest amount one swap accepts for a pair. |
| `get_quote` | What an amount brings at the current rate. |
| `check_address` | Checks that an address fits the network of a coin. |
| `create_swap` | Creates the swap and returns a one-time deposit address, the amount to send and a status link. |
| `get_swap_status` | Follows the swap through deposit, confirming, sending and done. |

BTC, ETH, SOL, USDT and USDC on their main networks, XMR, LTC, DOGE, XRP, TRX, ADA and several hundred other coins can be swapped to ZEC and back.

## Connect

**Claude Code**, the server alone:

```
claude mcp add --transport http zcash-swap https://zcashswap.app/mcp
```

**Claude Code**, the server and the skill together, as a plugin:

```
/plugin marketplace add ilovecrypt0/zcash-swap
/plugin install zcash-swap@zcash-swap
```

**Claude Desktop and claude.ai**: Settings, Connectors, add a custom connector with the address `https://zcashswap.app/mcp`.

**Cursor, Windsurf, VS Code and other MCP clients** that take a remote server:

```json
{
  "mcpServers": {
    "zcash-swap": {
      "url": "https://zcashswap.app/mcp"
    }
  }
}
```

**The skill alone**, for agents that read Agent Skills: copy `skills/zcash-swap` into your skills folder (for Claude Code, `~/.claude/skills/`), or run `npx skills add ilovecrypt0/zcash-swap`. The skill also explains the plain HTTP API, so an agent without MCP can run the same swap with HTTPS calls. The latest version is always at [zcashswap.app/skill.md](https://zcashswap.app/skill.md).

## How a swap runs

1. The agent finds the codes for both coins and reads the minimum.
2. It quotes the amount and checks the payout address.
3. After the person confirms the pair, the network, the amount and the address, it creates the swap and gets a one-time deposit address.
4. The coins are sent to that address in one transfer, by the person or by the agent's wallet once the person says yes.
5. The other coin is paid to the person's own address, usually within minutes, and the status link shows every stage.

The server never holds keys and never moves funds. Creating a swap only opens a deposit address. The rate floats, so the payout follows the rate at the moment the deposit is confirmed. ZEC is paid on the Zcash chain itself to a transparent address that starts with `t1`.

## Limits

Per IP address: 8 new swaps every 10 minutes and 120 MCP requests a minute.

## Links

- Website: [zcashswap.app](https://zcashswap.app)
- Skill: [zcashswap.app/skill.md](https://zcashswap.app/skill.md)
- Site guide for AI assistants: [zcashswap.app/llms.txt](https://zcashswap.app/llms.txt)

## License

MIT
