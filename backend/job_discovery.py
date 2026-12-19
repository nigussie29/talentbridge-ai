"""Read-only discovery from a fixed set of public employer boards."""

import json
import re
from dataclasses import dataclass
from html import unescape
from html.parser import HTMLParser
from urllib.parse import urlsplit
from urllib.request import urlopen


EMPLOYERS = {"cloudflare": "Cloudflare", "datadog": "Datadog", "gitlab": "GitLab"}
API_ROOT = "https://boards-api.greenhouse.io/v1/boards"
MAX_RESPONSE_BYTES = 8_000_000


@dataclass(frozen=True)
class Job:
    board: str
    id: int
    title: str
    location: str
    url: str

    @property
    def company(self):
        return EMPLOYERS[self.board]


def _read_json(path):
    with urlopen(f"{API_ROOT}/{path}", timeout=6) as response:
        data = response.read(MAX_RESPONSE_BYTES + 1)
    if len(data) > MAX_RESPONSE_BYTES:
        raise ValueError("Employer response exceeded the size limit.")
    result = json.loads(data)
    if not isinstance(result, dict):
        raise ValueError("Invalid employer response.")
    return result


def fetch_jobs(board):
    if board not in EMPLOYERS:
        raise ValueError("Unknown employer.")
    rows = _read_json(f"{board}/jobs").get("jobs")
    if not isinstance(rows, list):
        raise ValueError("Invalid job board.")
    jobs = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        job_id = row.get("id")
        url = row.get("absolute_url")
        title = row.get("title")
        if type(job_id) is not int or not isinstance(title, str) or not title.strip():
            continue
        if not isinstance(url, str):
            continue
        try:
            target = urlsplit(url)
            if target.scheme != "https" or not target.hostname or target.username is not None:
                continue
        except ValueError:
            continue
        location = row.get("location")
        name = location.get("name") if isinstance(location, dict) else None
        jobs[job_id] = Job(board, job_id, title.strip(), str(name or "See employer listing"), url)
    return list(jobs.values())


def filter_jobs(jobs, keywords="", location=""):
    terms = keywords.casefold().split()
    place = location.strip().casefold()
    matches = [
        job for job in jobs
        if all(term in f"{job.title} {job.company}".casefold() for term in terms)
        and place in job.location.casefold()
    ]
    return sorted(matches, key=lambda job: (job.title.casefold(), job.company, job.id))


class _JobText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.hidden += 1
        if tag in {"br", "li", "p", "h1", "h2", "h3", "h4", "div"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style"}:
            self.hidden = max(0, self.hidden - 1)
        if tag in {"li", "p", "div", "h1", "h2", "h3", "h4"}:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)


def fetch_description(job):
    if job.board not in EMPLOYERS or type(job.id) is not int:
        raise ValueError("Unknown job.")
    content = _read_json(f"{job.board}/jobs/{job.id}").get("content")
    if not isinstance(content, str):
        raise ValueError("No job description available.")
    parser = _JobText()
    parser.feed(unescape(content))
    parser.close()
    lines = [re.sub(r"\s+", " ", line).strip() for line in "".join(parser.parts).splitlines()]
    return "\n".join(filter(None, lines))
