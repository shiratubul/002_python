class Person:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def first(self):
        return self._first

    @first.setter
    def first(self, value):
        if len(value) < 2:
            raise ValueError("at least 2 char long")
        self._first = value

    @property
    def last(self):
        return self._last

    @last.setter
    def last(self, value):
        if len(value) < 2:
            raise ValueError("at least 2 char long")
        self._last = value
