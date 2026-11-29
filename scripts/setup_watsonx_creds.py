"""
setup_watsonx_creds.py — One-shot IBM Cloud credential bootstrap.

Usage:
    python scripts/setup_watsonx_creds.py <one-time-passcode>

What it does:
  1. Exchanges the passcode for an IAM access token
  2. Creates an API key named 'watsonx-skillsbuild-sprint2'
  3. Lists your watsonx.ai / dataplatform projects
  4. Writes a .env file at the repo root with WATSONX_API_KEY and
     WATSONX_PROJECT_ID ready for use

After running this script, run:
    python src/generate_feedback.py
"""

import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

# Fix Windows console encoding before any output
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent


def get_token(passcode: str) -> tuple[str, str]:
    """Exchange a one-time passcode for (access_token, refresh_token)."""
    data = urllib.parse.urlencode({
        "grant_type": "urn:ibm:params:oauth:grant-type:passcode",
        "passcode": passcode,
    }).encode()
    req = urllib.request.Request(
        "https://iam.cloud.ibm.com/identity/token",
        data=data,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Authorization": "Basic Yng6Yng=",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        td = json.loads(resp.read())
    return td["access_token"], td.get("refresh_token", "")


def create_api_key(access_token: str) -> str:
    """Create a new IBM Cloud API key and return its value."""
    payload = json.dumps({
        "name": "watsonx-skillsbuild-sprint2",
        "description": "Sprint Two evaluation key — IBM SkillsBuild AI Experiential Learning Lab",
    }).encode()
    req = urllib.request.Request(
        "https://iam.cloud.ibm.com/v1/apikeys",
        data=payload,
        headers={
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            kd = json.loads(resp.read())
        return kd["apikey"]
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"API key creation failed ({e.code}): {body}\n"
            "Your account may not have IAM Editor permissions to create platform API keys.\n"
            "Instead, go to cloud.ibm.com > Manage > Access (IAM) > API Keys and create one manually,\n"
            "then set:  $env:WATSONX_API_KEY='<your-key>'"
        ) from e


def list_projects(access_token: str) -> list[dict]:
    """Return list of watsonx.ai / dataplatform projects."""
    endpoints = [
        "https://api.dataplatform.cloud.ibm.com/v2/projects?limit=20",
        "https://api.us-south.dataplatform.cloud.ibm.com/v2/projects?limit=20",
    ]
    for url in endpoints:
        req = urllib.request.Request(
            url,
            headers={
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                pd = json.loads(resp.read())
            projects = []
            for p in pd.get("resources", []):
                guid = p.get("metadata", {}).get("guid") or p.get("guid", "?")
                name = p.get("entity", {}).get("name") or p.get("name", "?")
                projects.append({"guid": guid, "name": name})
            return projects
        except Exception as e:
            print(f"  Warning: {url} → {e}")
    return []


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python scripts/setup_watsonx_creds.py <one-time-passcode>")
        sys.exit(1)

    passcode = sys.argv[1].strip()
    print("=" * 60)
    print("IBM Cloud Credential Bootstrap")
    print("=" * 60)

    # Step 1: Get token
    print("\n[1/4] Exchanging passcode for IAM token ...")
    access_token, refresh_token = get_token(passcode)
    print("  OK: Access token obtained (length %d)" % len(access_token))

    # Step 2: Create API key (may fail on restricted accounts)
    print("\n[2/4] Creating API key ...")
    api_key = None
    try:
        api_key = create_api_key(access_token)
        print("  OK: API key created: %s..." % api_key[:8])
    except RuntimeError as e:
        print("  WARN: %s" % e)
        print("\n  ACTION REQUIRED:")
        print("  Go to: https://cloud.ibm.com/iam/apikeys")
        print("  Click 'Create an IBM Cloud API key', name it anything, copy the value.")
        api_key = input("  Paste your API key here: ").strip()

    # Step 3: List projects
    print("\n[3/4] Listing watsonx.ai projects ...")
    projects = list_projects(access_token)
    if projects:
        for i, p in enumerate(projects):
            print("  [%d] %s  %s" % (i, p["guid"], p["name"]))
    else:
        print("  No projects found.")
        print("  Go to: https://dataplatform.cloud.ibm.com")
        print("  Create a new project, then paste its GUID here.")

    # Step 4: Choose project
    project_id = ""
    if len(projects) == 1:
        project_id = projects[0]["guid"]
        print("\n  Auto-selected: %s (%s)" % (projects[0]["name"], project_id))
    elif len(projects) > 1:
        idx = input("\nSelect project [0-%d]: " % (len(projects) - 1)).strip()
        project_id = projects[int(idx)]["guid"]
    else:
        project_id = input("  Paste project GUID: ").strip()

    # Step 5: Write .env
    print("\n[4/4] Writing .env ...")
    env_path = REPO_ROOT / ".env"
    with env_path.open("w", encoding="utf-8") as fh:
        fh.write("WATSONX_API_KEY=%s\n" % api_key)
        fh.write("WATSONX_PROJECT_ID=%s\n" % project_id)
        fh.write("WATSONX_URL=https://us-south.ml.cloud.ibm.com\n")
        fh.write("WATSONX_MODEL_ID=ibm/granite-13b-instruct-v2\n")
    print("  OK: Written to %s" % env_path)

    # Print PowerShell set commands
    print("\n" + "=" * 60)
    print("Copy and run these in PowerShell to set env vars:")
    print("=" * 60)
    print('$env:WATSONX_API_KEY="%s"' % api_key)
    print('$env:WATSONX_PROJECT_ID="%s"' % project_id)
    print('$env:WATSONX_URL="https://us-south.ml.cloud.ibm.com"')
    print('$env:WATSONX_MODEL_ID="ibm/granite-13b-instruct-v2"')
    print("\nThen run:  python src/generate_feedback.py")


if __name__ == "__main__":
    main()
