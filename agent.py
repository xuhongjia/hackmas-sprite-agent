#!/usr/bin/env python3
"""Personal agent on a Fly Sprite: lists Fly apps via the Machines connector.
The connector gateway injects credentials; no key ever enters the Sprite."""
import json, subprocess, urllib.request
d=json.loads(subprocess.check_output(["sprite-env","discover"]))
conn=[c for c in d["connectors"]["connected"] if c["upstream_host"]=="api.machines.dev"][0]
url=f'http://sprite.internal/v1/gateway/{conn["provider"]}/{conn["id"]}/v1/apps?org_slug=horry-xu'
with urllib.request.urlopen(url,timeout=30) as r:
    data=json.load(r)
print(f"Machines connector OK: total_apps={data.get('total_apps')}")
for a in data.get("apps",[]): print("-",a.get("name"))
