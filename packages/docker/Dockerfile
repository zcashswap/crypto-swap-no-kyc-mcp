# Build from the packages folder: docker build -f packages/docker/Dockerfile packages
FROM python:3.13-alpine

ARG VERSION=dev
LABEL org.opencontainers.image.title="crypto-swap-no-kyc-mcp" \
      org.opencontainers.image.description="No KYC crypto swap for AI agents. Stdio bridge to the hosted MCP server of https://zcashswap.app" \
      org.opencontainers.image.url="https://zcashswap.app" \
      org.opencontainers.image.source="https://github.com/zcashswap/crypto-swap-no-kyc-mcp" \
      org.opencontainers.image.licenses="MIT" \
      org.opencontainers.image.version="${VERSION}" \
      io.modelcontextprotocol.server.name="app.zcashswap/crypto-swap-no-kyc-mcp"

ENV PYTHONPATH=/app PYTHONDONTWRITEBYTECODE=1
COPY pypi/LICENSE /app/LICENSE
COPY pypi/src/crypto_swap_no_kyc_mcp /app/crypto_swap_no_kyc_mcp

USER nobody
ENTRYPOINT ["python", "-c", "from crypto_swap_no_kyc_mcp import main; main()"]
