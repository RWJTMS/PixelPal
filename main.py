import json
import os
import tkinter as tk
from pet import Pet

def feed():
    my_pet.feed()
    #config means to change the setting of an existing widget
    hunger_label.config(text=f"Hunger: {my_pet.hunger}")
    print(f"Hunger :{my_pet.hunger}")

def play():
    my_pet.play()
    happiness_label.config(text=f"Happiness: {my_pet.happiness}")
    energy_label.config(text=f"Energy: {my_pet.energy}")
    print(f"Happiness: {my_pet.happiness}, Energy: {my_pet.energy}")

def sleep():
    my_pet.sleep()
    energy_label.config(text=f"Energy: {my_pet.energy}")
    print(f"Energy: {my_pet.energy}")

def regen():
    my_pet.regen()
    health_label.config(text=f"Health: {my_pet.health}")
    potion_label.config(text=f"Potion: {my_pet.potion}")

def update_hunger():
    my_pet.dec_hunger()                     
    hunger_label.config(text=f"Hunger: {my_pet.hunger}")
    health_label.config(text=f"Health: {my_pet.health}")

    if my_pet.health ==0:
        title.config(text="💀 GAME OVER 💀")
        feed_button.config(state="disabled")
        play_button.config(state="disabled")
        sleep_button.config(state="disabled")
        regen_button.config(state="disabled")
        return
    window.after(2000, update_hunger)

def update_energy():
    my_pet.dec_energy()                     
    energy_label.config(text=f"Energy: {my_pet.energy}")
    window.after(5000, update_energy)

def update_happiness():
    my_pet.dec_happiness()                     
    happiness_label.config(text=f"Happiness: {my_pet.happiness}")
    window.after(10000, update_happiness)

def update_potion():
    my_pet.regen_potion()
    potion_label.config(text=f"Potion: {my_pet.potion}")
    window.after(30000,update_potion)



def restart():
    my_pet.health = 100
    my_pet.hunger = 100
    my_pet.energy = 100
    my_pet.happiness = 100
    my_pet.potion = 3

    health_label.config(text=f"Health: {my_pet.health}")
    hunger_label.config(text=f"Hunger: {my_pet.hunger}")
    energy_label.config(text=f"Energy: {my_pet.energy}")
    happiness_label.config(text=f"Happiness: {my_pet.happiness}")
    potion_label.config(text=f"Potion: {my_pet.potion}")

    title.config(text="🐣 PixelPal")

    feed_button.config(state="normal")
    play_button.config(state="normal")
    regen_button.config(state="normal")
    sleep_button.config(state="normal")


def save_game():
    data = {
        "health": my_pet.health,
        "hunger": my_pet.hunger,
        "energy": my_pet.energy,
        "happiness": my_pet.happiness,
        "potion": my_pet.potion,
    }
    with open("save.json","w") as file:
        json.dump(data,file,indent=4)

def load_game ():
    if os.path.exists("save.json"):
        with open("save.json","r") as file:
            data = json.load(file)
            my_pet.health = data["health"]
            my_pet.hunger = data["hunger"]
            my_pet.energy = data["energy"]
            my_pet.happiness = data["happiness"]
            my_pet.potion = data["potion"]

            health_label.config(text=f"Health: {my_pet.health}")
            hunger_label.config(text=f"Hunger: {my_pet.hunger}")
            energy_label.config(text=f"Energy: {my_pet.energy}")
            happiness_label.config(text=f"Happiness: {my_pet.happiness}")
            potion_label.config(text=f"Potion: {my_pet.potion}")
    else:
        print("Save File Not Found!!!")

def start_game():
    print("Game Started")
    continue_button.pack_forget()   
    new_game_button.pack_forget()
    window.after(2000, update_hunger)
    window.after(5000, update_energy)
    window.after(10000, update_happiness)
    window.after(30000, update_potion)

    health_label.pack()
    hunger_label.pack()
    potion_label.pack()
    energy_label.pack()
    happiness_label.pack()

    feed_button.pack()
    regen_button.pack()
    play_button.pack()
    sleep_button.pack()
    restart_button.pack()
    save_button.pack()

def new_game():
    restart()
    start_game()

def contiunue_game ():
    load_game()
    start_game()

def hide_game():
       
    health_label.pack_forget()
    hunger_label.pack_forget()
    potion_label.pack_forget()
    energy_label.pack_forget()
    happiness_label.pack_forget()

    feed_button.pack_forget()
    regen_button.pack_forget()
    play_button.pack_forget()
    sleep_button.pack_forget()
    restart_button.pack_forget()
    save_button.pack_forget()



window = tk.Tk()
window.title("PixelPal")

my_pet = Pet()
my_pet.health = 2
my_pet.hunger = 2
my_pet.energy = 50
my_pet.potion = 3
my_pet.happiness = 50

title = tk.Label(window, text="🐣 PixelPal")
title.pack()

health_label = tk.Label(window, text=f"Health: {my_pet.health}")
health_label.pack()

hunger_label = tk.Label(window, text=f"Hunger: {my_pet.hunger}")
hunger_label.pack()

potion_label = tk.Label(window, text=f"Potion: {my_pet.potion}")
potion_label.pack()                                                                                                              

energy_label = tk.Label(window, text=f"Energy: {my_pet.energy}" )
energy_label.pack()

happiness_label = tk.Label(window, text=f"Happiness: {my_pet.happiness}")
happiness_label.pack()

feed_button = tk.Button(window, text="Feed", command=feed)
feed_button.pack()

regen_button = tk.Button(window, text="Regenerate", command=regen)
regen_button.pack()

play_button = tk.Button(window, text=" Play ",command=play)
play_button.pack()

sleep_button = tk.Button(window, text="Sleep",command=sleep)
sleep_button.pack()

restart_button = tk.Button(window, text="Restart", command=restart)
restart_button.pack()

save_button = tk.Button(window, text=f"Save:", command=save_game)
save_button.pack()

continue_button = tk.Button(window, text=f"Continue",command=contiunue_game)
continue_button.pack()

new_game_button = tk.Button(window, text=f"New Game",command=new_game)
new_game_button.pack()

hide_game()

# window.after(2000, update_hunger)
# window.after(5000, update_energy)
# window.after(10000, update_happiness)
# window.after(30000,update_potion)

window.mainloop()       




