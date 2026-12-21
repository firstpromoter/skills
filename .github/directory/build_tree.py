"""Print the Claude directory tree for GitHub's Git API, or [] for a version-only release."""

import json
import re
import subprocess
import sys


MANIFEST = ".claude-plugin/plugin.json"
ICON = ".claude-plugin/icon.png"
README = ".github/directory/README.md"
FILES = (MANIFEST, ICON, "assets/icon.png", ".mcp.json", "skills", "LICENSE.md", README)


def git(*args):
    return subprocess.check_output(["git", *args])


def tree(revision, *paths):
    entries = {}
    for record in git("ls-tree", "-rz", revision, "--", *paths).split(b"\0"):
        if record:
            metadata, path = record.decode().split("\t", 1)
            mode, kind, sha = metadata.split()
            entries[path] = {"mode": mode, "type": kind, "sha": sha}
    return entries


def skill_without_release_version(entry):
    blob = git("cat-file", "blob", entry["sha"])
    frontmatter, separator, body = blob.partition(b"\n---\n")
    if not separator or not frontmatter.startswith(b"---\n"):
        return blob
    frontmatter = re.sub(
        rb'(?m)^  version: "[^"\n]+" # x-release-please-version$', b'  version: ""', frontmatter
    )
    return frontmatter + separator + body


def manifest_without_version(entry):
    manifest = json.loads(git("cat-file", "blob", entry["sha"]))
    manifest.pop("version", None)
    return manifest


def source_package(revision):
    entries = tree(revision, *FILES)
    entries["README.md"] = entries.pop(README)
    return entries


def directory_tree(source, previous, submitted):
    current = source_package(source)
    for path, entry in current.items():
        old = previous.get(path)
        if not (old and path.startswith("skills/") and path.endswith("/SKILL.md")):
            continue
        if entry["sha"] != old["sha"] and skill_without_release_version(entry) == skill_without_release_version(old):
            entry["sha"] = old["sha"]

    changed = {path for path in current.keys() | previous.keys() if current.get(path) != previous.get(path)}
    if MANIFEST in changed and changed <= {MANIFEST, ICON} and MANIFEST in previous:
        manifest, old = current[MANIFEST], previous[MANIFEST]
        if manifest["mode"] == old["mode"] and manifest_without_version(manifest) == manifest_without_version(old):
            # A directory listing icon can ship without rewriting any plugin text.
            current[MANIFEST] = old
    if current == submitted:
        return []
    return [{"path": path, **entry} for path, entry in sorted(current.items())]


if __name__ == "__main__":
    source, submitted_ref, *baseline_release = sys.argv[1:]
    submitted = tree(submitted_ref)
    previous = source_package(baseline_release[0]) if baseline_release else submitted
    print(json.dumps(directory_tree(source, previous, submitted)))
