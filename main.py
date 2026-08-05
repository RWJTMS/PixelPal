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

def update_hunger():
    my_pet.dec_hunger()                     
    hunger_label.config(text=f"Hunger: {my_pet.hunger}")
    window.after(2000, update_hunger)

def update_energy():
    my_pet.dec_energy()                     
    energy_label.config(text=f"Energy: {my_pet.energy}")
    window.after(5000, update_energy)

def update_happiness():
    my_pet.dec_happiness()                     
    happiness_label.config(text=f"Happiness: {my_pet.happiness}")
    window.after(10000, update_happiness)

    
window = tk.Tk()
window.title("PixelPal")

my_pet = Pet()
my_pet.hunger = 50
my_pet.energy = 50
my_pet.happiness = 50

title = tk.Label(window, text="🐣 PixelPal")
title.pack()

hunger_label = tk.Label(window, text=f"Hunger: {my_pet.hunger}")
hunger_label.pack()

energy_label = tk.Label(window, text=f"Energy: {my_pet.energy}" )
energy_label.pack()

happiness_label = tk.Label(window, text=f"Happiness: {my_pet.happiness}")
happiness_label.pack()


feed_button = tk.Button(window, text="Feed", command=feed)
feed_button.pack()

play_button = tk.Button(window, text=" Play ",command=play)
play_button.pack()

sleep_button = tk.Button(window, text="Sleep",command=sleep)
sleep_button.pack()

window.after(2000, update_hunger)
window.after(5000, update_energy)
window.after(10000, update_happiness)

window.mainloop()       




