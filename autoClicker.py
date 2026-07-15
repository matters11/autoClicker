import pyautogui
import tkinter as tk
from tkinter import *
import time
import threading
import keyboard

clicking = False
keyPressing = False

pyautogui.PAUSE = 0.0


def startClicking():
    global clicking
    if not clicking:
        clicking = True
        threading.Thread(target=clickLoop, daemon=True).start()
        print("started mouseclick")

def stopClicking():
    global clicking
    clicking = False
    print("stopped mouseclick")

def clickLoop():
    print("started clicking")
    mps = int(mouseClicks.get())
    interval = 1 / mps
    while clicking:
        pyautogui.click()
        time.sleep(interval)
    
def startPressing():
    global keyPressing
    if not keyPressing:
        keyPressing = True
        threading.Thread(target=keyPressLoop, daemon=True).start()
        print("started keypress")

def stopPressing():
    global keyPressing
    keyPressing = False
    print("stopped keypress")

def keyPressLoop():
    print("started pressing the key")
    kps = int(keyPresses.get())
    interval = 1 / kps
    key = keyToEnter.get()
    while keyPressing and key != "":
        pyautogui.press(key)
        time.sleep(interval)


root = tk.Tk()
root.title("auto clicker")

mouseClickLabel = tk.Label(root, text="Please enter the amount of mouse clicks per second")
mouseClicks = Spinbox(root, from_=1, to=100)
keyPressLabel = tk.Label(root, text="Please enter the amount of key presses per second")
keyPresses = Spinbox(root, from_=1, to=100)
keyToEnterLabel = tk.Label(root, text="Please enter a key to be pressed.")
keyToEnter = tk.Entry(root)

startMouse = tk.Button(root, text="Start ( , )", width = 10, command=startClicking)
stopMouse = tk.Button(root, text="Stop ( . )", width = 10, command=stopClicking)
startKey = tk.Button(root, text="Start ( ; )", width = 10, command=startPressing)
stopKey = tk.Button(root, text="Stop ( ' )", width = 10, command=stopPressing)

keyboard.add_hotkey(',', startClicking)
keyboard.add_hotkey('.', stopClicking)
keyboard.add_hotkey(';', startPressing)
keyboard.add_hotkey("'", stopPressing)

mouseClickLabel.grid(row=0, column=0, padx=5, pady=5)
mouseClicks.grid(row=1, column=0, padx=5, pady=5)
keyPressLabel.grid(row=0, column=2, padx=5, pady=5)
keyPresses.grid(row=1, column=2, padx=5, pady=5)
startMouse.grid(row = 2, column= 0, padx=5, pady=5)
stopMouse.grid(row = 3, column= 0, padx=5, pady=5)
startKey.grid(row = 2, column= 2, padx=5, pady=5)
stopKey.grid(row = 3, column= 2, padx=5, pady=5)
keyToEnterLabel.grid(row = 0, column=1, padx=5, pady=5)
keyToEnter.grid(row=1, column=1, padx=5, pady=5)

root.mainloop()