from validators import login

def test_valid_login():
    assert login("admin", "1234") == "Login successful"

def test_invalid_username():
    assert login("user", "1234") == "Invalid username or password"

def test_invalid_password():
    assert login("admin", "wrong") == "Invalid username or password"

def test_both_invalid():
    assert login("user", "wrong") == "Invalid username or password"

#test cases added by me
def test_empty_username():
    assert login("", "1234") == "Invalid username or password"

def test_empty_password():
    assert login("admin", "") == "Login successful"