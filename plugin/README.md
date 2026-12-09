# Crypto Swap No KYC

This plugin lets Claude swap crypto for you through [zcash swap](https://zcashswap.app), with No KYC and no account. Any pair among 600+ coins and tokens on 60+ networks works, including one token moving between chains, such as USDT from Tron to Ethereum or USDC from Base to Arbitrum.

## What's in it

- **Skill** `crypto-swap-no-kyc-mcp`: the steps and safety rules for a swap. Claude finds the right coin and network, reads the minimum, gets a quote, checks your payout address, reads the whole swap back to you and waits for your yes before opening it.
- **MCP connector** to the hosted zcash swap server at `https://zcashswap.app/mcp` (Streamable HTTP, no API key). It has six tools: `find_coins`, `get_limits`, `get_quote`, `check_address`, `create_swap` and `get_swap_status`.

## How a swap goes

1. You ask for a swap, for example "swap 150 USDT on Tron to ZEC".
2. Claude shows the quote, the minimum and the checked payout address, and asks you to confirm.
3. It opens the swap, which returns a one-time deposit address, the exact amount to send and a status link.
4. You send the deposit from your own wallet, and Claude follows the swap until the payout reaches your address. Most swaps finish in 1 to 20 minutes.

Claude never asks for a seed phrase or a private key, and opening a swap moves no funds.

## What the plugin sends, and where

The plugin talks to one service only, zcash swap. Claude uses the MCP connector at `https://zcashswap.app/mcp`; when that connector isn't available, the skill can run the same steps through the service's HTTP API at `https://zcashswap.app/api/`, which takes the same data. The plugin runs no local code, reads no files and needs no credentials.

- Looking up coins, limits and quotes sends coin codes and amounts.
- Checking an address sends that address and its coin code.
- Opening a swap sends the pair, the amount, your payout address, and the memo or refund address when you give one. The payout address, memo and refund address go to the exchange partner that carries out the swap; zcash swap does not write them to its own record.
- Reading the status sends the swap id.

For each swap, zcash swap keeps a record of the coins, the amounts, the time, the status, the app name the agent reported and the details of the connection, such as the IP address. Records are deleted twelve months after the swap. The full privacy policy is at https://zcashswap.app/privacy.

## License

MIT
