import unittest
from unittest.mock import patch

from job_discovery import fetch_description, fetch_jobs, filter_jobs


class DiscoveryTests(unittest.TestCase):
    @patch("job_discovery._read_json")
    def test_search_filters_valid_jobs_and_deduplicates(self, request):
        listing = {
            "id": 42, "title": "Data Analyst",
            "location": {"name": "Remote, US"},
            "absolute_url": "https://example.com/jobs/42",
        }
        request.return_value = {"jobs": [
            listing, listing,
            {**listing, "id": 43, "absolute_url": "javascript:alert(1)"},
        ]}

        jobs = fetch_jobs("gitlab")

        request.assert_called_once_with("gitlab/jobs")
        self.assertEqual(len(jobs), 1)
        self.assertEqual(filter_jobs(jobs, "GitLab analyst", "remote"), jobs)
        self.assertEqual(filter_jobs(jobs, "engineer", "remote"), [])
        self.assertEqual(filter_jobs(jobs, "analyst", "Charlotte"), [])

    @patch("job_discovery._read_json")
    def test_description_keeps_requirement_boundaries_and_strips_tags(self, request):
        request.side_effect = [
            {"jobs": [{"id": 42, "title": "Analyst", "absolute_url": "https://example.com"}]},
            {"content": "&lt;h2&gt;Required&lt;/h2&gt;&lt;li&gt;SQL &amp;amp; Python&lt;/li&gt;"
                        "&lt;script&gt;hidden&lt;/script&gt;&lt;p&gt;Preferred: Git&lt;/p&gt;"},
        ]

        job, = fetch_jobs("gitlab")

        self.assertEqual(fetch_description(job), "Required\nSQL & Python\nPreferred: Git")
        request.assert_called_with("gitlab/jobs/42")

    @patch("job_discovery._read_json")
    def test_unknown_board_rejected_without_network_request(self, request):
        with self.assertRaises(ValueError):
            fetch_jobs("../unknown")
        request.assert_not_called()
