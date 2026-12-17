# Crypto Swap No KYC: MCP Server and Agent Skill

Let any AI agent swap crypto with no KYC and no account. More than 600 coins and tokens on 69 networks can be swapped in any pair through [Zcash Swap](https://zcashswap.app): BTC to ETH, USDT on Tron to SOL, ETH to XMR, USDC on Base to USDT on Ethereum, or any of them to and from Zcash (ZEC). Nothing needs to be installed and no API key is needed. The MCP server runs at

```
https://zcashswap.app/mcp
```

It is listed in the [official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=app.zcashswap) as `app.zcashswap/crypto-swap-no-kyc-mcp`. It speaks Streamable HTTP, so it works in any MCP client that takes a remote server: ChatGPT, Claude, Cursor, VS Code, Windsurf, Cline, Codex, Gemini CLI and many more. Agents without MCP can follow the [agent skill](skills/crypto-swap-no-kyc-mcp/SKILL.md) and run the same swap through the plain HTTP API.

![How it works: connect the MCP server, the agent finds the coins, reads the limits, quotes and checks the address, the swap opens with a one-time deposit address, and the coins go from your wallet through that address and come back as the new coin. The server holds no keys and moves no funds.](assets/how-it-works.png)

## What an agent can do

| Tool | What it does |
|---|---|
| `find_coins` | Looks up a coin or token by name, symbol or network and returns its code. USDT on Tron is `USDT-TRX`, USDT on Ethereum is `USDT-ETH`, Bitcoin is `BTC`. |
| `get_limits` | Smallest and largest amount one swap accepts for a pair. |
| `get_quote` | What an amount brings at the current rate. |
| `check_address` | Checks that an address fits the network of a coin. |
| `create_swap` | Creates the swap and returns a one-time deposit address, the amount to send and a status link. |
| `get_swap_status` | Follows the swap through deposit, confirming, sending and done. |

## Coins and networks

Any two coins in the catalog can be swapped. A token that lives on several chains has one code per chain, so the agent always picks the network along with the coin.

- **Native coins**: Bitcoin, Ethereum, Solana, XRP, Tron, TON, Cardano, Monero, Zcash, Litecoin, Dogecoin, Bitcoin Cash, Dash, Stellar, NEAR, Sui, Aptos, Kaspa, Hedera, Cosmos, Algorand, Tezos, Filecoin, Injective, Celestia, Bittensor and more.
- **USDT** on Ethereum, Tron, BNB Chain, Solana, TON, Arbitrum, Optimism, Polygon, Avalanche, Aptos and Polkadot Asset Hub.
- **USDC** on Ethereum, Base, Solana, BNB Chain, Arbitrum, Optimism, Polygon, Avalanche, Sui, Aptos and more.
- **Tokens**: over 300 on Ethereum, 170 on BNB Chain, nearly 100 on Solana and 36 on Base, plus tokens on Arbitrum, Optimism, Polygon and other chains.

The same swap works as a bridge. Sending USDT on Ethereum and receiving USDT on Tron, or ETH on Ethereum for ETH on Base, is a swap between two codes like any other.

## Connect your agent

The address is the same everywhere: `https://zcashswap.app/mcp`. No key or sign-in is needed.

**ChatGPT**: turn on developer mode under Settings, Apps and Connectors, then create a connector with the server address.

**Claude** (desktop and web): Settings, Connectors, add a custom connector with the server address.

**Claude Code**:

```
claude mcp add --transport http crypto-swap-no-kyc-mcp https://zcashswap.app/mcp
```

**Cursor** (`~/.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "crypto-swap-no-kyc-mcp": { "url": "https://zcashswap.app/mcp" }
  }
}
```

**VS Code** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "crypto-swap-no-kyc-mcp": { "type": "http", "url": "https://zcashswap.app/mcp" }
  }
}
```

**Windsurf** (`mcp_config.json`):

```json
{
  "mcpServers": {
    "crypto-swap-no-kyc-mcp": { "serverUrl": "https://zcashswap.app/mcp" }
  }
}
```

**Cline** (`cline_mcp_settings.json`, under MCP Servers, Configure):

```json
{
  "mcpServers": {
    "crypto-swap-no-kyc-mcp": { "type": "streamableHttp", "url": "https://zcashswap.app/mcp" }
  }
}
```

More detail is in [llms-install.md](llms-install.md).

**Codex** (`~/.codex/config.toml`):

```toml
[mcp_servers.crypto-swap-no-kyc-mcp]
url = "https://zcashswap.app/mcp"
```

**Gemini CLI**: install it as an extension, which brings the skill along:

```
gemini extensions install https://github.com/zcashswap/crypto-swap-no-kyc-mcp
```

Or add only the server to `settings.json`:

```json
{
  "mcpServers": {
    "crypto-swap-no-kyc-mcp": { "httpUrl": "https://zcashswap.app/mcp" }
  }
}
```

**Grok** (paid plans): open [grok.com/connectors](https://grok.com/connectors), choose New Connector, then Custom, and paste the server address.

**Hermes Agent**: this repository is also an [Agent Plugins](https://agent-plugins.org) 1.0 package (`plugin.json`, `mcp.json` and the skill), so Hermes installs the server and the skill together. The package marks the server as untrusted, so Hermes asks you before each tool call.

```
hermes plugins install zcashswap/crypto-swap-no-kyc-mcp --no-enable
hermes plugins enable crypto-swap-no-kyc-mcp
```

**Clients that only start local servers**: the same server ships as a small stdio bridge on [npm](https://www.npmjs.com/package/crypto-swap-no-kyc-mcp), [PyPI](https://pypi.org/project/crypto-swap-no-kyc-mcp/) and [Docker Hub](https://hub.docker.com/r/easymancrypto/crypto-swap-no-kyc-mcp). It has no dependencies and passes every message to the address above.

```json
{
  "mcpServers": {
    "crypto-swap-no-kyc-mcp": { "command": "npx", "args": ["-y", "crypto-swap-no-kyc-mcp"] }
  }
}
```

With Python, use `"command": "uvx"` and `"args": ["crypto-swap-no-kyc-mcp"]` instead. With Docker, use `"command": "docker"` and `"args": ["run", "-i", "--rm", "easymancrypto/crypto-swap-no-kyc-mcp"]`.

**Any other client**: add a remote MCP server with the Streamable HTTP transport and the address above.

## The agent skill

[`skills/crypto-swap-no-kyc-mcp/SKILL.md`](skills/crypto-swap-no-kyc-mcp/SKILL.md) is in the open Agent Skills format. It teaches an agent the whole swap, the rules for handling someone else's funds, and the HTTP API for agents that do not use MCP.

- Install it for the agents on your machine: `npx skills add zcashswap/crypto-swap-no-kyc-mcp`
- Or copy the `skills/crypto-swap-no-kyc-mcp` folder into your agent's skills folder.
- The latest version is always at [zcashswap.app/skill.md](https://zcashswap.app/skill.md).

Claude Code users can install the server and the skill together as a plugin:

```
/plugin marketplace add zcashswap/crypto-swap-no-kyc-mcp
/plugin install crypto-swap-no-kyc-mcp@crypto-swap-no-kyc
```

## How a swap runs

1. The agent finds the codes for both coins and reads the minimum.
2. It quotes the amount and checks the payout address.
3. After the person confirms the pair, the network, the amount and the address, it creates the swap and gets a one-time deposit address.
4. The coins are sent to that address in one transfer, by the person or by the agent's wallet once the person says yes.
5. The other coin is paid to the person's own address, usually within minutes, and the status link shows every stage.

The server never holds keys and never moves funds. Creating a swap only opens a deposit address. The rate floats, so the payout follows the rate at the moment the deposit is confirmed. Most swaps finish within minutes; Bitcoin needs about one block and Monero 20 to 40 minutes. ZEC is paid on the Zcash chain itself to a transparent address that starts with `t1`.

## What the server sees

Every tool call goes to `zcashswap.app`, which sees the IP address and User-Agent of the connection and the client name the agent reports. A swap made with `create_swap` is recorded with its coins, amount and status, and the record is deleted twelve months later. The payout address, memo and refund address go to the exchange partner that carries out the swap and are not written to that record. No account, name or email is asked for.

## Limits

Per IP address: 8 new swaps every 10 minutes and 120 MCP requests a minute.

## Links

- Website: [zcashswap.app](https://zcashswap.app)
- Agent skill: [zcashswap.app/skill.md](https://zcashswap.app/skill.md)
- Site guide for AI assistants: [zcashswap.app/llms.txt](https://zcashswap.app/llms.txt)
- npm package: [crypto-swap-no-kyc-mcp](https://www.npmjs.com/package/crypto-swap-no-kyc-mcp)
- PyPI package: [crypto-swap-no-kyc-mcp](https://pypi.org/project/crypto-swap-no-kyc-mcp/)
- Docker image: [easymancrypto/crypto-swap-no-kyc-mcp](https://hub.docker.com/r/easymancrypto/crypto-swap-no-kyc-mcp)
- Glama listing: [glama.ai/mcp/connectors/app.zcashswap/crypto-swap-no-kyc-mcp](https://glama.ai/mcp/connectors/app.zcashswap/crypto-swap-no-kyc-mcp)
- Organization: [github.com/zcashswap](https://github.com/zcashswap)
- Support: [support@zcashswap.app](mailto:support@zcashswap.app)

[![Crypto Swap No KYC MCP connector on Glama](https://glama.ai/mcp/connectors/app.zcashswap/crypto-swap-no-kyc-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/app.zcashswap/crypto-swap-no-kyc-mcp) [![skills.sh](https://skills.sh/b/zcashswap/crypto-swap-no-kyc-mcp)](https://skills.sh/zcashswap/crypto-swap-no-kyc-mcp)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-zcashswap-crypto-swap-no-kyc-mcp-d1b2c9c1/badge.svg)](https://www.tensorblock.co/mcp/servers/github-zcashswap-crypto-swap-no-kyc-mcp-d1b2c9c1)

<a href="https://turbo0.com/item/crypto-swap-no-kyc-mcp" target="_blank" rel="noopener noreferrer">
  <img src="https://img.turbo0.com/badge-listed-light.svg" alt="Listed on Turbo0" height="54" style="height: 54px; width: auto;" />
</a>

## License

MIT
