"""Простий консольний бот для керування контактами."""


def parse_input(user_input):
    parts = user_input.split()
    if not parts:
        return "", []
    return parts[0].lower(), parts[1:]


def _find_contact_key(name, contacts):
    """Повертає збережене написання імені без урахування регістру."""
    normalized_name = name.casefold()
    return next(
        (saved_name for saved_name in contacts if saved_name.casefold() == normalized_name),
        None,
    )


def add_contact(args, contacts):
    if len(args) != 2:
        return "Використання: add <ім'я> <телефон>"
    name, phone = args
    saved_name = _find_contact_key(name, contacts)
    contacts[saved_name or name] = phone
    return "Contact added."


def change_contact(args, contacts):
    if len(args) != 2:
        return "Використання: change <ім'я> <новий_телефон>"
    name, phone = args
    saved_name = _find_contact_key(name, contacts)
    if saved_name is None:
        return "Contact not found."
    contacts[saved_name] = phone
    return "Contact updated."


def show_phone(args, contacts):
    if len(args) != 1:
        return "Використання: phone <ім'я>"
    saved_name = _find_contact_key(args[0], contacts)
    return contacts[saved_name] if saved_name is not None else "Contact not found."


def show_all(args, contacts):
    if args:
        return "Команда all не приймає аргументів."
    if not contacts:
        return "Contact list is empty."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        try:
            user_input = input("Enter a command: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGood bye!")
            break

        command, args = parse_input(user_input)
        if command in ("close", "exit") and not args:
            print("Good bye!")
            break
        if command == "hello" and not args:
            response = "How can I help you?"
        elif command == "add":
            response = add_contact(args, contacts)
        elif command == "change":
            response = change_contact(args, contacts)
        elif command == "phone":
            response = show_phone(args, contacts)
        elif command == "all":
            response = show_all(args, contacts)
        else:
            response = "Invalid command."
        print(response)


if __name__ == "__main__":
    main()
