import json
import unittest
from unittest.mock import patch

import build_tree as build


class DirectoryReleaseTest(unittest.TestCase):
    skill = "skills/firstpromoter-integrate/SKILL.md"

    def package(self, version, instructions):
        skill = f'---\nmetadata:\n  version: "{version}" # x-release-please-version\n---\n{instructions}'
        blobs = {
            build.MANIFEST: json.dumps({"name": "firstpromoter", "version": version}),
            self.skill: skill,
            "README.md": "FirstPromoter skills",
        }
        return {path: {"mode": "100644", "type": "blob", "sha": blob} for path, blob in blobs.items()}

    def release(self, instructions="Track referrals.", add_icon=False, submitted=None):
        previous = self.package("1.2.4", "Track referrals.")
        source = self.package("1.2.8", instructions)
        source[build.README] = source.pop("README.md")
        if add_icon:
            source[build.ICON] = {"mode": "100644", "type": "blob", "sha": "icon"}
        # Use the blob contents as IDs so both revisions can be read without a repository.
        with patch.object(build, "tree", return_value=source), patch.object(
            build, "git", side_effect=lambda command, kind, sha: sha.encode()
        ):
            result = build.directory_tree("HEAD", previous, previous if submitted is None else submitted)
        return {entry["path"]: entry["sha"] for entry in result}

    def test_version_bumps_do_not_publish(self):
        self.assertEqual(self.release(), {})

    def test_packaging_the_listing_icon_does_not_change_the_text(self):
        previous = self.package("1.2.4", "Track referrals.")
        expected = {path: entry["sha"] for path, entry in previous.items()}
        self.assertEqual(self.release(add_icon=True), {**expected, build.ICON: "icon"})

    def test_repairs_a_rejected_submission_even_if_the_candidate_matches_the_serving_release(self):
        rejected = self.package("1.2.8", "Track referrals.")
        expected = self.package("1.2.4", "Track referrals.")
        self.assertEqual(self.release(submitted=rejected), {path: entry["sha"] for path, entry in expected.items()})

    def test_a_real_skill_change_publishes_the_new_version(self):
        changed = self.release(instructions="Track refunds.")
        self.assertIn("Track refunds.", changed[self.skill])
        self.assertEqual(json.loads(changed[build.MANIFEST])["version"], "1.2.8")
