import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import build_latest_posts_feed as feed


class LatestPostsFeedTests(unittest.TestCase):
    def test_check_timestamp_is_preserved_but_posts_are_regenerated(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            posts = root / "posts"
            posts.mkdir()
            (posts / "example.md").write_text(
                "---\ntitle: Current title\ndate: 2026-12-17\ntags: [GIS]\n---\nBody\n",
                encoding="utf-8",
            )
            reference = root / "reference.json"
            reference.write_text(json.dumps({"generated_at": "2020-01-01T00:00:00+00:00", "posts": [{"title": "Stale"}]}))
            output = root / "docs" / "latest-posts.json"
            # The script prints a path relative to ROOT.
            with patch.object(feed, "ROOT", root), patch.object(feed, "POSTS_DIR", posts), patch.object(feed, "OUTPUT_PATH", output), patch.object(sys, "argv", ["build_latest_posts_feed.py", "--preserve-generated-at-from", str(reference)]):
                feed.main()
            result = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(result["generated_at"], "2020-01-01T00:00:00+00:00")
            self.assertEqual(result["posts"][0]["title"], "Current title")
            self.assertNotEqual(result["posts"], json.loads(reference.read_text())["posts"])

    def test_normal_build_still_generates_current_timestamp(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            posts = root / "posts"
            posts.mkdir()
            output = root / "docs" / "latest-posts.json"
            with patch.object(feed, "ROOT", root), patch.object(feed, "POSTS_DIR", posts), patch.object(feed, "OUTPUT_PATH", output), patch.object(sys, "argv", ["build_latest_posts_feed.py"]):
                feed.main()
            result = json.loads(output.read_text(encoding="utf-8"))
            self.assertTrue(result["generated_at"].endswith("+00:00"))
            self.assertEqual(result["posts"], [])


if __name__ == "__main__":
    unittest.main()
