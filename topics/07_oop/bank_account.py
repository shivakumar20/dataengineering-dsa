"""Encapsulation and validation.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


class BankAccount:
    """An account with an owner and a read-only balance.

    - BankAccount("Asha", 100); the opening balance defaults to 0
    - .balance is a property without a setter
    - deposit / withdraw raise ValueError for amounts <= 0; withdraw also if funds are short
    - BankAccount.from_string("Asha:100") is a classmethod
    - repr() gives BankAccount('Asha', 100)
    - two accounts are equal if owner and balance match

    Similar online: https://leetcode.com/problems/simple-bank-system/ (Medium)
        There: one bank with many numbered accounts; return False instead of raising.
    """

    def __init__(self, owner, balance=0):
        raise NotImplementedError
