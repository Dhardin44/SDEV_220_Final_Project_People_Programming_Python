# Classes regarding people objects for workshop participants and instructors

from workshop import Workshop

class Person:

    def __init__(self, first_name: str, last_name: str, exp_lvl: int, workshops_attending: list[Workshop] | None = None):
        self.first_name = first_name
        self.last_name = last_name
        self.exp_lvl = exp_lvl
        self.workshops_attending = workshops_attending if workshops_attending is not None else []

class Instructor(Person):

    def __init__(self, first_name, last_name, exp_lvl, workshops_attending = None, classes: list[Workshop] | None = None):
        super().__init__(first_name, last_name, exp_lvl, workshops_attending)

        self.classes = classes if classes is not None else []