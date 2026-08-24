"""Unit tests for YouTube Trends data formatting."""

import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT_PATH = Path(__file__).parents[1] / "youtube_parser.py"


def load_script_module():
    """Load the script with lightweight dependency stubs for unit tests."""
    google_api = types.ModuleType("googleapiclient")
    discovery = types.ModuleType("googleapiclient.discovery")
    errors = types.ModuleType("googleapiclient.errors")
    discovery.build = lambda *args, **kwargs: None
    errors.HttpError = Exception

    openpyxl = types.ModuleType("openpyxl")
    openpyxl.Workbook = object

    dependencies = {
        "googleapiclient": google_api,
        "googleapiclient.discovery": discovery,
        "googleapiclient.errors": errors,
        "openpyxl": openpyxl,
    }
    with patch.dict(sys.modules, dependencies):
        spec = importlib.util.spec_from_file_location("youtube_parser_test", SCRIPT_PATH)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return module


class VideoRowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.script = load_script_module()

    def test_video_row_formats_api_data(self):
        video = {
            "id": "abc123",
            "snippet": {
                "title": "Test video",
                "publishedAt": "2026-08-24T12:00:00Z",
            },
            "statistics": {"viewCount": "42"},
        }

        self.assertEqual(
            self.script.video_row("Ukraine", video),
            [
                "Ukraine",
                "Test video",
                "2026-08-24",
                "42",
                "https://www.youtube.com/watch?v=abc123",
            ],
        )

    def test_video_row_uses_defaults_for_missing_data(self):
        row = self.script.video_row("Ukraine", {})

        self.assertEqual(row[0], "Ukraine")
        self.assertEqual(row[1], "Невідома назва")
        self.assertEqual(row[2], "Невідомо")
        self.assertEqual(row[3], "Невідомо")
        self.assertEqual(row[4], "https://www.youtube.com/watch?v=")


if __name__ == "__main__":
    unittest.main()
