def sum_even(numbers: list) -> int:
    """Return the sum of all even integers in the list.
    Return 0 if the list is empty or has no even numbers.
    """
    sum: int = 0
    for num in numbers:
        if num % 2 == 0:
            sum = sum + num

    if sum:
        return sum
    else:
        return 0
    # TODO (Commit 2): Implement this function
    pass


class BankAccount:
    """A simple bank account class."""

    def __init__(self, owner: str, balance: float = 0.0):
        # TODO (Commit 3): Store owner and initial balance
        self.owner: str = owner
        self.balance: float = balance
        pass

    def deposit(self, amount: float) -> bool:
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        # TODO (Commit 3): Implement deposit
        if amount > 0:
            self.balance += amount
            return True
        else:
            return False
        pass

    def withdraw(self, amount: float) -> bool:
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        # TODO (Commit 3): Implement withdraw
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return True
        else:
            return False
        pass

    def get_balance(self) -> float:
        """Return the current balance."""
        # TODO (Commit 3): Return balance
        return self.balance
        pass
