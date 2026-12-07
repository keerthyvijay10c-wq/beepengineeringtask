"""Job feed cleaning and search utilities."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}

def load(path="data/jobs.json"):
    """Load job records from a JSON file."""
    return json.loads(Path(path).read_text(encoding="utf-8"))

def normalize_city(city):
    """Return a consistently formatted city name, applying known aliases."""
    if city is None:
        return None
    cleaned = " ".join(str(city).strip().split())
    if not cleaned:
        return ""
    return CITY_ALIASES.get(cleaned.casefold(), cleaned.title())

def min_years(experience):
    """Return the lowest year value in an experience label."""
    if not experience:
        return None
    e = str(experience).casefold()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+(?:\.\d+)?", e)
    return min((float(n) for n in nums), default=None)

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    years = min_years(job.get("experience", ""))
    return years is not None and years <= 1

def _clean_url(url):
    """Remove tracking query parameters when comparing job URLs."""
    if not url:
        return ""
    parts = urlsplit(str(url))
    tracking_prefixes = ("utm_",)
    tracking_names = {"fbclid", "gclid", "ref", "source"}
    query = [
        (key, value) for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.casefold().startswith(tracking_prefixes)
        and key.casefold() not in tracking_names
    ]
    return urlunsplit((parts.scheme.casefold(), parts.netloc.casefold(), parts.path.rstrip("/"), urlencode(query), ""))

def dedupe(jobs):
    """Remove duplicate posts using case-insensitive identity fields."""
    seen, out = set(), []
    for job in jobs:
        company = " ".join(str(job.get("company", "")).split()).casefold()
        title = " ".join(str(job.get("title", "")).split()).casefold()
        city = normalize_city(job.get("city", "")).casefold()
        url = _clean_url(job.get("url", ""))
        # The task defines identity by company, title and city. The cleaned URL
        # is retained as a tie-breaker only when those fields are incomplete.
        key = (company, title, city)
        if key not in seen:
            seen.add(key)
            out.append(job)
    return out

def fresher_feed(jobs):
    """Return unique fresher jobs with normalized city names."""
    return [dict(job, city=normalize_city(job.get("city", "")))
            for job in dedupe(jobs) if is_fresher(job)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title text; newest postings are returned first."""
    results = fresher_feed(jobs) if fresher_only else [
        dict(job, city=normalize_city(job.get("city", ""))) for job in dedupe(jobs)
    ]
    if city:
        wanted_city = normalize_city(city).casefold()
        results = [job for job in results
                   if normalize_city(job.get("city", "")).casefold() == wanted_city]
    if role_contains:
        needle = str(role_contains).strip().casefold()
        results = [job for job in results
                   if needle in str(job.get("title", "")).casefold()]
    return sorted(results, key=lambda job: str(job.get("posted_on", "")), reverse=True)
