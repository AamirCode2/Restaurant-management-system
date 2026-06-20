from tkinter import *
import random
import tkinter as tk

root = tk.Tk()
root.geometry("400x400")
root.title("Rock, Paper, Scissors game")

frame = Frame(master=root, height=200, width=360, bg="#d0efff")

# Add widgets
# Add Label 
Rock = tk.Button(frame, text = "Rock", bg="#3895D3", fg='white', width=12, command=lambda: play("Rock"))
Paper = tk.Button(frame, text = "Paper", bg="#3895D3", fg='white', width=12, command=lambda: play("Paper"))
Scissors = tk.Button(frame, text = "Scissors", bg="#3895D3", fg='white', width=12, command=lambda: play("Scissors"))



def play(player_choice):
        textbox.delete("1.0", END)

        comp_options = ["rock", "paper", "scissors"]
        random_option = random.choice(comp_options)

        if random_option == "rock" and player_choice == "Rock":
                message = (f"Rock, paper, scissors ... shoot! Computer has chosen {random_option} and you have chosen {player_choice}. The game has tied!")
                textbox.insert(END, message)
        
        elif random_option == "paper" and player_choice == "Paper":
                message = (f"Rock, paper, scissors ... shoot! Computer has chosen {random_option} and you have chosen {player_choice}. The game has tied!")
                textbox.insert(END, message)

        elif random_option == "scissors" and player_choice == "Scissors":
                message = (f"Rock, paper, scissors ... shoot! Computer has chosen {random_option} and you have chosen {player_choice}. The game has tied!")
                textbox.insert(END, message)
        
        elif random_option == "rock" and player_choice == "Scissors":
                message = (f"Rock, paper, scissors ... shoot! Computer has chosen {random_option} and you have chosen {player_choice}. The computer wins!")
                textbox.insert(END, message)

        elif random_option == "scissors" and player_choice == "Paper":
                message = (f"Rock, paper, scissors ... shoot! Computer has chosen {random_option} and you have chosen {player_choice}. The computer wins!")
                textbox.insert(END, message)
                
        elif random_option == "paper" and player_choice == "Rock":
                message = (f"Rock, paper, scissors ... shoot! Computer has chosen {random_option} and you have chosen {player_choice}. The computer wins!")
                textbox.insert(END, message)

        elif random_option == "scissors" and player_choice == "Rock":
                message = (f"Rock, paper, scissors ... shoot! Computer has chosen {random_option} and you have chosen {player_choice}. You win!")
                textbox.insert(END, message)

        elif random_option == "paper" and player_choice == "Scissors":
                message = (f"Rock, paper, scissors ... shoot! Computer has chosen {random_option} and you have chosen {player_choice}. You win!")
                textbox.insert(END, message)
                
        elif random_option == "rock" and player_choice == "Paper":
                message = (f"Rock, paper, scissors ... shoot! Computer has chosen {random_option} and you have chosen {player_choice}. You win!")
                textbox.insert(END, message)

# Textbox to display message
textbox = Text(bg="#BEBEBE", fg="black", height=5, width= 49)

# Arrange all widgets
frame.place(x=20,y=0)
Rock.place(x=130, y=20)

Paper.place(x=130, y=80)

Scissors.place(x=130, y=140)

textbox.place(y=250)

# Start the GUI event loop
root.mainloop()