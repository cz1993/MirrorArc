# SPDX-License-Identifier: AGPL-3.0-or-later
"""Optional, local documentation tools. Importing MirrorArc never starts a server."""


def main() -> None:
    try:
        from .server import create_server
    except ModuleNotFoundError as exc:
        if exc.name not in {"mcp", "httpx"}:
            raise
        raise SystemExit("Install the docs server from the checkout with python -m pip install '.[mcp]'") from None
    create_server().run(transport="stdio")
