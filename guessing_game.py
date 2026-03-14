import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import random

number = 0
attempt = 0

def start_game():
    global number
    number = random.randint(1,20)
    name = name_entry.get()
    messagebox.showinfo("Info", f"Welcome {name}, you are playing Guess the Number. In this game you will have to guess a number between 1-20 and we wil tell you if it is too low, too high or just right")
    messagebox.showinfo("Info", "I am thinking of a number between 1 and 20")


def check_guess():
    global number, attempt
    attempt += 1

    guess = int(guess_entry.get())
    if guess > number:
        messagebox.showinfo("Info", "Sorry, your guess is too high, try lower")
    
    if guess < number:
        messagebox.showinfo("Info", "Sorry, your guess is too low, try higher")
    
    if guess == number:
        messagebox.showinfo("Info", f"You guessed the number in {attempt} tries")
        attempt = 0







window = tk.Tk()
window.geometry("800x800")
window.configure(bg = "white")
window.title("Guessing Game")


name_label = tk.Label(window, text = "Write your name here:", bg = "white", fg = "black")
name_label.pack(pady = 5)

name_entry = tk.Entry(window, bg = "white", fg = "black", bd = 3, relief = tk.GROOVE)
name_entry.pack(pady = 5)

ok_button = tk.Button(window, text = "Start Game", bg = "white", fg = "black", bd = 5, relief = tk.SUNKEN, command = start_game)
ok_button.pack(pady = 5)

guess_label = tk.Label(window, text = "Take a guess", bg = "white", fg = "black")
guess_label.pack(pady = 5)

guess_entry = tk.Entry(window, bg = "white", fg = "black", bd = 3, relief = tk.GROOVE)
guess_entry.pack(pady = 5)

guess_button = tk.Button(window, text = "Submit Guess", bg = "white", fg = "black", bd = 5, relief = tk.SUNKEN, command = check_guess)
guess_button.pack(pady = 5)


window.mainloop()
