from abc import ABC, abstractmethod

class User(ABC):
    def __init__(self, name, age, contact, address, sticker_code=None, qr_file=None):
        self._name = name
        self._age = age
        self._contact = contact
        self._address = address
        self.sticker_code = sticker_code
        self.qr_file = qr_file

    @abstractmethod
    def get_type(self):
        pass

    def name(self): return self._name
    def age(self): return self._age
    def contact(self): return self._contact
    def address(self): return self._address

class Student(User):
    def __init__(self, name, age, contact, address, sr_code, sticker_code=None, qr_file=None):
        super().__init__(name, age, contact, address, sticker_code, qr_file)
        self.sr_code = sr_code
    def get_type(self): return "Student"

class Professor(User):
    def __init__(self, name, age, contact, address, department, sticker_code=None, qr_file=None):
        super().__init__(name, age, contact, address, sticker_code, qr_file)
        self.department = department
    def get_type(self): return "Professor"

class Worker(User):
    def __init__(self, name, age, contact, address, work_type, sticker_code=None, qr_file=None):
        super().__init__(name, age, contact, address, sticker_code, qr_file)
        self.work_type = work_type
    def get_type(self): return "Worker"

class Parent(User):
    def get_type(self): return "Parent"
