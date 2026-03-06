import sys
from pathlib import Path
from colorama import Fore, init

init(autoreset=True)

def show_directory(path, indent=0):
    p = Path(path)
    if not p.exists() or not p.is_dir():
        print("шлях не існує або він не веде до директорії")
        return
    for item in p.iterdir():
        if item.is_dir():
            print(" " * indent + Fore.BLUE + item.name + "/")
            show_directory(item, indent + 4)
        else:
            print(" " * indent + Fore.GREEN + item.name)
if __name__ == "__main__":
    show_directory(sys.argv[1])
                