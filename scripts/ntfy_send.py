"""Send a notification directly to the configured ntfy server, without Hermes delivery."""

import argparse
import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import yaml

_TOPIC = re.compile(r"[-_A-Za-z0-9]{1,64}\Z")


def send(message, topic=None):
    if not message or not message.strip():
        raise ValueError("Notification text must not be empty")

    home = Path(os.environ.get("HERMES_HOME") or Path.home() / ".hermes")
    config = yaml.safe_load((home / "config.yaml").read_text(encoding="utf-8")) or {}
    ntfy = config.get("platforms", {}).get("ntfy", {})
    if not ntfy.get("enabled", False):
        raise ValueError("ntfy is not enabled in this Hermes profile")
    extra = ntfy.get("extra") or {}
    server = extra.get("server")
    destination = topic or extra.get("publish_topic") or extra.get("topic")
    if not isinstance(server, str) or not server.startswith("https://"):
        raise ValueError("An HTTPS ntfy server must be configured")
    if not isinstance(destination, str) or not _TOPIC.fullmatch(destination):
        raise ValueError("A valid ntfy topic must be configured")

    headers = {"Content-Type": "text/plain; charset=utf-8"}
    token = os.environ.get("NTFY_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(
        f"{server.rstrip('/')}/{destination}",
        data=message.encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urlopen(request, timeout=15) as response:
        if response.status < 200 or response.status >= 300:
            raise RuntimeError(f"ntfy returned HTTP {response.status}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", help="Message body to publish")
    parser.add_argument("--topic", help="Explicit ntfy topic (default: configured publish topic)")
    args = parser.parse_args()
    try:
        send(args.message, args.topic)
    except (OSError, ValueError, RuntimeError, HTTPError, URLError) as exc:
        if isinstance(exc, HTTPError):
            print(f"ntfy delivery failed: HTTP {exc.code}", file=sys.stderr)
        else:
            print(f"ntfy delivery failed: {type(exc).__name__}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
