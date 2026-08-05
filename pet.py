class Pet:
    def __init__(self):
        self.hunger = 100
        self.energy = 100
        self.happiness = 100
        self.health = 100
        self.potion = 3

    def feed(self):
        self.hunger = min(100,self.hunger + 10)

    def play(self):
        self.happiness = min(100, self.happiness + 10)
        self.energy = max(0, self.energy - 5)

    def sleep(self):
        self.energy = min(100, self.energy + 20)

    def regen(self):
        if self.potion >0 and self.health<100:
            self.health = min(100, self.health +30)
            self.potion-=1

    def regen_potion(self):
        self.potion = min(3, self.potion + 1)

    def dec_hunger(self):
        self.hunger = max(0, self.hunger -1)

        if self.hunger == 0:
            self.health = max(0,self.health -1)

    def dec_energy(self):
        self.energy = max(0, self.energy -1)

    def dec_happiness(self):
        self.happiness = max(0, self.happiness -1)