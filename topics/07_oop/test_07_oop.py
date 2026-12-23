import pytest


def test_bank_account():
    from bank_account import BankAccount

    acc = BankAccount("Asha", 100)
    acc.deposit(50)
    acc.withdraw(30)
    assert acc.balance == 120
    with pytest.raises(AttributeError):
        acc.balance = 1_000_000
    acc.deposit(1)
    acc.withdraw(121)  # taking out everything is allowed
    assert acc.balance == 0
    for bad in (lambda: acc.deposit(0), lambda: acc.withdraw(0), lambda: acc.withdraw(-1), lambda: acc.withdraw(1)):
        with pytest.raises(ValueError):
            bad()
    assert BankAccount("Ravi").balance == 0
    assert repr(BankAccount.from_string("Asha:100")) == "BankAccount('Asha', 100)"
    assert BankAccount("A", 1) == BankAccount("A", 1) != BankAccount("A", 2)

    class Savings(BankAccount):
        pass

    assert type(Savings.from_string("A:1")) is Savings


def test_data_source():
    from data_sources import DataSource, FilteredSource, ListSource

    with pytest.raises(TypeError):
        DataSource()
    rows = ListSource([{"n": 1}, {"n": 2}, {"n": 3}])
    big = FilteredSource(rows, lambda row: row["n"] > 1)
    odd = FilteredSource(big, lambda row: row["n"] % 2)
    assert rows.count() == 3
    assert big.count() == 2
    assert odd.read() == [{"n": 3}]


def test_inventory():
    from inventory import Inventory

    inv = Inventory({"pen": 2, "cap": 1})
    assert (inv["pen"], inv["ink"], len(inv)) == (2, 0, 2)
    assert "pen" in inv and "ink" not in inv
    assert list(inv) == ["cap", "pen"]
    both = inv + Inventory({"pen": 3, "ink": 4})
    assert (both["pen"], both["ink"], both["cap"], inv["pen"]) == (5, 4, 1, 2)
    inv["pen"] = 0
    assert "pen" not in inv
    with pytest.raises(ValueError):
        inv["cap"] = -1
    assert len(Inventory()) == 0
