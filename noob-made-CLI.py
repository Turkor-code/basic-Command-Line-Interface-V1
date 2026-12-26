import os
from colorama import Fore, Back, Style, init

init(autoreset=True)
cmd = ' '

while (cmd != "exit"):
    print()
    print(Fore.GREEN + os.getcwd())
    cmd = input("₺ ")

    if 'cd' in cmd: # CHANGE DIRECTORY COMMAND
        if os.path.exists(cmd[3 :]):
            os.chdir(cmd[3 :])
        else:
            print(Fore.YELLOW + "Directory does not exit")
    elif 'mkdir' in cmd: # CREATE NEW DIRECTORY/FOLDER
        os.mkdir(os.getcwd() + "\\" + cmd[6:])