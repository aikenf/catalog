import unittest
from unittest.mock import patch

from scripts import build_catalog


class LatestVersionTests(unittest.TestCase):
    def test_latest_release_tag_takes_precedence(self):
        with patch.object(
            build_catalog,
            "http_request_json",
            return_value=({"tag_name": "v2.4.0"}, {}),
        ) as request:
            version = build_catalog.fetch_latest_version("aikenf", "catalog", "token")

        self.assertEqual(version, "v2.4.0")
        request.assert_called_once()

    def test_latest_repository_tag_is_used_without_a_release(self):
        with patch.object(
            build_catalog,
            "http_request_json",
            side_effect=[
                build_catalog.HttpStatusError(404, "release", "Not Found"),
                ([{"name": "v1.2.0"}], {}),
            ],
        ):
            version = build_catalog.fetch_latest_version("aikenf", "catalog", "token")

        self.assertEqual(version, "v1.2.0")

    def test_release_api_errors_other_than_not_found_are_not_hidden(self):
        with patch.object(
            build_catalog,
            "http_request_json",
            side_effect=build_catalog.HttpStatusError(403, "release", "Forbidden"),
        ):
            with self.assertRaises(build_catalog.HttpStatusError):
                build_catalog.fetch_latest_version("aikenf", "catalog", "token")


if __name__ == "__main__":
    unittest.main()
