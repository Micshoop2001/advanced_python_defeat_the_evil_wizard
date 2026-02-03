from stats import Character, Paladin, Warrior, Mage, Archer, EvilWizard


def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    print(f"\nA wild evil wizard named Spamdolf appears!\n")
    
    while wizard.health > 0 and player.health > 0:
        player.start_turn()
        while True:
            print("\n--- Your Turn ---")
            print("1. Attack")
            print("2. Use Special Ability")
            print("3. Heal")
            print("4. View Stats")

            choice = input("Choose an action: ")

            if choice == '1':
                player.attack(wizard)
                break
            elif choice == '2':
                abilities = player.special_abilities
                print("Choose a special ability:")
                for idx, ability in enumerate(abilities, 1):
                    print(f"{idx}. {ability.replace('_', ' ').title()}")
                ability_choice = input("Enter the number of your ability choice: ")
                if ability_choice.isdigit() and 1 <= int(ability_choice) <= len(abilities):
                    ability = abilities[int(ability_choice) - 1]
                    ability_method = getattr(player, ability)
                    if ability in ["smite", "focused_shot", "Cast_fireball"]:
                        ability_method(wizard)
                        break
                    else:
                        ability_method()
                        break
                else:
                    print("Invalid choice.")
            elif choice == '3':
                player.emergency_potion()
                break
            elif choice == '4':
                player.display_stats()
            else:
                print("Invalid choice. Try again.")
                
        if wizard.health > 0:
            print('\n\nNow it is the evil wizard turn!')
            wizard.start_turn()
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            print("Game Over!")
            break

    if wizard.health <= 0:
        print(f"{wizard.name} has been defeated by {player.name}!")
        print("Congratulations, you win!")

def main():
    print("Welcome to the Defeat the Evil Wizard Game!")
    print("Prepare for battle!\n")
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()