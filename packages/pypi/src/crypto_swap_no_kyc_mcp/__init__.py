"""Stdio bridge for the Crypto Swap No KYC MCP server.

Reads JSON-RPC messages from stdin, posts them to the hosted server over
Streamable HTTP and writes the replies to stdout, one message per line.
"""

import json
import os
import sys
import threading
import urllib.error
import urllib.request

__version__ = "1.0.1"

ENDPOINT = os.environ.get("CRYPTO_SWAP_NO_KYC_MCP_URL", "https://zcashswap.app/mcp")
TIMEOUT = 120

_out_lock = threading.Lock()
_state_lock = threading.Lock()
_state = {"session_id": None, "protocol_version": None}

HELP = (
    "crypto-swap-no-kyc-mcp {version}\n\n"
    "Runs the Crypto Swap No KYC MCP server over stdio for MCP clients that\n"
    "start local servers. Every message goes to {endpoint}.\n\n"
    "Add it to your client as a command: uvx crypto-swap-no-kyc-mcp\n"
    "Clients that take a URL can use https://zcashswap.app/mcp directly.\n"
)


def _write(message):
    line = json.dumps(message, separators=(",", ":"))
    with _out_lock:
        sys.stdout.write(line + "\n")
        sys.stdout.flush()


def _request_ids(message):
    items = message if isinstance(message, list) else [message]
    return [
        m["id"]
        for m in items
        if isinstance(m, dict) and "method" in m and m.get("id") is not None
    ]


def _parse_event_stream(text):
    messages = []
    for block in text.replace("\r\n", "\n").split("\n\n"):
        data = "\n".join(
            line[5:][1:] if line[5:].startswith(" ") else line[5:]
            for line in block.split("\n")
            if line.startswith("data:")
        )
        if not data:
            continue
        try:
            messages.append(json.loads(data))
        except ValueError:
            pass
    return messages


def _deliver(payload, message, answered):
    items = payload if isinstance(payload, list) else [payload]
    for reply in items:
        if not isinstance(reply, dict) or reply.get("jsonrpc") != "2.0":
            continue
        result = reply.get("result")
        if (
            isinstance(message, dict)
            and message.get("method") == "initialize"
            and isinstance(result, dict)
            and isinstance(result.get("protocolVersion"), str)
        ):
            with _state_lock:
                _state["protocol_version"] = result["protocolVersion"]
        if "id" in reply:
            answered.add(json.dumps(reply["id"]))
        _write(reply)


def _forward(message):
    ids = _request_ids(message)
    answered = set()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "crypto-swap-no-kyc-mcp/" + __version__,
    }
    with _state_lock:
        if _state["session_id"]:
            headers["Mcp-Session-Id"] = _state["session_id"]
        if _state["protocol_version"]:
            headers["MCP-Protocol-Version"] = _state["protocol_version"]

    body = json.dumps(message).encode("utf-8")
    request = urllib.request.Request(ENDPOINT, data=body, headers=headers, method="POST")
    problem = "The server sent no reply"
    try:
        try:
            response = urllib.request.urlopen(request, timeout=TIMEOUT)
            ok = True
        except urllib.error.HTTPError as err:
            response = err
            ok = False
        with response:
            status = response.status if hasattr(response, "status") else response.code
            session_id = response.headers.get("Mcp-Session-Id")
            if session_id:
                with _state_lock:
                    _state["session_id"] = session_id
            content_type = response.headers.get("Content-Type", "")
            text = response.read().decode("utf-8", "replace")
        if text.strip():
            if "text/event-stream" in content_type:
                _deliver(_parse_event_stream(text), message, answered)
            else:
                try:
                    _deliver(json.loads(text), message, answered)
                except ValueError:
                    pass
        if not ok:
            problem = "The server answered HTTP %d" % status
    except Exception as err:  # network errors, timeouts
        problem = "Could not reach %s: %s" % (ENDPOINT, err)

    for request_id in ids:
        if json.dumps(request_id) not in answered:
            _write({"jsonrpc": "2.0", "id": request_id, "error": {"code": -32603, "message": problem}})


def main():
    args = sys.argv[1:]
    if "--version" in args or "-v" in args:
        print(__version__)
        return
    if "--help" in args or "-h" in args:
        sys.stdout.write(HELP.format(version=__version__, endpoint=ENDPOINT))
        return

    try:
        sys.stdin.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    workers = []
    for line in iter(sys.stdin.readline, ""):
        if not line.strip():
            continue
        try:
            message = json.loads(line)
        except ValueError:
            _write({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}})
            continue
        worker = threading.Thread(target=_forward, args=(message,), daemon=True)
        worker.start()
        workers.append(worker)
        workers = [w for w in workers if w.is_alive()]

    for worker in workers:
        worker.join()


if __name__ == "__main__":
    main()
