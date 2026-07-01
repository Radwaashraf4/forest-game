import time
import random

def print_pause(text):
    # Just prints the text and adds a pause for 2 second
    print(text)
    time.sleep(2)


def meet_wise_old_man(total_score, inventory, turn_count):
    # interact with man
    print_pause("You stumble upon an old man sitting beside a campfire.")
    print_pause("He looks at you with kind, but tired eyes.")
    choice = input("Do you want to talk to him or ignore him? (talk/ignore): ")

    if choice == "talk":
        print_pause(
            "'Ah, a lost soul,' he says. 'I can help you... if you're honest with me.'"
        )
        response = input("He asks: 'Are you afraid of the forest?' (yes/no): ")
        if response == "yes":
            print_pause(
                "'Fear keeps you alive,' he nods. 'Take this amulet. It'll protect you.'"
            )
            inventory.append("amulet")
            total_score += 2
        elif choice == "ignore":
            print_pause("'Brave... or foolish?' he mutters. 'Either way, beware of the shadows.'")
            total_score -= 1
    else:
        print_pause("You walk past him. He sighs, fading into the fog.")
        total_score -= 1

    print(f"Turn: {turn_count}, Score: {total_score}")
    return total_score, inventory


def random_event():
    # Pick a random event for the forest
    event = random.choice(["storm", "fog", "eerie silence"])
    if event == "storm":
        print_pause("A thunderstorm suddenly erupts above the forest.")
    elif event == "fog":
        print_pause("A thick fog rolls in, making it hard to see anything.")
    elif event == "eerie silence":
        print_pause("The forest suddenly falls into an eerie, unnatural silence.")


def intro(turn_count, total_score, inventory):
    # Setting the scene for the player: A dark, creepy forest where anything can happen
    random_event()
    print_pause("You find yourself lost in an ancient forest. Darkness surrounds you.")
    print_pause("No lights, just towering trees with twisted branches.")
    print_pause("Legends say no one escapes this place.")
    print_pause("You walk slowly over the cold, leaf-covered ground.")
    print_pause("You hear wolves howling... snakes hissing... something behind you.")
    print_pause("Your heart races. You whisper, I have to get out of here.")
    total_score, inventory = meet_wise_old_man(total_score, inventory, turn_count)
    print_pause("After a long walk, you spot a dirt road ahead.")
    print_pause("At the far end, a car approaches, its headlights piercing the dark.")


def wave_to_car(total_score, turn_count):
    # Uh-oh! The player decides to trust the car, but things take a dark turn.
    print_pause("You wave to the approaching car.")
    print_pause("It slows down and stops in front of you.")
    print_pause("A tall man in black steps out without saying a word.")
    print_pause("He gestures for you to get in.")
    print_pause("You hesitate, but fear and exhaustion make you accept.")
    print_pause("You sit in silence as the car moves through the forest.")
    print_pause("The man suddenly locks the doors and smiles oddly.")
    print_pause("You realize too late - he's not here to help.")
    print_pause("You've been captured. Game over.")
    total_score -= 1
    print(f"Turn: {turn_count}, Score: {total_score}")
    return total_score


def hide_from_car(total_score, turn_count):
    # You decide to hide from the car, but hear something strange in the woods...
    print_pause("You hide behind a tree, holding your breath as the car passes.")
    print_pause("Just as you relax, you see a soft white glow in the woods.")
    print_pause("Haunting singing floats in the air, drawing you toward it.")
    print_pause("Do you go toward the source of the sound?")
    total_score += 4
    print(f"Turn: {turn_count}, Score: {total_score}")
    return total_score


def approach_tribe(total_score, turn_count):
    # Following the mysterious sound leads you to an eerie ritual. Uh-oh!
    print_pause(
        "You step toward the glowing light and find a group dancing around a fire."
    )
    print_pause(
        "Their faces are hidden, and their movements are too perfect, too synchronized."
    )
    print_pause(
        "Suddenly, they freeze and stare at you, speaking in an unknown language."
    )
    print_pause("It dawns on you that they are not a tribe. They are cannibals.")
    print_pause("They start chasing you. You run towards a waterfall, cornered.")
    print_pause("Do you jump into the water to escape?")
    print(f"Turn: {turn_count}, Score: {total_score}")
    return total_score


def not_jump(total_score, turn_count):
    # the cannibals catch you.
    print_pause("You freeze in fear. The cannibals grab you and you scream for help.")
    print_pause("No one hears. Game over.")
    total_score -= 5
    print(f"Turn: {turn_count}, Score: {total_score}")
    return total_score


def ending_scene(total_score, turn_count):
    # You make the jump, and you wake up in a hospital!
    print_pause("You leap off the edge into the raging waters.")
    print_pause("Darkness swallows you.")
    print_pause("")
    print_pause("You awaken in a white room. Machines beep softly.")
    print_pause("Your family is gathered around, crying tears of joy.")
    print_pause("You are in a hospital! You survived.")
    print_pause("Congratulations! You escaped!")
    total_score += 10
    print(f"Turn: {turn_count}, Score: {total_score}")
    return total_score


def approach_friend(total_score, turn_count):
    # ask your friend for help
    print_pause("You spot your friend holding a flashlight. They are looking for you.")
    print_pause("You shout her name. She runs toward you and cries out, 'We found him!'")
    print_pause("Relief washes over you as they lead you to safety.")
    print_pause("You survived!")
    total_score += 10
    print(f"Turn: {turn_count}, Score: {total_score}")
    return total_score


def check_game_over(score, turns):
    # score or turn conditions
    if score >= 15:
        print_pause("You’ve mastered the forest and survived. You win!")
        return True
    elif score <= -5:
        print_pause("Your fear consumed you. You are lost forever...")
        return True
    elif turns >= 10:
        print_pause("You wandered too long in the forest and got lost...")
        return True
    return False


def game():
    # The game loop
    total_score = 0
    turn_count = 0
    inventory = []
    while True:
        intro(turn_count, total_score, inventory)
        turn_count += 1
        if check_game_over(total_score, turn_count):
            break
        while True:
            print("What would you choose:")
            print("1. Wave to the car for help")
            print("2. Hide from the car")
            print(f"Turn: {turn_count}, Score: {total_score}")
            choice = input("(please enter 1 or 2): ")
            if choice == "1":
                total_score = wave_to_car(total_score, turn_count)
                turn_count += 1
                break
            elif choice == "2":
                total_score = hide_from_car(total_score, turn_count)
                turn_count += 1
                while True:
                    follow_sound = input("Follow the sound? (y/n): ")
                    if follow_sound == "y":
                        total_score = approach_tribe(total_score, turn_count)
                        while True:
                            jump = input("Jump into the water? (y/n): ")
                            if jump == "y":
                                total_score = ending_scene(total_score, turn_count)
                                turn_count += 1
                                break
                            elif jump == "n":
                                total_score = not_jump(total_score, turn_count)
                                break
                            else:
                                print_pause("Please enter y or n.")
                        break
                    elif follow_sound == "n":
                        total_score = approach_friend(total_score, turn_count)
                        turn_count += 1
                        break
                    else:
                        print_pause("Please enter y or n.")
                break
            else:
                print_pause("Invalid choice. Please try again.")

        if check_game_over(total_score, turn_count):
            break

        while True:
            again = input("Play again? (y/n): ")
            if again == "n":
                print_pause(f"Final score: {total_score}")
                print_pause("Thanks for playing!")
                return
            elif again == "y":
                total_score = 0
                break
            else:
                print_pause("Please enter y or n.")


if __name__ == "__main__":
    game()
