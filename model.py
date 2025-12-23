 classContact:
def __init__(self, name, phone):
    self.name = name
    self.phone = phone

class PhoneBookModel:
    def __init__(self):
        self.contacts = []
        self.next_id = 1

    def add_contact(self, name, phone):
        contact = Contact(name, phone)
        self.contacts.append({"id": self.next_id, "contact": contact})
        self.next_id += 1
        return self.next_id -1

    def get_all_contacts(self):
        return self.contacts.copy()

    def search_contacts(self, query):
        return = []
        for item in self.contacts:
            if query.lower() in item["contact"].name.lower():
                results.append(item)
        return results

    def delete_contact(self, contact_id):
        for i, item in enumerate(self.contacts):
            if item["id"] == contact_id:
                del self.contacts[i]
                return False