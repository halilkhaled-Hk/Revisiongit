from login import login, logout


def test_login_reussi():
    assert login("admin", "1234") is True


def test_login_echoue():
    assert login("user", "wrongpass") is False


def test_logout():
    assert logout("admin") is True
