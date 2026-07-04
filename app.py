import os

VERSION = "0.1"


def clear():
    os.system("cls")


def banner():
    print("=" * 60)
    print("🤖 SUCHI OS")
    print(f"Version : {VERSION}")
    print("=" * 60)
    print("Commands:")
    print("  hello")
    print("  who are you")
    print("  clear")
    print("  help")
    print("  exit")
    print("=" * 60)


def process_command(command):
    command = command.lower()

    if command == "hello":
        print("\nSuchi: Hello Swyam! 😊")

    elif command == "who are you":
        print("\nSuchi: I am Suchi, your personal AI assistant.")

    elif command == "help":
        banner()

    elif command == "clear":
        clear()
        banner()

    elif command == "exit":
        print("\nSuchi: Goodbye Swyam!")
        return False

    else:
        print("\nSuchi: Sorry, I don't know that command yet.")

    return True


def main():
    clear()
    banner()

    running = True

    while running:
        command = input("\nYou > ")
        running = process_command(command)


if __name__ == "__main__":
    main()