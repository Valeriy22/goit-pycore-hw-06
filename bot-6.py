from collections import UserDict


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not self._validate(value):
            raise ValueError(f"Invalid phone number '{value}': must be exactly 10 digits.")
        super().__init__(value)

    @staticmethod
    def _validate(value):
        return value.isdigit() and len(value) == 10


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        target = self.find_phone(phone)
        if target is None:
            raise ValueError(f"Phone '{phone}' not found in record '{self.name}'.")
        self.phones.remove(target)

    def edit_phone(self, old_phone, new_phone):
        target = self.find_phone(old_phone)
        if target is None:
            raise ValueError(f"Phone '{old_phone}' not found in record '{self.name}'.")
        index = self.phones.index(target)
        self.phones[index] = Phone(new_phone)

    def find_phone(self, phone):
        return next((p for p in self.phones if p.value == phone), None)

    def __str__(self):
        phones = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name) -> Record | None:
        return self.data.get(name)

    def delete(self, name):
        if name not in self.data:
            raise KeyError(f"Contact '{name}' not found.")
        del self.data[name]


# ── Демонстрація ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    print("── Всі контакти ──")
    for record in book.data.values():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")
    print("\n── Після редагування ──")
    print(john)

    # Пошук конкретного телефону в записі John
    found_phone = john.find_phone("5555555555")
    print(f"\n── Знайдений телефон ──\n{john.name}: {found_phone}")

    # Видалення запису Jane
    book.delete("Jane")
    print("\n── Після видалення Jane ──")
    for record in book.data.values():
        print(record)

    # Демонстрація валідації
    print("\n── Валідація ──")
    try:
        Phone("123")
    except ValueError as e:
        print(e)

    try:
        book.delete("Jane")
    except KeyError as e:
        print(e)
```

**Архітектура системи:**
```
Field               ← базовий клас (зберігає value)
  ├── Name          ← ім'я контакту (без додаткової логіки)
  └── Phone         ← номер телефону з валідацією (10 цифр)

Record              ← один контакт (Name + список Phone)
  ├── add_phone()
  ├── remove_phone()
  ├── edit_phone()
  └── find_phone()

AddressBook(UserDict) ← вся книга контактів (dict під капотом)
  ├── add_record()
  ├── find()
  └── delete()
```

**Очікуваний вивід:**
```
── Всі контакти ──
Contact name: John, phones: 1234567890; 5555555555
Contact name: Jane, phones: 9876543210

── Після редагування ──
Contact name: John, phones: 1112223333; 5555555555

── Знайдений телефон ──
John: 5555555555

── Після видалення Jane ──
Contact name: John, phones: 1112223333; 5555555555

── Валідація ──
Invalid phone number '123': must be exactly 10 digits.
"Contact 'Jane' not found."
