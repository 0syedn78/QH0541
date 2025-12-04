import os
import sqlite3
import time
import xml.etree.ElementTree as ET
from datetime import datetime
import pytest
import self


#Mock Stringvar for testing without need of interaction with GUI
class MockVar:
    def __init__(self, value):
        self.value = value

    def get(self):
        return self.value

from LoginScript import *

DB_NAME = "C:\\Users\\Admin\\\Downloads\\test_db.db")
XML_FILE = "test_Loginxml.xml"

#Ensure a clean database is used before each test begins
@pytest.fixture(autouse=True)
def setup_db():
    db = sqlite3.connect(DB_NAME)
    cursor = db.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS login_details (User_Login TEXT PRIMARY KEY, User_Password TEXT)")
    cursor.execute("DELETE FROM Login_details")
    db.commit()
    db.close()
    yield

#Clean XML File (make it empty)
    if os.path.exists(XML_FILE):
        os.remove(XML_FILE)

#-----------FUNCTIONAL TEST------------------
def test_register_and_Login():
    username = MockVar("bob")
    password = MockVar("securepassword1234")
    register_new()
    result = validateLogin()
    assert result is True, "Unable to register or log in - ERROR"

def test_export_create_xml():
    username = MockVar("bob")
    password = MockVar("securepassword1234")
    register_new()
    export_to_xml()
    assert os.path.exists(XML_FILE)

 #----- non functional file------

def test_export_create_xml():
    username = MockVar("harry3")
    password = MockVar("securePass1234")
    register_new()
    start_time = time.time()
    export_to_xml()
    duration = time.time() - start_time
    assert duration < 1.5, "Took longer than 1.5s"

def test_xml_file_size():
    for i in range(10):
        username = MockVar(f"Bob {i}")
        password = MockVar("securePass1234")
        register_new()
    export_to_xml()
    size =os.path.getsize(XML_FILE)
    assert size < 100000, "file size is larger than 10kb"

#---- Acceptance Test --------
def test_minimum_length_rule():
    username = MockVar("abc")
    password = MockVar("securePass1234")
    result = register_new()
    assert result == "Incorrect length for username", "App not checking the length"

# ------- Smoke test ----------
def test_app_smoke():
    try:
        export_to_xml()
        import_xml()
        assert True
    except Exception:
        assert False