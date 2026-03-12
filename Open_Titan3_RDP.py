import pyautogui
import time
import subprocess

def open_rdp_and_login(computer_name, username, password):
    rdp_path = r"C:\Windows\System32\mstsc.exe"
    subprocess.Popen([rdp_path, '/v:' + computer_name])
    time.sleep(5)

    pyautogui.write(password)
    time.sleep(2)
    pyautogui.press('enter')

# Example usage
if __name__ == "__main__":
    computer_name = "10.8.114.12"

    username = r".\titan3"
    password = "Fa1stgo#ldtime"

    open_rdp_and_login(computer_name, username, password)
