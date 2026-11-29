"""Publish the existing Memory Review reminder directly to ntfy when due."""

import importlib.util
import runpy
import sys
from pathlib import Path


def main():
    scripts = Path(__file__).resolve().parent
    reminder = runpy.run_path(str(scripts / "memory-review-reminder.py"))["reminder"]
    message = reminder()
    if message:
        spec = importlib.util.spec_from_file_location("ntfy_send", scripts / "ntfy_send.py")
        if spec is None or spec.loader is None:
            raise RuntimeError("Cannot load the ntfy sender")
        sender = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sender)
        sender.send(message)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        # Do not echo URLs, topics, credentials or message bodies into cron logs.
        print(f"Memory Review ntfy delivery failed: {type(exc).__name__}", file=sys.stderr)
        sys.exit(1)
