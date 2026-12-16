import pytest

from hakai_ckan_records_checks.hakai import GITHUB_PINNED_URL_RE

BASE = "https://github.com/HakaiInstitute/some-repo"


@pytest.mark.parametrize(
    "url",
    [BASE, BASE + "/", BASE + "/releases", BASE + "/releases/latest"],
)
def test_unpinned_urls_are_checked(url):
    assert not GITHUB_PINNED_URL_RE.match(url)


@pytest.mark.parametrize(
    "url",
    [
        BASE + "/releases/tag/v1.0",
        BASE + "/releases/download/v1.0/data.zip",
        BASE + "/tree/v1.0",
        BASE + "/blob/main/data.csv",
        BASE + "/archive/v1.0.zip",
        BASE + "/commit/abc123",
    ],
)
def test_pinned_urls_skip_release_check(url):
    assert GITHUB_PINNED_URL_RE.match(url)
