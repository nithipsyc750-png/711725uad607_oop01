from abc import ABC, abstractmethod


class Item(ABC):
    def __init__(self, title):
        self.title = title

    @abstractmethod
    def borrow(self):
        pass

    @abstractmethod
    def give_back(self):
        pass

    @abstractmethod
    def describe(self):
        pass

    def loan_days(self):
        return 14

    def __str__(self):
        return self.describe()