import sys
import time

player = {
    "health":100,
    "max_health":100,
    "money":10,
    "sword":True,
    "lantern":False,
    "mysterious_totem":False,
    "key":False,
    "knowledge":0
}






def load():
    print()
    print()
    print("Loading next scene ", end="", flush = True)
    for _ in range(6):
        time.sleep(0.3)
        print("..................", end="", flush=True)
    print()
    print()



def sp(text):
    for i in str(text):
        print(i,end="",flush=True)
        time.sleep(0.05)
    print()


def start():
    print("-------------------------------------------------------------------------------------------------------------------------------------------")
    print("{    ==========     ||      ||    ==========           ==========     =========     =========    ==========     ========  ==========      }")
    print("{        ||         ||      ||    ||                   ||           ||         ||   ||      ||   ||           ||              ||          }")
    print("{        ||         ||      ||    ||                   ||           ||         ||   ||      ||   ||           ||              ||          }")
    print("{        ||         ||======||    ==========           ==========   ||         ||   ||=====||    ==========     ========      ||          }")
    print("{        ||         ||      ||    ||                   ||           ||         ||   ||      ||   ||                     ||    ||          }")
    print("{        ||         ||      ||    ||                   ||           ||         ||   ||       ||  ||                     ||    ||          }")
    print("{        ||         ||      ||    ==========           ||             =========     ||       ||  ==========     ========      ||          }")
    print("-------------------------------------------------------------------------------------------------------------------------------------------")
    print()
    print()
    sp("Something is hidden deep in the forest. It has been causing disturbances around the kingdom recently.")
    sp("Animals have fled, harvest is pitiful and rivers are drying up.")
    sp("Your quest, if you choose to accept it, is to find that mysterious object and return peace to the kingdom.")
    sp("Knight, will you save us?                        [yes/no]")
    while True:
        a = input(":").strip().lower()
        if a in ['yes', 'no']:
            if a == "yes":
                sp("I knew you would take this matter seriously. Let's go into THE FOREST!!!!!")
                scene1()
                break
            else:
                print("Oh well, the kingdom shall wait.")
                sys.exit(0)
            
        print("What gibberish are you speaking?")
    

def scene1():
    sp("Knight, the forest is filled with many dangers.")
    sp("Remember this: ")
    sp("                Never, ever listen to a talking tree ")
    sp("Now go! The kingdom depends on you.")


    load()

    scene2()


def scene2():
    print(r"     /\   /\ /\ /\  /\    /\     ")
    print(r"    /  \ /  \  /  \/  \  /  \    ")
    print(r"   /    \    \/   /    /\   \    ")
    print(r"   /    \    \   /    /  \   \   ")
    print(r"  /______\____\__/___/____\__\   ")
    print(r"     ||   ||    ||  || || ||     ")
    print(r"    _||___||____||__||_||_||_____")





    sp("You wander into the forest, with nothing but your armor and your steed.")
    sp("Trees loom ominously, and you occasionally see eyes staring at you out of the darkness.")
    sp("If all goes well, you will reach the center of the forest in 5 days.")


    load()

    scene3()


def scene3():
    print(r"                        /\                                      ")
    print(r"                       /  \                                       ")
    print(r"                      /    \                                    ")
    print(r"                      /    \                                    ")
    print(r"    \~~~~\           /      \                 /     /              ")
    print(r"     \~~~~\         /        \               /     /              ")
    print(r"      \~~~~\       /          \             /     /                ")
    print(r"       \~~~~\      /          \            /     /               ")
    print(r"       /~~~~/     /            \          /     /                  ")
    print(r"      /~~~~/     /              \        /     /                   ")
    print(r"     /~~~~/     /_______||_______\      /     /                  ")
    print(r"     \~~~~\             ||             /     /                   ")
    print(r"      \~~~~\           /||\           /     /                    ")
    print(r"       \~~~~\         /||||\         /     /                      ")
    print(r"        \~~~~\                      /     /                       ")
    print(r"         \~~~~\        ____________/     /                        ")
    print(r"          \~~~~\      /                 / ")
    print(r"           \~~~~\    /       __________/")
    print(r"           /~~~~/    |       |")
    print(r"          /~~~~/     |       |")
    print()

    sp("After hours of travelling, you come across two possible paths in the road. To your left is a winding river, that you have no idea where it ends. To your right, the path leads deeper into the forest.")
    sp("Where do you go?                  [left/right]")

    while True:
        a = input(": ").strip()

        if a == "left":
            load()
            scene4()
            break

        elif a == "right":
            load()
            scene5()
            break


    print("Choose left or right.")






def scene4():


    print(r"""
                       /\
                      /  \
                 /\  /    \  /\
                /  \/      \/  \
               /                \
              /                  \
             /                    \
            /                      \
           /                        \
          /                          \
         /                            \
            \~~~~~\
             \~~~~~\
              \~~**~\
               \~~~~~\
               /~~~~~/
              /~~~~~/
             /~~~~~/
             
    """)

    sp("You follow the river deeper into the forest.")
    sp("The water is strangely blue.")
    print()
    sp("You notice something shining beneath the water.")

    print()
    print("[1] Reach into the water")
    print("[2] Ignore it and continue")

    while True:
        a = input(": ").strip()

        if a == "1":

            print()
            sp("You reach into the cold water.")
            sp("Your hand closes around something metallic.")
            print()
            sp("You pull out an OLD IRON KEY.")

            player["key"] = True
            player["knowledge"] += 1

            print()
            sp("You have obtained: [IRON KEY]")

            load()
            scene6()
            break

        elif a == "2":

            print()
            sp("You decide that touching mysterious objects is probably")
            sp("not the wisest thing to do.")

            load()
            scene6()
            break

        print("Choose 1 or 2.")



def scene5():


    print(r"""
              /\
             /  \
            /____\ /  /\/ 
              ||  /  /  \
                 /   /  \
           /\   /   //__\
          /  \ /   /  ||
          /__\/   / /\
           ||/   / /__\
            /   /   ||
           /   /

""")

    sp("The path becomes darker.")
    sp("Your horse refuses to move forward.")
    print()
    sp("Suddenly...")
    print()
    print("                    G R R R R R R R...")
    print()
    sp("Two glowing eyes appear between the trees.")

    print()
    sp("[1] Draw your sword")
    sp("[2] Slowly back away")
    sp("[3] Throw a rock into the bushes")

    while True:
        a = input(": ").strip()

        if a == "1":

            print()
            sp("You draw your sword!")

            time.sleep(1)

            print(r"""
                      /\
                     /  \
                    / || \
                   /  ||  \
                      ||
                   ___||___
                  /   ||   \
                 /    ||    \
                      ||
                     /  \
                    /____\
            """)

            sp("A giant wolf leaps from the darkness!")

            player["health"] -= 25

            print()
            sp("The wolf attacks you!")
            sp("You lose 25 health.")
            sp("Health:", player["health"])

            if player["health"] <= 0:
                game_over("The wolf was too powerful.")

            print()
            sp("But your sword strikes the wolf.")
            sp("It flees into the darkness.")

            load()
            scene6()
            break

        elif a == "2":

            print()
            sp("You slowly step backwards.")
            sp("The creature watches you.")
            sp("Then it disappears.")

            player["knowledge"] += 1

            load()
            scene6()
            break

        elif a == "3":

            print()
            sp("You throw a rock into the bushes.")

            time.sleep(1)

            sp("The creature runs after it!")
            sp("You quickly continue down the path.")

            load()
            scene6()
            break

        print("Choose 1, 2, or 3.")



def scene6():


    print(r"""
                 /\                 /\
                /  \               /  \
               /    \             /    \
              /      \___________/      \
             /                           \
            /                             \

                    ___________
                   /  ________ \
                  /   ********  \
                 /_______________\

                       /\
                      /  \
                     /____\
                     |    |
                     |____|

                 [ abandoned camp ]
    """)

    sp("You discover an abandoned campsite.")
    sp("The firepit just has a bunch of burnt firewood but still feels warm.")
    print()
    sp("A backpack lies beside the fire.")

    print()
    sp("[1] Search the backpack")
    sp("[2] Leave it alone")

    while True:
        a = input(": ").strip()

        if a == "1":

            print()
            sp("You search the backpack.")

            player["money"] += 5
            player["lantern"] = True

            sp("You find 5 coins and a small lantern.")
            sp("You obtained: [LANTERN]")

            load()
            scene7()
            break

        elif a == "2":

            print()
            sp("You decide not to disturb the belongings of whoever")
            sp("camped here.")

            load()
            scene7()
            break

        print("Choose 1 or 2.")



def scene7():


    print(r"""
                              /\
                             /  \
                            /^^^^\
                           /^^^^^^\
                          /^^^^^^^^\
                         /^^^^^^^^^^\
                        /^^^^^^^^^^^^\
                       /^^^^^^^^^^^^^^\
                      /^^^^^^^^^^^^^^^^\
                            ||  ||
                            ||  ||
                            ||  ||
                        ____||__||____
                       /              \
                      /                \
                     /__________________\

                         THE TREE
    """)

    sp("You continue through the forest.")
    sp("Eventually, you find a massive ancient tree.")
    print()
    sp("Suddenly...")
    print()
    print("TREE: \"Knight...\"")
    print()
    sp("You freeze.")
    print()
    print("TREE: \"Why have you come to my forest?\"")

    print()
    sp("You remember the warning from the kingdom.")
    print()
    sp("NEVER LISTEN TO A TALKING TREE.")

    print()
    sp("[1] Talk to the tree")
    sp("[2] Attack the tree")
    sp("[3] Run away")

    while True:
        a = input(": ").strip()

        if a == "1":

            print()
            sp("You decide to speak with the tree.")
            print()
            sp("KNIGHT: \"What is causing the disturbances?\"")
            print()
            sp("TREE: \"Something ancient sleeps beneath the forest.\"")
            sp("TREE: \"It has begun to awaken.\"")
            print()
            sp("TREE: \"If you seek it, go to the center.\"")
            sp("TREE: \"But beware... not everything wants you dead.\"")

            player["knowledge"] += 2

            load()
            scene8()
            break

        elif a == "2":

            print()
            sp("You swing your sword at the tree!")

            print()
            sp("The tree's branches suddenly move.")

            player["health"] -= 15

            print("A branch slams into you.")
            sp("You lose 15 health.")

            if player["health"] <= 0:
                game_over("The ancient tree defeats you.")

            print()
            sp("The tree does not attack again.")
            print()
            sp("TREE: \"Foolish knight...\"")

            player["knowledge"] += 1

            load()
            scene8()
            break

        elif a == "3":

            print()
            sp("You immediately run away.")

            sp("Behind you, the tree whispers:")
            print()
            print("\"You cannot escape your destiny.\"")

            load()
            scene8()
            break

        print("Choose 1, 2, or 3.")



def scene8():


    print(r"""
                     ______________________
                    /|                    |\
                   / |                    | \
                  /  |      RUINS         |  \
                 /   |                    |   \
                /____|____________________|____\
                |    |                    |    |
                |    |       ____         |    |
                |    |      |    |        |    |
                |    |      |    |        |    |
                |____|______|____|________|____|

                    /\
                   /  \
                  /____\
                  |    |
                  |    |

              ANCIENT FOREST RUINS
    """)

    sp("You arrive at the ruins of an ancient building.")
    print()
    sp("A large stone door blocks your path.")
    sp("There is a strange keyhole in the center.")

    if player["key"]:

        print()
        sp("The iron key you found earlier fits perfectly.")

        print()
        sp("[1] Open the door")
        sp("[2] Continue around the ruins")

        while True:
            a = input(": ").strip()

            if a == "1":

                print()
                sp("You insert the key.")
                print()
                print("CLICK.")
                print()
                sp("The ancient door opens.")
                sp("Nothing really happens")
                player["knowledge"] += 2

                load()
                scene9()
                break

            elif a == "2":

                load()
                scene9()
                break

            print("Choose 1 or 2.")

    else:

        print()
        sp("You do not have a key.")
        sp("You decide to continue through the forest.")

        load()
        scene9()



def scene9():


    print(r"""
                            /\
                           /  \
                          /    \
                         /      \
                        /        \
                       /          \
                      /            \
                     /              \
                    /                \
                   /                  \
                  /                    \
                 /                      \
                /                        \
               /                          \
              /                            \
             /______________________________\

                    ||||||||||||||||
                    ||    HEART    ||
                    ||    OF THE   ||
                    ||    FOREST   ||
                    ||||||||||||||||

                         ~~~~~
                      ~~~~~~~~~
                    ~~~~~~~~~~~~~
    """)

    sp("You finally reach the center of the forest.")
    print()
    sp("There it is.")
    print()
    sp("A gigantic tree stands in the middle of a clearing.")
    sp("Its roots spread across the entire forest.")
    print()
    sp("At the base of the tree is a glowing blue crystal.")
    print()
    print("THUMP.")
    print()
    print("THUMP.")
    print()
    print("THUMP.")
    print()
    print("The entire forest shakes.")

    load()

    scene10()



def scene10():


    print(r"""
                         .-=========-.
                       .'              '.
                      /    .------.      \
                     /    /        \      \
                    |    |   ****   |      |
                    |    |  ******  |      |
                    |    |   ****   |      |
                     \    \        /      /
                      \    '------'      /
                       '.              .'
                         '-.________.-'

                              ||
                              ||
                         _____||_____
                        /            \
                       /              \
                      /________________\

                       THE MYSTERIOUS
                            TOTEM
    """)

    sp("You approach the crystal.")
    print()
    sp("But as you get closer, you realize it isn't a crystal.")
    print()
    sp("It is an ancient totem.")
    print()
    sp("The totem is pulsing with energy.")
    print()
    sp("A voice echoes through the forest:")
    print()
    print("\"Knight... you have found me.\"")

    print()
    sp("[1] Touch the totem")
    sp("[2] Destroy the totem")
    sp("[3] Study the totem")

    while True:
        a = input(": ").strip()

        if a == "1":

            player["mysterious_totem"] = True
            player["knowledge"] += 3

            print()
            sp("You touch the totem.")

            print()
            sp("A massive wave of energy flows through you.")

            player["health"] = player["max_health"]

            print()
            sp("Your wounds disappear.")
            sp("Your health has been restored.")

            load()
            final_scene()
            break

        elif a == "2":

            print()
            sp("You raise your sword.")
            print()
            sp("You strike the totem!")

            player["health"] -= 30

            print()
            sp("A massive explosion throws you backwards.")
            sp("You lose 30 health.")

            if player["health"] <= 0:
                game_over("The power of the totem destroys you.")

            print()
            sp("The totem cracks, but does not break.")

            load()
            final_scene()
            break

        elif a == "3":

            print()
            sp("You carefully study the strange object.")

            print()
            sp("You discover ancient writing engraved into its surface.")

            print()
            print("\"WE ARE NOT THE DANGER.\"")
            print()
            print("\"WE ARE THE WARNING.\"")

            player["knowledge"] += 3

            load()
            final_scene()
            break

        print("Choose 1, 2, or 3.")



def final_scene():


    print(r"""
                              /\
                             /  \
                            /    \
                           /      \
                          /        \
                         /          \
                        /            \
                       /              \
                      /       ()       \
                     /      (    )      \
                    /         ||         \
                   /          ||          \
                  /           ||           \
                 /____________||____________\

                         THE TOTEM

                            _
                           ( )
                           /|\
                          / | \
                            |  
                           / \
                          /   \
    """)

    sp("The forest suddenly becomes silent.")
    print()
    sp("The voice speaks one final time.")
    print()
    print("\"Now you must decide what happens next.\"")

    print()
    sp("[1] Destroy the mysterious object")
    sp("[2] Take the mysterious object back to the kingdom")
    sp("[3] Leave it in the forest")
    sp("[4] Ask what the disturbances really mean")

    while True:
        a = input(": ").strip()

        if a == "1":
            ending_destroy()
            break

        elif a == "2":
            ending_kingdom()
            break

        elif a == "3":
            ending_guardian()
            break

        elif a == "4":
            ending_truth()
            break

        print("Choose 1, 2, 3, or 4.")



def ending_destroy():


    print(r"""
                              /\
                             /  \
                            /____\
                           /      \
                          /  XXXX  \
                         /   XXXX   \
                        /___________\

                       THE TOTEM FALLS
    """)

    sp("You raise your sword one final time.")
    print()
    sp("With all your strength, you strike the totem.")
    print()
    sp("CRACK.")
    print()
    sp("The mysterious object shatters.")
    print()
    sp("A huge wave of energy spreads through the forest.")
    print()
    sp("Then...")
    print()
    print("Silence.")

    print()
    sp("The disturbances stop.")
    sp("The animals slowly return.")
    sp("The forest becomes peaceful once again.")

    print()
    sp("You return to the kingdom as a hero.")

    print()

    sys.exit(0)



def ending_kingdom():


    print(r"""
                 __________________________
                |                          |
                |        KINGDOM           |
                |                          |
                |            /\            |
                |           /  \           |
                |          /____\          |
                |             ||           |
                |_____________||___________|

                         THE KING
    """)

    sp("You carefully remove the mysterious object.")
    print()
    sp("The forest shakes violently.")
    print()
    sp("But you manage to escape.")

    print()
    sp("You return to the kingdom and present the object to the king.")

    print()
    sp("The king stares at it in horror.")

    print()
    print("\"Where did you find this?\"")

    print()
    sp("You realize that the king knows exactly what it is.")

    print()
    sp("There are secrets in the kingdom that you were never told.")

    print()

    sys.exit(0)



def ending_guardian():

    print(r"""
                              /\
                             /  \
                            /^^^^\
                           /^^^^^^\
                          /^^^^^^^^\
                         /^^^^^^^^^^\
                        /^^^^^^^^^^^^\
                       /^^^^^^^^^^^^^^\
                            ||||
                            ||||
                            ||||

                         THE GUARDIAN
    """)

    sp("You decide to leave the object where it belongs.")
    print()
    sp("The forest grows calm.")
    print()
    sp("The ancient tree speaks:")
    print()
    sp("I thought wrong of humans. You are a kind one.")
    print()
    sp("You remain in the forest.")
    print()
    sp("Years later, travellers tell stories of a mysterious knight")
    sp("who protects anyone brave enough to enter the woods.")

    print()

    sys.exit(0)



def ending_truth():


    print(r"""
                         __________________
                        /                  \
                       /                    \
                      |      THE TRUTH      |
                      |                    |
                       \                  /
                        \________________/

                              ||||
                              ||||
                              ||||
    """)

    sp("You ask the mysterious presence:")
    print()
    sp("Why has the kingdom been disturbed?")
    print()
    sp("The forest responds.")
    print()
    sp("The kingdom has been stealing from the forest.")
    print()
    sp("They took pieces of the ancient totem.")
    print()
    sp("The disturbances were warnings.")
    print()
    sp("The forest was trying to protect itself.")

    print()
    sp("You finally understand.")
    print()
    sp("The forest was never attacking the kingdom.")
    print()
    sp("The kingdom was attacking the forest.")

    if player["knowledge"] >= 5:

        print()
        sp("Because of everything you discovered, you understand the truth.")
        sp("You return to the kingdom and expose those responsible.")

        print()
        sp("The stolen pieces are returned.")
        sp("The disturbances stop.")
        print()
        sp("The kingdom and the forest live in peace.")

        print()

    else:

        print()
        sp("You return to the kingdom with the warning.")
        sp("But nobody believes you.")

        print()
        sp("The disturbances continue.")

        print()

    sys.exit(0)



def game_over(reason):

    print()
    print("==========================================================================")
    print("                           GAME OVER")
    print("==========================================================================")
    print()

    print(r"""
                         .--------.
                       .'          '.
                      /   R.I.P.     \
                     |                |
                     |    KNIGHT      |
                     |                |
                      \              /
                       '.          .'
                         '-.____.-'

                           +---+
                           | X |
                           +---+
    """)

    print(reason)
    print()
    sp("Your journey through the forest has ended.")
    print()
    print("GAME OVER")

    sys.exit(0)




start()




























