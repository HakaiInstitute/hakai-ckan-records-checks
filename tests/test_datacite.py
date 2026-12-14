import pytest

from hakai_ckan_records_checks.datacite import Datacite

DOIs = ["10.21966/1.715784"]


@pytest.mark.parametrize("doi", DOIs)
def test_get_doi(doi):
    datacite = Datacite()
    # get_doi returns a (metadata, error_message) tuple
    response, error = datacite.get_doi(doi)
    assert doi
    assert error is None
    assert response["data"]["id"] == doi
