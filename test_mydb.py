import os
import pytest
from mydb import MyDB

TEST_FILE = "test_mydb.db"

def remove_test_file():
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)

@pytest.fixture
def mydb():
    remove_test_file()         
    yield MyDB(TEST_FILE)   
    remove_test_file()          

def describe_mydb():

    def the_file_is_created_if_it_doesn_t_exist(mydb):
        assert os.path.exists(TEST_FILE)

    def my_db_is_empty_if_the_file_doesn_t_exist(mydb):
        assert mydb.loadStrings() == []

    def it_can_save_a_string_to_an_empty_database(mydb):
        mydb.saveString("hello")
        assert mydb.loadStrings() == ["hello"]

    def it_can_save_another_string_to_the_end_of_the_database(mydb):
        mydb.saveString("hello")
        mydb.saveString("world")
        assert mydb.loadStrings() == ["hello", "world"]

    def it_can_replace_the_database_with_a_new_list_of_strings(mydb):
        mydb.saveString("hello")
        mydb.saveStrings(["goodbye", "world"])
        assert mydb.loadStrings() == ["goodbye", "world"]

    def data_is_still_there_if_the_database_is_reopened(mydb):
        mydb.saveString("hello")
        new_db = MyDB(TEST_FILE)
        assert new_db.loadStrings() == ["hello"]