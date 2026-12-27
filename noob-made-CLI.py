import os
import shutil
from colorama import Fore, Back, Style, init

init(autoreset=True)
cmd = ' '

while (cmd != "exit"):
    print()
    print(Fore.CYAN + os.getcwd())
    cmd = input("₺ ")

    if 'cd' in cmd: # CHANGE DIRECTORY COMMAND
        if os.path.exists(cmd[3 :]):
            os.chdir(cmd[3 :])
        else:
            print(Fore.YELLOW + "Directory does not exit")

    elif 'mkdir' in cmd: # CREATE NEW DIRECTORY/FOLDER
        os.mkdir(os.getcwd() + "\\" + cmd[6:])
        print(Fore.GREEN + "New directory created")

    elif 'fc' in cmd: # CREATE NEW FILE
        path = os.getcwd()

        with open(cmd[3 :], 'x') as f:
            print(Fore.GREEN + "New file created in " + os.getcwd())

    elif 'frm' in cmd: # REMOVES A FILE
        if cmd[4 :] in os.listdir():
            os.remove(os.getcwd() + "\\" + cmd[4:])
            print(Fore.GREEN + "File deleted")
        else:
            print(Fore.YELLOW + "File could not be found in directory")

    elif 'drm' in cmd: # REMOVES A DIRECTORY/FOLDER
        if cmd[4 :] in os.listdir():
            shutil.rmtree(os.getcwd() + "\\" + cmd[4:])
            print(Fore.GREEN + "Folder deleted")
        else:
            print(Fore.YELLOW + "Directory does not exist - cannot be deleted")