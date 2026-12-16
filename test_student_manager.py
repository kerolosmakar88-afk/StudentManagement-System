import pytest
from student_manager import add_student, list_students, find_student, remove_student


def test_add_student():
    students = {}
    add_student(students, "1001", "Mona", 20, "Engineering")
    assert students["1001"]["name"] == "Mona"


def test_list_students():
    students = {"1001": {"name": "Mona", "age": 20, "department": "Engineering"}}
    assert len(list_students(students)) == 1


def test_find_student():
    students = {"1001": {"name": "Mona", "age": 20, "department": "Engineering"}}
    assert find_student(students, "1001")["name"] == "Mona"


def test_remove_student():
    students = {"1001": {"name": "Mona", "age": 20, "department": "Engineering"}}
    assert remove_student(students, "1001") is True
    assert "1001" not in students


def test_remove_missing_student():
    assert remove_student({}, "9999") is False


@pytest.mark.parametrize("student_id,name,age,department", [
    ("", "Mona", 20, "Engineering"),
    ("1001", "", 20, "Engineering"),
    ("1001", "Mona", 0, "Engineering"),
    ("1001", "Mona", 20, ""),
])
def test_reject_invalid_student_data(student_id, name, age, department):
    with pytest.raises(ValueError):
        add_student({}, student_id, name, age, department)

def test_count_students():
    students = {"1001": {"name": "Mona", "age": 20, "department": "Engineering"}}
    assert len(students) == 1
