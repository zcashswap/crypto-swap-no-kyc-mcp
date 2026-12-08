#!/usr/bin/env node
'use strict';

// Stdio bridge for the Crypto Swap No KYC MCP server.
// Reads JSON-RPC messages from stdin, posts them to the hosted server over
// Streamable HTTP and writes the replies to stdout, one message per line.

const readline = require('node:readline');
const { version } = require('../package.json');

const ENDPOINT = process.env.CRYPTO_SWAP_NO_KYC_MCP_URL || 'https://zcashswap.app/mcp';

if (process.argv.includes('--version') || process.argv.includes('-v')) {
  process.stdout.write(version + '\n');
  process.exit(0);
}

if (process.argv.includes('--help') || process.argv.includes('-h')) {
  process.stdout.write(
    'crypto-swap-no-kyc-mcp ' + version + '\n\n' +
    'Runs the Crypto Swap No KYC MCP server over stdio for MCP clients that\n' +
    'start local servers. Every message goes to ' + ENDPOINT + '.\n\n' +
    'Add it to your client as a command: npx -y crypto-swap-no-kyc-mcp\n' +
    'Clients that take a URL can use https://zcashswap.app/mcp directly.\n'
  );
  process.exit(0);
}

let sessionId = null;
let protocolVersion = null;
const pending = new Set();

function write(message) {
  process.stdout.write(JSON.stringify(message) + '\n');
}

function requestIds(message) {
  const list = Array.isArray(message) ? message : [message];
  return list
    .filter((m) => m && typeof m === 'object' && m.method && m.id !== undefined && m.id !== null)
    .map((m) => m.id);
}

function isRpc(m) {
  return m && typeof m === 'object' && m.jsonrpc === '2.0';
}

function deliver(payload, message, answered) {
  const list = Array.isArray(payload) ? payload : [payload];
  for (const reply of list) {
    if (!isRpc(reply)) continue;
    if (
      !Array.isArray(message) && message.method === 'initialize' &&
      reply.result && typeof reply.result.protocolVersion === 'string'
    ) {
      protocolVersion = reply.result.protocolVersion;
    }
    if (reply.id !== undefined) answered.add(reply.id);
    write(reply);
  }
}

function parseEventStream(text) {
  const messages = [];
  for (const block of text.split(/\r?\n\r?\n/)) {
    const data = block
      .split(/\r?\n/)
      .filter((line) => line.startsWith('data:'))
      .map((line) => line.slice(5).replace(/^ /, ''))
      .join('\n');
    if (!data) continue;
    try {
      messages.push(JSON.parse(data));
    } catch (_) {
      // Skip events that are not JSON.
    }
  }
  return messages;
}

async function forward(message) {
  const ids = requestIds(message);
  const answered = new Set();
  const headers = {
    'Content-Type': 'application/json',
    Accept: 'application/json, text/event-stream',
    'User-Agent': 'crypto-swap-no-kyc-mcp/' + version,
  };
  if (sessionId) headers['Mcp-Session-Id'] = sessionId;
  if (protocolVersion) headers['MCP-Protocol-Version'] = protocolVersion;

  let problem = null;
  try {
    const res = await fetch(ENDPOINT, { method: 'POST', headers, body: JSON.stringify(message) });
    const sid = res.headers.get('mcp-session-id');
    if (sid) sessionId = sid;
    const text = await res.text();
    const type = res.headers.get('content-type') || '';
    if (text.trim()) {
      if (type.includes('text/event-stream')) {
        deliver(parseEventStream(text), message, answered);
      } else {
        try {
          deliver(JSON.parse(text), message, answered);
        } catch (_) {
          // Not JSON: reported below for any request left without a reply.
        }
      }
    }
    if (!res.ok) problem = 'The server answered HTTP ' + res.status;
    else problem = 'The server sent no reply';
  } catch (err) {
    problem = 'Could not reach ' + ENDPOINT + ': ' + (err && err.message ? err.message : String(err));
  }

  for (const id of ids) {
    if (!answered.has(id)) write({ jsonrpc: '2.0', id, error: { code: -32603, message: problem } });
  }
}

const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });

rl.on('line', (line) => {
  if (!line.trim()) return;
  let message;
  try {
    message = JSON.parse(line);
  } catch (_) {
    write({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } });
    return;
  }
  const task = forward(message).finally(() => pending.delete(task));
  pending.add(task);
});

rl.on('close', async () => {
  await Promise.allSettled([...pending]);
  process.exit(0);
});
