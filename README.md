# hackmas-sprite-agent

Fly.io Hack-mas personal agent running on Sprite `hackmas-agent-1`.

Uses the Fly.io Machines connector (read-only) via the Sprites gateway: `agent.py` discovers the connector with `sprite-env discover` and calls `sprite.internal` gateway. No API key ever enters the Sprite.

Verified running on Sprite hackmas-agent-1: Machines connector OK.

Run: `python3 agent.py`
