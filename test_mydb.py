# ============================================================
# PART 2: SYSTEM TEST SUITE (35%)
# Tools: pytest, pytest-describe, pytest-spec (no mocks!)
# Tests the real thing with a real file.
#
#   mydb fixture    = cleans up BEFORE and AFTER every test, so
#                     leftover or planted files can't break them
#   describe_mydb   = the tests
#
# Run: python -m pytest test_mydb.py --spec
# ============================================================

import os
import pytest
from mydb import MyDB

# A name only my tests use, because the fixture DELETES this file
TEST_FILE = "test_mydb.db"

# Check that the file exists first, because deleting a missing file is an error
def remove_test_file():
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)

# FIXTURE: above yield runs BEFORE each test, below yield runs AFTER.
#   Before = protects my tests from leftover or planted files
#   After  = leaves things clean, even if the test fails
# To prove it works: echo "garbage" > test_mydb.db   then run the tests
@pytest.fixture
def mydb():
    remove_test_file()         
    yield MyDB(TEST_FILE)   
    remove_test_file()          

# No mocks here. These tests use the real MyDB and a real file.
def describe_mydb():

    def the_file_is_created_if_it_doesn_t_exist(mydb):
        assert os.path.exists(TEST_FILE)

    # STARTING STATE: a brand-new database is an empty list
    def my_db_is_empty_if_the_file_doesn_t_exist(mydb):
        assert mydb.loadStrings() == []

    def it_can_save_a_string_to_an_empty_database(mydb):
        mydb.saveString("hello")
        assert mydb.loadStrings() == ["hello"]

    # ADDS TO THE END: saveString keeps what was already there, in order
    def it_can_save_another_string_to_the_end_of_the_database(mydb):
        mydb.saveString("hello")
        mydb.saveString("world")
        assert mydb.loadStrings() == ["hello", "world"]

    # REPLACES: save something first, so there is something to replace.
    # Starting empty would miss a bug where saveStrings adds instead of replacing.
    def it_can_replace_the_database_with_a_new_list_of_strings(mydb):
        mydb.saveString("hello")
        mydb.saveStrings(["goodbye", "world"])
        assert mydb.loadStrings() == ["goodbye", "world"]

    # REOPEN: a second MyDB on the same file proves the data was really saved
    def data_is_still_there_if_the_database_is_reopened(mydb):
        mydb.saveString("hello")
        new_db = MyDB(TEST_FILE)
        assert new_db.loadStrings() == ["hello"]