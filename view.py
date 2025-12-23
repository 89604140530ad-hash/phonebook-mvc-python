class PhoneBookView:
@staaticmethod
def display_contacts(contacts):
    if not contacts:
        print("Телефонная книга пуста.")
        return

    print("\n === Контакты ===")
    for item in contacts:
        contact = item["contact"]
        print(f"{item['id']}. {contact.name}: {contact.phone}")
    print("============\n")

@staaticmethod
def display_message(message):
    print(f" {message}")

@staaticmethod
def display_error(error):
    print(f" ошибка: {error}")

@staaticmethod
def display_prompt():
    print("\nДоступные команды:")
    print(" add <Телефон> <Имя> - добавить контакт")
    print(" view all - показать все контакты")
    print(" search <Запрос> - найти контакты")
    print(" delete <10> - удалить контакт")
    print(" exit - выход")
    return input("Введите команду: ").strip()