import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power, armor):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  
        self.armor = armor
        self.ability_charges = {}
        self.ability_charges["emergency_potion"] = 2
        self.temp_abilities = {'temp_attack': {'values': 0, 'turns': 0},
                               'temp_defense': {'values': 0, 'turns': 0}}
        
    def attack(self, opponent):
        damage = random.randint(self.attack_power - 10, self.attack_power)
        opponent.take_damage(damage)

    def start_turn(self):
        expired = []
        for ability, info in self.temp_abilities.items():
            if info["turns"] > 0:
                info["turns"] -= 1
                if info["turns"] == 0:
                    expired.append(ability)
                        
        for ability in expired:
            if ability == "temp_attack":
                self.attack_power -= self.temp_abilities[ability]["values"]
                print(f"{self.name}'s temporary attack power has worn off.")
                self.temp_abilities[ability]["values"] = 0
            if ability == "temp_defense":
                print(f"{self.name}'s temporary defense has worn off.")
                self.temp_abilities[ability]["values"] = 0
                
    def get_total_armor(self):
        return self.armor + self.temp_abilities["temp_defense"]["values"]
            
    def take_damage(self, damage):
        reduced = max(damage - self.get_total_armor(), 0)
        self.health -= reduced
        print(f"{self.name} takes {reduced} damage! Health: {self.health}")
        if self.health <= 0:
            print(f"{self.name} is down!")

            
    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}, Armor: {self.get_total_armor()}")

    def emergency_potion(self, potion_amount=None):
        if potion_amount is None:
            potion_amount = random.randint(10, 50)
        if self.ability_charges["emergency_potion"] > 0:
            self.ability_charges["emergency_potion"] -= 1
            self.health += potion_amount
            if self.health > self.max_health:
                self.health = self.max_health
            print(f"{self.name} uses an emergency potion to restore {potion_amount} health!")
            print(f"{self.name} has {self.ability_charges['emergency_potion']} emergency potions left.")
        else:
            print(f"{self.name} has no emergency potions left!")
        
# Warrior class (inherits from Character)
class Warrior(Character):
    special_abilities = ["use_shield", "berserker_rage"]
    
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25, armor=10)
        
    def attack(self, opponent):
        # Override the parent class method
        print(f"{self.name} slashes with a sword!")
        super().attack(opponent)
            
    def use_shield(self):
        print(f"{self.name} raises his shield! For the next 3 turns, armor is increased by 10.")
        self.temp_abilities["temp_defense"]["values"] = 10
        self.temp_abilities["temp_defense"]["turns"] = 4

        
    def berserker_rage(self):
        print(f"{self.name} enters berserker rage, increasing attack power! For the next 3 turns, attack power is increased by 10.")
        self.attack_power += 10
        self.temp_abilities["temp_attack"]["values"] = 10
        self.temp_abilities["temp_attack"]["turns"] = 4

        
# Mage class (inherits from Character)
class Mage(Character):
    special_abilities = ["invisible", "Cast_fireball"]
    
    def __init__(self, name):
        super().__init__(name, health=80, attack_power=30, armor=0)
        self.ability_charges["Cast_fireball"] = 2
        
    def attack(self, opponent):
        # Override the parent class method
        print(f"{self.name} casts a firebolt!")    
        super().attack(opponent)

    def invisible(self):
        print(f"{self.name} casts invisibility! For the next 2 turns, armor is increased by 80.")
        self.temp_abilities["temp_defense"]["values"] = 80
        self.temp_abilities["temp_defense"]["turns"] = 3
        
    def Cast_fireball(self, opponent):
        if self.ability_charges["Cast_fireball"] > 0:
            self.ability_charges["Cast_fireball"] -= 1
            damage = self.attack_power + 50
            print(f"{self.name} casts a powerful fireball!")
            print(f"{self.name} has {self.ability_charges['Cast_fireball']} fireball charges left.")
            opponent.take_damage(damage)
        else:
            print(f"{self.name} has no fireball charges left!")
        
class Archer(Character):
    special_abilities = ["evasion", "focused_shot"]
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=30 , armor=5)
        self.ability_charges["focused_shot"] = 4
    def attack(self, opponent):
        print(f"{self.name} shoots an arrow")
        super().attack(opponent)

    def evasion(self):
        print(f"{self.name} activates evasion! For the next 3 turns, armor is increased by 15.")
        self.temp_abilities["temp_defense"]["values"] = 15
        self.temp_abilities["temp_defense"]["turns"] = 4
        
    def focused_shot(self, opponent):
        if self.ability_charges.get("focused_shot", 0) > 0:
            self.ability_charges["focused_shot"] -= 1
            damage = self.attack_power + 25
            print(f"{self.name} takes a focused shot!")
            print(f"{self.name} has {self.ability_charges['focused_shot']} focused shot charges left.")
            opponent.take_damage(damage)
        else:
            print(f"{self.name} has no focused shot charges left!")
    
class Paladin(Character):
    special_abilities = ["smite", "divine_shield"]
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=25, armor=10)
        self.ability_charges["smite"] = 5
        
    def attack(self, opponent):
        print(f"{self.name} strikes with a holy hammer!")   
        super().attack(opponent)

    def smite(self, opponent):
        if self.ability_charges["smite"] > 0:
            self.ability_charges["smite"] -= 1
            damage = self.attack_power + 20
            print(f"{self.name} uses smite!")
            print(f"{self.name} has {self.ability_charges['smite']} smite charges left.")
            opponent.take_damage(damage)
        else:
            print(f"{self.name} has no smite charges left!")

    def divine_shield(self):
        print(f"{self.name} raises a divine shield to block damage! for the next 2 turns, armor is increased by 80.")
        self.temp_abilities["temp_defense"]["values"] = 80
        self.temp_abilities["temp_defense"]["turns"] = 3
        
            
# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=25, armor=5)
        
    def attack(self, opponent):
        print(f"{self.name} strikes with dark energy!")   
        super().attack(opponent)
        
    def regenerate(self):
        self.health += 5
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")
        