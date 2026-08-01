import sys
from pathlib import Path
from colorama import Fore, Style


def print_element(path, indent=0):
    elements = sorted(path.iterdir())
    for element in elements:
        prefix = "  " * indent
        if element.is_dir():
            print(f"{prefix}{Fore.BLUE}{element.name}/")
            print_element(element, indent + 1)
        else:
            print(f"{prefix}{Fore.GREEN}{element.name}")


def main():
    directory_path = Path(sys.argv[1])
    if not directory_path.exists():
        print(f"{Fore.RED}Такого шляху не існує")
        return

    if not directory_path.is_dir():
        print(f"{Fore.RED}Вказаний шлях не є директорією")
        return

    print(f"{Fore.BLUE}{directory_path.resolve().name}/")
    print_element(directory_path, 1)


if __name__ == "__main__":
    main()
