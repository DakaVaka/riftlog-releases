"""Publish only a newer, signed Windows release. Never run the submitted binary."""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

REPO = "DakaVaka/riftlog-releases"
PUBKEY = "5sItqa2Qs+c5lc7rSdmjfK3CyrHypMVLT4W7Lw4HjTU="
FILES = ("riftlog.exe", "riftlog.json")


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def version(text):
    require(re.fullmatch(r"(?:0|[1-9]\d{0,7})(?:\.(?:0|[1-9]\d{0,7})){2}", text, re.ASCII), "Invalid version")
    return tuple(map(int, text.split(".")))


def validate(folder):
    exe, manifest = (folder / f for f in FILES)
    for path, limit in [(exe, 100 << 20), (manifest, 65536)]:
        require(path.is_file() and not path.is_symlink() and 0 < path.stat().st_size <= limit, "Invalid release file")
    raw = manifest.read_bytes()
    env = json.loads(raw)
    require(set(env) == {"Payload", "Signature"}, "Invalid envelope")
    payload, signature = (base64.b64decode(env[k], validate=True) for k in ("Payload", "Signature"))
    with tempfile.TemporaryDirectory() as tmp:
        key, sig, msg = (Path(tmp) / s for s in ("key", "sig", "msg"))
        key.write_bytes(bytes.fromhex("302a300506032b6570032100") + base64.b64decode(PUBKEY))
        sig.write_bytes(signature)
        msg.write_bytes(payload)
        subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-keyform", "DER",
                        "-inkey", key, "-rawin", "-in", msg, "-sigfile", sig], check=True)
    data = json.loads(payload)
    version(data["Version"])
    require(0 < len(data["Notes"].encode()) <= 12000, "Invalid release notes")
    binary = exe.read_bytes()
    require(binary.startswith(b"MZ") and hashlib.sha256(binary).hexdigest() == data["SHA256"], "Binary mismatch")
    return data, {name: "sha256:" + hashlib.sha256(content).hexdigest()
                  for name, content in zip(FILES, (binary, raw))}


def api(path, *args):
    return json.loads(subprocess.check_output(["gh", "api", "repos/" + REPO + "/" + path, *args]))


def main():
    sha = os.environ["GITHUB_SHA"]
    require(os.environ["GITHUB_REPOSITORY"] == REPO and os.environ["GITHUB_REF"] == "refs/heads/main", "Wrong target")
    folder = Path("publish")
    data, expected = validate(folder)
    v = data["Version"]
    tag = "v" + v
    def guard():
        require(api("commits/main")["sha"] == sha, "Stale build")
        latest = api("releases/latest")["tag_name"]
        require(latest.startswith("v") and version(v) > version(latest[1:]), "Version already released or older")
    guard()
    releases = api("releases?per_page=100", "--paginate", "--slurp")
    matches = [r for page in releases for r in page if r["tag_name"] == tag]
    require(len(matches) <= 1, "Duplicate releases")
    if matches:
        draft = matches[0]
    else:
        draft = api("releases", "-X", "POST", "-F", "draft=true", "-f", "tag_name=" + tag,
                    "-f", "name=Riftlog " + v, "-f", "body=" + data["Notes"], "-f", "target_commitish=" + sha)
    endpoint = "releases/" + str(draft["id"])
    def inspect():
        r = api(endpoint)
        require(r["draft"] and not r["prerelease"] and r["tag_name"] == tag, "Expected unpublished draft")
        found = {}
        for a in r["assets"]:
            name = a["name"]
            require(name in expected and name not in found and a["state"] == "uploaded"
                    and a["digest"] == expected[name], "Unexpected or incorrect draft asset")
            found[name] = a["digest"]
        return found
    for name in FILES:
        if name not in inspect():
            subprocess.run(["gh", "release", "upload", tag, str(folder / name), "--repo", REPO], check=True)
    guard()
    require(inspect() == expected, "Incomplete upload")
    result = api(endpoint, "-X", "PATCH", "-F", "draft=false", "-f", "make_latest=true", "-f", "target_commitish=" + sha)
    require(not result["draft"] and result["tag_name"] == tag, "Publication failed")
    print(result["html_url"])


if __name__ == "__main__":
    main()
