import tkinter as tk
from tkinter import messagebox
import random

class SimpleFlashcardApp:
    def __init__(self, master):
        self.master = master
        master.title("Flashcards Simple")
        master.geometry("400x300")
        master.configure(bg='lightblue')
        
        # Données de vocabulaire
        self.vocabulary = [
            {"français": "bonjour", "anglais": "hello"},
            {"français": "merci", "anglais": "thank you"},
            {"français": "au revoir", "anglais": "goodbye"},
            {"français": "maison", "anglais": "house"},
            {"français": "chien", "anglais": "dog"},
            {"français": "chat", "anglais": "cat"},
            {"français": "livre", "anglais": "book"},
            {"français": "eau", "anglais": "water"},
        ]
        
        self.current_card = None
        self.showing_answer = False
        self.score = 0
        
        self.setup_ui()
        self.next_card()

    def setup_ui(self):
        # Titre
        title_label = tk.Label(self.master, text="FLASHCARDS SIMPLE", 
                              font=("Arial", 16, "bold"), bg='lightblue')
        title_label.pack(pady=10)
        
        # Carte flash
        self.card_label = tk.Label(self.master, text="", 
                                  font=("Arial", 20, "bold"), 
                                  bg='white', relief='raised', 
                                  width=20, height=4)
        self.card_label.pack(pady=20)
        self.card_label.bind("<Button-1>", self.flip_card)
        
        # Score
        self.score_label = tk.Label(self.master, text=f"Score: {self.score}", 
                                   font=("Arial", 12), bg='lightblue')
        self.score_label.pack()
        
        # Boutons
        button_frame = tk.Frame(self.master, bg='lightblue')
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="Je connais ✓", command=self.correct,
                 bg='green', fg='white', font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="Je ne connais pas ✗", command=self.incorrect,
                 bg='red', fg='white', font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="Nouvelle carte", command=self.next_card,
                 bg='blue', fg='white', font=("Arial", 10)).pack(side=tk.LEFT, padx=5)

    def next_card(self):
        self.current_card = random.choice(self.vocabulary)
        self.showing_answer = False
        self.card_label.config(text=self.current_card["français"], bg='white')

    def flip_card(self, event=None):
        if self.current_card:
            if not self.showing_answer:
                self.card_label.config(text=self.current_card["anglais"], bg='lightyellow')
                self.showing_answer = True
            else:
                self.card_label.config(text=self.current_card["français"], bg='white')
                self.showing_answer = False

    def correct(self):
        self.score += 1
        self.score_label.config(text=f"Score: {self.score}")
        self.next_card()

    def incorrect(self):
        self.score = max(0, self.score - 1)
        self.score_label.config(text=f"Score: {self.score}")
        self.next_card()

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleFlashcardApp(root)
    root.mainloop()