
import pytest
from student_manager import add_student, list_students, find_student, remove_student


@pytest.fixture
def students():
    return {
        "1001": {
            "name": "Mona",
            "age": 20,
            "department": "Engineering"
        }
    }


# Normal tests
def test_add_student():
    data = {}
    add_student(data, "1002", "Ali", 21, "IT")
    assert data["1002"]["name"] == "Ali"


def test_list_students(students):
    assert len(list_students(students)) == 1


def test_find_student(students):
    assert find_student(students, "1001")["name"] == "Mona"


# Edge cases
def test_remove_missing_student():
    assert remove_student({}, "9999") is False


def test_find_missing_student():
    assert find_student({}, "9999") is None


def test_remove_student(students):
    assert remove_student(students, "1001") is True
    assert "1001" not in students


# Exception tests
def test_reject_empty_name():
    with pytest.raises(ValueError):
        add_student({}, "1002", "", 20, "IT")


def test_reject_duplicate_id(students):
    with pytest.raises(ValueError):
        add_student(students, "1001", "Ali", 21, "IT")


def test_reject_whitespace_only_name():
    with pytest.raises(ValueError):
        add_student({}, "1003", "   ", 20, "IT")
