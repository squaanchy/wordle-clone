from string import ascii_uppercase
from tkinter import *
from tkinter import messagebox
from random import choice
import nltk
from nltk.corpus import wordnet

guessed_letters = []
has_5_letters = False
attempts = 6
win = False
formed_word = []
typed_word = []
correct_letters = []
current_row = 6 - attempts
incorrect_letters = []
entry = []
half_correct = []

nltk.download('wordnet')

def is_valid_word(word):
    return len(wordnet.synsets(word)) > 0

def append_word(letter_x):
    global guessed_letters, attempts,current_row, formed_word, box, entry, entered_letters, chosen_word, typed_word, has_5_letters
    letters = []
    count = 0
    if len(typed_word) == len(chosen_word):
        has_5_letters = True
    else:
        has_5_letters = False
        typed_word.append(letter_x)
        formed_word.append(letter_x)
    if has_5_letters == False:
        for x in range(len(typed_word)):
            entry[current_row][x].delete(0, END)
            entry[current_row][x].insert(END, typed_word[x])

def give_up():
    global win
    win = True
    messagebox.showinfo("Wordle", f"The correct word was: {chosen_word}")
    quit()


def choose_word():
    with open("valid-wordle-words.txt") as file:
        file_content = file.readlines()
        word = choice(file_content)
        word = word.strip().upper()
    return word

def guess_word():
    global chosen_word, attempts, formed_word, win, typed_word, current_row
    guess = "".join(typed_word)
    if not is_valid_word("".join(guess)):
        messagebox.showerror("Wordle", f"The word '{"".join(guess)}' is not in the dictionary!")
        for i in range(len(typed_word)):
            entry[current_row][i].delete(0, END)
        for c in range(len(typed_word)):
            formed_word.pop()
    else:
        if len(guess) == len(chosen_word):
            if guess == chosen_word:
                word_detection()
                win = True
                messagebox.showinfo("Wordle", "You Win!")
                quit()
            else:
                attempts -= 1
                word_detection()
                if attempts <= 0:
                    word_detection()
                    win = True
                    messagebox.showinfo("Wordle", f"You Lost! The correct word was: {chosen_word}")
                    quit()
        else:
            messagebox.showerror("Wordle", "Word too short!")
            for i in range(len(chosen_word)):
                entry[current_row][i].delete(0, END)
            for c in range(len(typed_word)):
                formed_word.pop()
    clear_word()
    current_row = 6 - attempts



def word_detection():
    global formed_word, correct_letters,buttons, incorrect_letters, attempts, win, split_word, chosen_word, repeated_letters, entry
    count = {}
    repeated_letters = []

    half_correct.clear()
    correct_letters.clear()

    for word in typed_word:
        if word in count:
            count[word] += 1
        else:
            count[word] = 1
    for i in range(len(typed_word)):
        if typed_word[i] == split_word[i]:
            correct_letters.append(typed_word[i])
            entry[current_row][i].config(bg='lime green')
            entry[current_row][i].config(fg='white')
            buttons[entry[current_row][i].get()].config(bg='lime green')
            buttons[entry[current_row][i].get()].config(fg='white')
        if typed_word[i] != split_word[i] and typed_word[i] not in split_word:
            incorrect_letters.append(typed_word[i])
            entry[current_row][i].config(bg='gray63')
            entry[current_row][i].config(fg='white')
            buttons[entry[current_row][i].get()].config(bg='gray63')
            buttons[entry[current_row][i].get()].config(fg='white')
        if typed_word[i] in split_word and typed_word[i] != split_word[i]:
            half_correct.append(typed_word[i])
            entry[current_row][i].config(bg='orange')
            entry[current_row][i].config(fg='white')
            buttons[entry[current_row][i].get()].config(bg='orange')
            buttons[entry[current_row][i].get()].config(fg='white')


def clear_word():
    global typed_word, has_5_letters, formed_word
    typed_word = []
    has_5_letters = False

def delete_letter():
    global typed_word, formed_word, chosen_word, attempts, current_row

    if typed_word:
        formed_word.pop()
        typed_word.pop()

    for i in range(len(chosen_word) - 1, -1, -1): # Remove the -1s and the get condition if needed!
        if entry[current_row][i].get():
            entry[current_row][i].delete(0, END)
            break



chosen_word = choose_word()
box = [["[]" for _ in range(len(chosen_word))] for _ in range(6)]
buttons = {}
split_word = [x for x in chosen_word]
entered_letters = []

# while win != True:
    # guess_word()


# GUI

window = Tk()

window.title("Wordle Clone")
window.geometry("500x500")
window.iconbitmap("logo-2.ico")
window.resizable(False, False)
window.config(bg='white')

frame_b = Frame(window)
frame_c = Frame(window)


def get_hint():
    global chosen_word, entered_letters
    try:
        meaning = wordnet.synsets(chosen_word)
        messagebox.showinfo("Wordle", f"{meaning[0].definition()}")
    except IndexError:
        messagebox.showerror("Wordle", "Sorry, no hints available, better luck next time...")

for index, letter in enumerate(ascii_uppercase):
    button_l = Button(frame_c, text=letter, width=2, font=("Helvetica", 15), borderwidth=1, relief='solid')
    button_l.grid(row=index // 13, column=index % 13, padx=2, pady=2)
    button_l.config(command=lambda l=letter: append_word(l))
    buttons[letter] = button_l
rows_entries = []
for x in range(6):
    rows_entries = []
    for i in range(len(chosen_word)):
        button_b = Entry(frame_b, width=2, font=("Helvetica", 34, "bold"),state=NORMAL,justify=CENTER, bg='white', fg='black', borderwidth=1, relief='solid')
        button_b.grid(row=x, column=i, padx=3,pady=2)
        rows_entries.append(button_b)
    entry.append(rows_entries)


del_b = Button(window, text="Delete", width=5, font=("Helvetica", 14), borderwidth=1, relief='solid', command=delete_letter)
del_b.place(x=14,y=455)
enter_b = Button(window, text="Enter", width=5, font=("Helvetica", 14), borderwidth=1, relief='solid', command=guess_word)
enter_b.place(x=420,y=455)

reset_b = Button(window, text="Stats", width=5, font=("Helvetica", 14), borderwidth=1, relief='solid')
reset_b.place(x=85,y=455)

hint_b = Button(window, text="Hint", width=5, font=("Helvetica", 14), borderwidth=1, relief='solid', command=get_hint)
hint_b.place(x=350,y=455)

giveup_b = Button(window, text="Give Up!", width=16, font=("Helvetica", 14), borderwidth=1, relief='solid', command=give_up)
giveup_b.place(x=158,y=455)

frame_b.pack(side='top')
frame_c.pack(side='top')

window.mainloop()