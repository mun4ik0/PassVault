import pytest
from contextlib import nullcontext
from database import Database
from exceptions import AlreadyInDb, NonExistentEntry, EmptyInput


@pytest.fixture
def db():
    db = Database()
    db.data = {
        "title1": {"username1": "password1"},
        "title2": {"username2": "password2"},
        "title3": {"username3": "password3"},
        "title4": {"username4": "password4"},
    }
    return db


@pytest.mark.parametrize("title, username, output", [
    ("title1", "username1", True),
    ("title2", "username2", True),
    ("title1", "username2", False),
    ("unknown_title", "username1", False),
])
def test_exists(db, title, username, output):
    assert db.exists(title, username) is output


@pytest.mark.parametrize("title, username, password, expectation", [
    ("title5", "username5", "password5", nullcontext()),
    ("title1", "username1", "password1", pytest.raises(AlreadyInDb)),
    ("", "username5", "password5", pytest.raises(EmptyInput)),
    ("title5", "", "password5", pytest.raises(EmptyInput)),
    ("title5", "username5", "", pytest.raises(EmptyInput)),
])
def test_add_data(db, title, username, password, expectation):
    with expectation:
        db.add_data(title, username, password)
        assert db.data[title][username] == password


@pytest.mark.parametrize("title, username, expectation", [
    ("title1", "username1", nullcontext()),
    ("non_existent_title", "username1", pytest.raises(NonExistentEntry)),
    ("title1", "wrong_username", pytest.raises(NonExistentEntry)),
    ("non_existent_title", "wrong_username", pytest.raises(NonExistentEntry)),
    ("", "username1", pytest.raises(EmptyInput)),
    ("title1", "", pytest.raises(EmptyInput)),
])
def test_delete_data(db, title, username, expectation):
    with expectation:
        db.delete_data(title, username)
        assert not db.exists(title, username)


@pytest.mark.parametrize("search_query, result", [
    ("t", {
        "title1": {"username1": "password1"},
        "title2": {"username2": "password2"},
        "title3": {"username3": "password3"},
        "title4": {"username4": "password4"},
    }),
    ("$", {}),
    ("T", {
        "title1": {"username1": "password1"},
        "title2": {"username2": "password2"},
        "title3": {"username3": "password3"},
        "title4": {"username4": "password4"},
    }),
])
def test_search_data(db, search_query, result):
    assert db.search_data(search_query) == result


@pytest.mark.parametrize("title, username, new_data, expectation", [
    ("title1", "username1", "new_password", nullcontext()),
    ("title", "username1", "new_password", pytest.raises(NonExistentEntry)),
    ("title1", "wrong_username", "new_password", pytest.raises(NonExistentEntry)),
    ("", "username1", "new_password", pytest.raises(EmptyInput)),
    ("title1", "", "new_password", pytest.raises(EmptyInput)),
    ("title1", "username1", "", pytest.raises(EmptyInput)),
])
def test_change_data(db, title, username, new_data, expectation):
    with expectation:
        db.change_data(title, username, new_data)
        assert db.data[title][username] == new_data
