import pytest

from sankritix.knowledge import (
    TRADITIONS,
    cbse_class_levels,
    quiz_questions,
    traditions_for_class_level,
    validate_traditions,
)


def test_every_training_label_has_learning_content() -> None:
    validate_traditions(
        [
            "gond",
            "kalighat",
            "kangra",
            "kerala",
            "madhubani",
            "mandana",
            "pichwai",
            "warli",
        ]
    )


def test_learning_cards_include_context_sources_and_quiz() -> None:
    for tradition in TRADITIONS.values():
        assert tradition["region"]
        assert tradition["history"]
        assert tradition["materials"]
        assert tradition["visual_language"]
        assert tradition["cultural_context"]
        assert tradition["sources"]
        assert all(url.startswith("https://") for _, url in tradition["sources"])
        assert tradition["question"]["answer"] in tradition["question"]["options"]


def test_every_tradition_has_three_valid_quiz_questions() -> None:
    for tradition_name in TRADITIONS:
        questions = quiz_questions(tradition_name)
        assert len(questions) == 3
        for question in questions:
            assert question["prompt"]
            assert question["answer"] in question["options"]
            assert question["explanation"]


def test_unknown_model_label_has_explicit_error() -> None:
    with pytest.raises(ValueError, match="No learning content is available"):
        validate_traditions(["unlisted-tradition"])


def test_every_tradition_has_a_syllabus_mapping() -> None:
    for tradition_name, tradition in TRADITIONS.items():
        syllabus = tradition.get("syllabus")
        assert syllabus, f"{tradition_name} is missing a 'syllabus' entry"
        assert syllabus.get("class") is not None
        assert syllabus.get("chapter")


def test_cbse_syllabus_traditions_are_present() -> None:
    # The CBSE Class 11/12 "History of Indian Art" syllabus topics added
    # alongside the classifier's eight trained labels.
    cbse_only_traditions = [
        "bhimbetka",
        "ajanta",
        "pala",
        "western_indian_jain",
        "mughal",
        "deccani",
        "mewar",
        "bundi_kota",
        "kishangarh",
        "basohli",
        "guler",
        "company_school",
        "bengal_school",
        "modern_indian_art",
    ]
    for tradition_name in cbse_only_traditions:
        assert tradition_name in TRADITIONS
        questions = quiz_questions(tradition_name)
        assert len(questions) == 3


def test_class_level_filter_only_returns_matching_traditions() -> None:
    levels = cbse_class_levels()
    assert 11 in levels
    assert 12 in levels

    for level in levels:
        matches = traditions_for_class_level(level)
        assert matches, f"No traditions found for level {level!r}"
        for name in matches:
            assert TRADITIONS[name]["syllabus"]["class"] == level

    # No filter returns every tradition, regardless of syllabus mapping.
    assert sorted(traditions_for_class_level(None)) == sorted(TRADITIONS)
