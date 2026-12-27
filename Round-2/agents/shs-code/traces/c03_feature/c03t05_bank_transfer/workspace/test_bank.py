import pytest
from bank import Account


def test_deposit_and_balance():
    a = Account()
    assert a.balance() == 0
    a.deposit(100)
    assert a.balance() == 100


def test_withdraw_success():
    a = Account()
    a.deposit(100)
    a.withdraw(30)
    assert a.balance() == 70


def test_withdraw_exact_balance():
    a = Account()
    a.deposit(50)
    a.withdraw(50)
    assert a.balance() == 0


def test_withdraw_insufficient_funds():
    a = Account()
    a.deposit(10)
    with pytest.raises(ValueError):
        a.withdraw(11)
    assert a.balance() == 10


def test_withdraw_invalid_amount():
    a = Account()
    a.deposit(10)
    for bad in (0, -1, -100):
        with pytest.raises(ValueError):
            a.withdraw(bad)
    assert a.balance() == 10


def test_transfer_success():
    a, b = Account(), Account()
    a.deposit(100)
    a.transfer(b, 40)
    assert a.balance() == 60
    assert b.balance() == 40


def test_transfer_insufficient_funds_atomic():
    a, b = Account(), Account()
    a.deposit(10)
    b.deposit(5)
    with pytest.raises(ValueError):
        a.transfer(b, 11)
    assert a.balance() == 10
    assert b.balance() == 5


def test_transfer_invalid_amount_atomic():
    a, b = Account(), Account()
    a.deposit(10)
    for bad in (0, -5):
        with pytest.raises(ValueError):
            a.transfer(b, bad)
    assert a.balance() == 10
    assert b.balance() == 0


def test_transfer_to_self():
    a = Account()
    a.deposit(10)
    a.transfer(a, 4)
    assert a.balance() == 10