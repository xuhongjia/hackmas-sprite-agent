# Fly.io Hack-mas minimal Sprite personal agent
# Uses the Fly.io Machines connector (read-only, scoped to hackmas-agent-* Sprites).
# The connector token is injected by Sprites at runtime; never hard-code secrets here.
import os, json, urllib.request

def fly_org():
    return os.environ.get("FLY_ORG", "horry-xu")

def list_machines():
    token = os.environ.get("FLY_MACHINES_TOKEN", "")
    if not token:
        return {"note": "No connector token injected yet - run inside a Sprite with the Machines connector attached."}
    req = urllib.request.Request(
        f"https://api.machines.dev/v1/organizations/{fly_org()}/machines",
        headers={"Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read())

if __name__ == "__main__":
    print(json.dumps(list_machines(), indent=2))
