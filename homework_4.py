class Contact:
    def __init__(self, name, phone_number):
        if Contact.validate_phone_number(phone_number):
            self.name = name
            self.phone_number = phone_number
        else:
            raise ValueError("Номер телефона должен содержать ровно 10 цифр.")

    @staticmethod
    def validate_phone_number(phone_number):
        return phone_number.isdigit() and len(phone_number) == 10


class ContactList:
    all_contacts = []

    @classmethod
    def add_contact(cls, name, phone_number):
        if Contact.validate_phone_number(phone_number):
            new_contact = Contact(name, phone_number)
            cls.all_contacts.append(new_contact)
        else:
            raise ValueError("Ошибка: номер телефона должен содержать ровно 10 цифр.")

print(ContactList.all_contacts)

ContactList.add_contact("Акишева Алия", "0700100200")
ContactList.add_contact("Азатбеков Марлен", "0500123456")

for contact in ContactList.all_contacts:
    print(contact.name, contact.phone_number)

ContactList.add_contact("Доутова Дария", "5551234")

class Contact:
    def __init__(self, contact_id, name, phone_number):
        if Contact.validate_phone_number(phone_number):
            self.id = contact_id
            self.name = name
            self.phone_number = phone_number
        else:
            raise ValueError("Номер телефона должен содержать ровно 10 цифр.")

    @staticmethod
    def validate_phone_number(phone_number):
        return phone_number.isdigit() and len(phone_number) == 10


class ContactList:
    all_contacts = []
    last_id = 0

    @classmethod
    def add_contact(cls, name, phone_number):
        if Contact.validate_phone_number(phone_number):
            cls.last_id += 1
            new_contact = Contact(cls.last_id, name, phone_number)
            cls.all_contacts.append(new_contact)
        else:
            raise ValueError("Ошибка: номер телефона должен содержать ровно 10 цифр.")

    @classmethod
    def remove_contact(cls, contact_id):
        for contact in cls.all_contacts:
            if contact.id == contact_id:
                cls.all_contacts.remove(contact)
                print(f"Контакт с id={contact_id} удалён.")
                return
        print(f"Контакт с id={contact_id} не найден.")

ContactList.add_contact("Акишева Алия", "0700100200")
ContactList.add_contact("Азатбеков Марлен", "0500123456")

for contact in ContactList.all_contacts:
    print(contact.id, contact.name, contact.phone_number)

ContactList.remove_contact(1)
ContactList.remove_contact(5)
