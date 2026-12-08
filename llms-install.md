# Installing Crypto Swap No KYC in Cline

This is a hosted MCP server at `https://zcashswap.app/mcp`. Nothing has to be cloned, built or run on the machine, and it needs no API key, account or environment variables.

## Add the server

Open the MCP settings file. In the Cline panel, click the MCP Servers icon, open the Configure tab and click Configure MCP Servers. The Cline CLI keeps the same file at `~/.cline/data/settings/cline_mcp_settings.json`.

Add this entry under `mcpServers` and keep any servers already in the file:

```json
{
  "mcpServers": {
    "crypto-swap-no-kyc-mcp": {
      "type": "streamableHttp",
      "url": "https://zcashswap.app/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

Set `type` to `streamableHttp`. Without it Cline assumes the older SSE transport.

The Remote Servers tab does the same thing without editing JSON: enter `crypto-swap-no-kyc-mcp` as the name, `https://zcashswap.app/mcp` as the URL, and pick Streamable HTTP.

From the Cline CLI:

```
cline mcp add crypto-swap-no-kyc-mcp https://zcashswap.app/mcp --transport http --yes
```

## Check that it works

Once saved, the server lists six tools: `find_coins`, `get_limits`, `get_quote`, `check_address`, `create_swap` and `get_swap_status`. A safe first call is `find_coins` with the query `usdt`. It only reads the coin catalog.

## Before a real swap

`create_swap` opens a one-time deposit address for real funds, so leave it out of `autoApprove`. Confirm the pair, the network, the amount and the payout address with the person before calling it. The whole flow and the rules for handling someone else's funds are in the [agent skill](skills/crypto-swap-no-kyc-mcp/SKILL.md).
