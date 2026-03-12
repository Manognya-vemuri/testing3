import pyautogui
import time
import subprocess

def open_rdp_and_login(computer_name, username, password):
    rdp_path = r"C:\Windows\System32\mstsc.exe"
    subprocess.Popen([rdp_path, '/v:' + computer_name])
    time.sleep(5)

    # pyautogui.

    pyautogui.write(password)
    time.sleep(2)
    pyautogui.press('enter')

# Example usage
if __name__ == "__main__":
    computer_name = "10.8.114.12"

    username = r".\titan1"
    password = "Fa1stgo#ldtime"

    open_rdp_and_login(computer_name, username, password)
#
#
#
# from pywinauto.application import Application
# import time
# def launch_rdp_and_login(server_ip, username, password):                        # Start the Remote Desktop Connection application
#     app = Application(backend="uia").start(r"C:\Windows\System32\mstsc.exe")    # Wait for the main RDC window to appear
#     dlg = app.window(title_re="Remote Desktop Connection")
#     dlg.wait('visible', timeout=10)
#     # Enter the server IP/hostname
#     ip_edit = dlg.child_window(auto_id="1401", control_type="Edit")
#     ip_edit.set_edit_text(server_ip)
#     # Click "Show Options" to reveal more fields
#     try:
#         show_options = dlg.child_window(title="Show Options", control_type="Button")
#         show_options.wait('enabled', timeout=3)
#         show_options.click()
#     except Exception as e:
#         print("Show Options might already be open or not found.")
#     # Enter the username
#     user_edit = dlg.child_window(auto_id="1402", control_type="Edit")
#     user_edit.set_edit_text(username)
#     # Click "Connect"
#     connect_btn = dlg.child_window(title="Connect", control_type="Button")
#     connect_btn.click()
#     time.sleep(3)
#     # Wait for the credential prompt to appear    # Handle the Windows Security credential prompt
#     try:
#         cred_app = Application(backend="uia").connect(title_re="Windows Security", timeout=10)
#         cred_dlg = cred_app.window(title_re="Windows Security")
#         # Enter password
#         password_box = cred_dlg.child_window(control_type="Edit", found_index=0)
#         password_box.set_edit_text(password)
#         # Click OK button
#         ok_btn = cred_dlg.child_window(title="OK", control_type="Button")
#         ok_btn.click()
#     except Exception as e:
#         print("Could not handle credential dialog:", e)
#         print("RDP login sequence attempted.")# Example usage
# if __name__ == "__main__":
#     server_ip = "10.8.114.12"
#     username = "titan1"
#     password = "Fa1stgo#ldtime"
#     launch_rdp_and_login(server_ip, username, password)