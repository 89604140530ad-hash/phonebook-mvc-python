from model import PhoneBookModel
from view import PhoneBookView


class PhoneBookController:
    def __init__(self):
        self.model = PhoneBookModel()
        self.view = PhoneBookView()

    def run(self):
        print("== Телефонная книга (MVC) ===")
        print("Введите 'help' для списка команд")

        while True:
            command = self.view.display_prompt()

            if command == "exit":
                self.view.display_message("До свидания!")
                break
            elif command == "help":
                self.show_help()
            elif command.startswith("add "):
                self.handle_add(command)
            elif command == "view all":
                self.handle_view_all()
            elif command.startswith("search "):
                self.handle_search(command)
            elif command.startswith("delete "):
                self.handle_delete(command)
            else:
                self.view.display_error("Неизвестная команда. Введите 'help' для помощи.")

    def show_help(self):
        print("\nСправка по командам:")
        print("add 'Имя' 'Телефон' - добавить контакт")
        print("view all - показать все контакты")
        print("search 'Запрос' - найти контакт по имени")
        print("delete ID - удалить контакт по номеру")
        print("exit - выход из программы\n")

    def handle_add(self, command):
        try:
            parts = command.split(" ", 2)[1:]  # Разделяем по пробелам, берём 2 части
            if len(parts) < 2:
                raise ValueError("Недостаточно аргументов. Формат: add 'Имя' 'Телефон'")
            
            name, phone = parts[0].strip(), parts[1].strip()
            self.model.add_contact(name, phone)
            self.view.display_message(f"Контакт '{name}' добавлен.")
        except ValueError as e:
            self.view.display_error(str(e))

    def handle_view_all(self):
        contacts = self.model.get_all_contacts()
        if contacts:
            self.view.display_contacts(contacts)
        else:
            self.view.display_message("Телефонная книга пуста.")

    def handle_search(self, command):
        query = command.split(" ", 1)[1].strip()
        results = self.model.search_contacts(query)
        if results:
            self.view.display_contacts(results)
        else:
            self.view.display_message(f"Контакты по запросу '{query}' не найдены.")

    def handle_delete(self, command):
        try:
            contact_id = int(command.split(" ", 1)[1])
            if self.model.delete_contact(contact_id):
                self.view.display_message(f"Контакт с ID {contact_id} удалён.")
            else:
                self.view.display_error(f"Контакт с ID {contact_id} не найден.")
        except (ValueError, IndexError):
            self.view.display_error("Неверный формат команды. Используйте: delete ID")
