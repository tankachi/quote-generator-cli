import os
import sys
import subprocess
import random

REQUIRED_PACKAGES = ["colorama", "pyfiglet"]

def auto_install_requirements():
    for package in REQUIRED_PACKAGES:
        try:
            __import__(package)
        except ImportError:
            print(f"[+] Installation automatique de : {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])

auto_install_requirements()

import pyfiglet
from colorama import init, Fore, Style

init(autoreset=True)

RAINBOW_COLORS = [
    Fore.RED, Fore.LIGHTRED_EX, Fore.YELLOW, Fore.LIGHTYELLOW_EX,
    Fore.GREEN, Fore.LIGHTGREEN_EX, Fore.CYAN, Fore.LIGHTCYAN_EX,
    Fore.BLUE, Fore.LIGHTBLUE_EX, Fore.MAGENTA, Fore.LIGHTMAGENTA_EX
]

QUOTES = [
    ("Le code c'est comme de l'humour. S'il faut l'expliquer, c'est qu'il est mauvais.", "Cory House"),
    ("Simplicity is the soul of efficiency.", "Austin Freeman"),
    ("D'abord, fais-le fonctionner. Ensuite, fais-le propre. Enfin, fais-le rapide.", "Kent Beck"),
    ("Programmer, c'est écrire un art que seul l'ordinateur peut comprendre.", "Anonyme"),
    ("Il n'y a pas de code parfait, juste du code bien refactorisé.", "Tankachi"),
    ("Le meilleur moyen de prédire le futur, c'est de l'inventer en codant.", "Alan Kay")
]

def make_rainbow_text(text):
    colored_result = ""
    color_index = 0
    for char in text:
        if char in ["\n", "\r", " "]:
            colored_result += char
        else:
            colored_result += Style.BRIGHT + RAINBOW_COLORS[color_index % len(RAINBOW_COLORS)] + char
            color_index += 1
    return colored_result + Style.RESET_ALL

def print_banner():
    figlet_text = pyfiglet.figlet_format("TANKACHI", font="standard")
    print(Fore.RED + Style.BRIGHT + "==========================================================================")
    print(make_rainbow_text(figlet_text), end="")
    print(Fore.RED + Style.BRIGHT + "               [ INSPIRATIONAL QUOTE GENERATOR CLI ]")
    print(Fore.RED + Style.BRIGHT + "                         BY TANKACHI")
    print(Fore.RED + Style.BRIGHT + "==========================================================================" + Style.RESET_ALL)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_random_quote():
    quote, author = random.choice(QUOTES)
    
    print(Fore.WHITE + "\n" + "=" * 70)
    print(Fore.CYAN + Style.BRIGHT + f" 💬 \"{quote}\"")
    print(Fore.YELLOW + f"  — {author}")
    print(Fore.WHITE + "=" * 70)
    
    save = input(Fore.GREEN + "\nVeux-tu enregistrer cette citation dans le dossier 'quotes' ? (o/n) : ").strip().lower()
    if save == 'o':
        try:
            output_dir = "quotes"
            os.makedirs(output_dir, exist_ok=True)
            file_path = os.path.join(output_dir, "saved_quotes.txt")

            with open(file_path, "a", encoding="utf-8") as f:
                f.write(f'"{quote}" — {author}\n')
            
            abs_path = os.path.abspath(file_path)
            print(Fore.GREEN + f" [✔] Citation enregistrée dans : {abs_path}")
        except Exception as e:
            print(Fore.RED + f" [!] Erreur lors de l'enregistrement : {str(e)}")

def main():
    clear_screen()
    print_banner()

    while True:
        show_random_quote()
        
        choice = input(Fore.YELLOW + "\nAfficher une autre citation ? (o/n) : ").strip().lower()
        if choice != 'o':
            break
        clear_screen()
        print_banner()

    print(Fore.GREEN + "\nMerci d'avoir utilisé Quote Generator par TANKACHI !")
    input(Fore.YELLOW + "\nAppuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()