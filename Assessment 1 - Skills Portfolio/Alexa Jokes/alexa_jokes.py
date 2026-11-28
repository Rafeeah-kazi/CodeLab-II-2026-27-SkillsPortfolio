import os
import random
from tkinter import *
from tkinter import messagebox, ttk

# I'ts for setting the whole page
WIDTH, HEIGHT = 640, 480 #the size of application
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) #directory where this python file
JOKE_FILE = os.path.join(BASE_DIR, "resources", "randomJokes.txt") #creating path
LOADING_BLUE = "#2BBBF2" #colour

# A list of jokes 
BUILTIN_JOKES = [
    ("Why did the chicken cross the road?", "To get to the other side."),
    ("What happens if you boil a clown?", "You get a laughing stock."),
    ("Why do birds fly south?", "Because it's too far to walk."),
    ("What do you call a fly with a sore throat?", "A hoarse fly."),
    ("How do you fix a broken tomato?", "With tomato paste."),
    ("Why should you never trust stairs?", "They're always up to something."),
    ("Do you want to hear a construction joke?", "Sorry, I'm still working on it."),
]

# variables
jokes = [] #all jokes in txt file
current_joke = None
loading_progress = 0
loading_photo = None #stores images
joke_photo = None



def loadJokes():
    """Load jokes from file if present, otherwise use the built-in jokes."""
    global jokes


    jokes = []
    if os.path.exists(JOKE_FILE):
        with open(JOKE_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if "?" not in line:
                    continue
                setup, punchline = line.split("?", 1)
                if setup and punchline.strip():
                    jokes.append((setup.strip() + "?", punchline.strip()))
    if not jokes:
        jokes = list(BUILTIN_JOKES)

#select a random joke without repeating
def chooseJoke():
    """Pick a random joke, avoiding the same one twice in a row."""
    global current_joke
    choice = random.choice(jokes)
    while len(jokes) > 1 and choice == current_joke:
        choice = random.choice(jokes)
    current_joke = choice
    return choice

#find a PNG image
def findImage():
    """Find loading.png (or any .png) inside resources/ or next to this script."""
    candidates = [
        os.path.join(BASE_DIR, "resources", "loading.png"),
        os.path.join(BASE_DIR, "resources", "loading.png."),
        os.path.join(BASE_DIR, "resources", "loading.png.png"),
        os.path.join(BASE_DIR, "loading.png"),
        os.path.join(BASE_DIR, "loading.png."),
        os.path.join(BASE_DIR, "loading.png.png"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path

#search for any PNG image
    for folder in (os.path.join(BASE_DIR, "resources"), BASE_DIR):
        if os.path.isdir(folder):
            for name in os.listdir(folder):
                if name.lower().endswith(".png"):
                    return os.path.join(folder, name)
    return None

#Resize image to fit
def scalePhoto(raw_img, target_w, target_h):
    """Resize a Tkinter PhotoImage using built-in zoom/subsample (no PIL needed)."""
    w, h = raw_img.width(), raw_img.height()
    if w <= 0 or h <= 0:
        return raw_img

    best_num, best_den, best_err = 1, 1, float("inf")
    for num in range(1, 5):
        for den in range(1, 13):
            scaled_w = w * num / den
            scaled_h = h * num / den
            err = abs(scaled_w - target_w) + abs(scaled_h - target_h)
            if err < best_err:
                best_err = err
                best_num, best_den = num, den

    img = raw_img.zoom(best_num, best_num) if best_num > 1 else raw_img
    if best_den > 1:
        img = img.subsample(best_den, best_den)
    return img


# switch between application
def switch_to_frame(frame):
    frame.tkraise()

#Update the loading bar
def animateLoading():
    """Runs every 40 ms: fills the progress bar and changes the message."""
    global loading_progress
    loading_progress += 1
    progress_bar["value"] = loading_progress

    messages = [
        "Warming up the giggles...",
        "Polishing the punchlines...",
        "Tickling the funny bone...",
        "Almost ready!",
    ]
    loading_text.config(text=messages[min(loading_progress // 26, 3)])

    if loading_progress >= 100:
        displayJokeScreen()
    else:
        root.after(40, animateLoading)

# Display the joke screen
def displayJokeScreen():
    switch_to_frame(joke_frame)
    tellJoke()


# Display a new rondom joke
def tellJoke():
    setup, _ = chooseJoke()
    setup_label.config(text=setup)
    punchline_label.config(text="")
    punchline_button.config(state=NORMAL)
    next_button.config(state=NORMAL)
    joke_button.config(text="Alexa tell me a Joke")

#revealing answer
def showPunchline():
    if current_joke:
        punchline_label.config(text=current_joke[1])
        punchline_button.config(state=DISABLED)


def quitApp():
    if messagebox.askyesno("Quit", "Leaving already? Want to quit the app?"):
        root.destroy()