from hakai_ckan_records_checks.hakai import find_missing_inverse_related_works


def _rec(record_id, doi, related=()):
    return {
        "record_id": record_id,
        "title": f"Title {record_id}",
        "doi": doi,
        "related_works": [
            {"association-type": t, "aggregate-dataset-identifier_code": code} for t, code in related
        ],
    }


PARENT = "10.21966/parent"
CHILD = "10.21966/child"


def test_reciprocal_links_have_no_issues():
    records = [
        _rec("parent", PARENT, [("isComposedOf", f"https://doi.org/{CHILD}")]),
        _rec("child", CHILD, [("largerWorkCitation", f"https://doi.org/{PARENT}/")]),
    ]
    assert find_missing_inverse_related_works(records) == []


def test_is_part_of_without_has_part_flags_the_parent():
    records = [
        _rec("parent", PARENT),
        _rec("child", CHILD, [("largerWorkCitation", f"https://doi.org/{PARENT}")]),
    ]
    issues = find_missing_inverse_related_works(records)
    assert [i["record_id"] for i in issues] == ["parent"]
    assert issues[0]["message"].startswith("Missing inverse related work:")
    assert "'Is Part Of'" in issues[0]["message"] and "'Has Part'" in issues[0]["message"]


def test_has_part_without_is_part_of_flags_the_child():
    records = [
        _rec("parent", PARENT, [("isComposedOf", f"https://doi.org/{CHILD}")]),
        _rec("child", CHILD),
    ]
    assert [i["record_id"] for i in find_missing_inverse_related_works(records)] == ["child"]


def test_wrong_inverse_type_still_flagged():
    records = [
        _rec("parent", PARENT, [("isComposedOf", f"https://doi.org/{CHILD}")]),
        _rec("child", CHILD, [("crossReference", f"https://doi.org/{PARENT}")]),
    ]
    assert [i["record_id"] for i in find_missing_inverse_related_works(records)] == ["child"]


def test_ignores_non_hakai_unknown_and_ambiguous_links():
    records = [
        _rec(
            "a",
            PARENT,
            [
                ("isComposedOf", "https://doi.org/10.5281/zenodo.1"),  # not a Hakai DOI
                ("isComposedOf", "https://doi.org/10.21966/not-in-catalogue"),
                ("series", f"https://doi.org/{CHILD}"),  # direction not recorded in CKAN
            ],
        ),
        _rec("b", CHILD),
    ]
    assert find_missing_inverse_related_works(records) == []
