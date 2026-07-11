#!/usr/bin/python3

from time import sleep
import random


# Zuweisung der Feldnummern zu den 'Adressen', also dem Index im String
field_dictionary = {1: 44, 2: 49, 3: 54, 4: 155, 5: 160, 6: 165, 7:270, 8: 275, 9: 280}

impossible_moves = []

win_conditions = [[44, 49, 54], [155, 160, 165], [270, 275, 280], [44, 155, 270], [49, 160, 275], [54, 165, 280], [44, 160, 280], [54, 160, 270]]

smiley_list = ["#######		 #######", " ____             ____", "(  * )		 (  * )", " ----             ----", "", "         /   \ ", "        /     \ ", "        \/\_/\/", "", "", "|---\_____________/---|", "|		      |", " \		     /", "   \_______________/"]


current_string = """ 1		## 2		## 3		
		##		##		
		##		##		
    	 	##	 	##	 	
		##		##		
		##		##		
##################################################
 4		## 5		## 6
		##		##
	 	##	 	##	 
		##		##
		##		##
##################################################
 7		## 8		## 9
		##		##
		##		##
	 	##	 	##	 
		##		##
		##		##
"""



def welcome_message():
    print("Herzlich willkommen zu Tic-Tac-Toe!")



def zeichen_wahl():
    zeichen_auswahl = input("\nWelches Zeichen möchtest du wählen? 'x' oder 'o': ")

    if zeichen_auswahl == "x" or zeichen_auswahl == "X":
        print("Gewähltes Zeichen: x")
        return "x"

    elif zeichen_auswahl == "o" or zeichen_auswahl == "O":
        print("Gewähltes Zeichen: o")
        return "o"

    else:
        print("Ungültige Eingabe. Bitte versuche es erneut.")
        return zeichen_wahl()



def evaluate_com_symbol():
    if user_zeichen == "x":
        return "o"

    elif user_zeichen == "o":
        return "x"



def check_if_taken(field_no):
    field_address = field_dictionary[field_no]
    if current_string[field_address] == "x" or current_string[field_address] == "o":
        return 1
    else:
        return 0



def player_move():
    global current_string

    print("\n" + current_string)

    field_no = input("Gib die Zahl des Feldes ein, bei dem du dein Zeichen setzen möchtest: ")

    for i in range(1, 10):

        if i == int(field_no):
            field_no = i

            if check_if_taken(field_no) == 1:
                print("Dieses Feld ist leider schon besetzt. Bitte versuch es erneut.")
                sleep(4)
                return player_move()

            elif check_if_taken(field_no) == 0:
                tic_list = []

                for letter in current_string:
                    tic_list.append(letter)

                #print(tic_list)

                address = field_dictionary[field_no]
                tic_list[address] = user_zeichen

                current_string = ""
                for item in tic_list:
                    current_string += item

                global impossible_moves
                impossible_moves.append(field_no)

                print("\nDein Zeichen wurde erfolgreich gesetzt.")
                sleep(3)

                if is_it_won(user_zeichen) == 1:
                    print("\n" + current_string)
                    for string in smiley_list:
                        print(string)
                    return print("\nDas Spiel ist vorbei. Du hast gewonnen!")

                if is_it_full() == 1:
                    return print("\nDas Spiel ist vorbei. Keiner hat gewonnen!")

                print("Jetzt ist der Computer am Zug.")

                if com_move() == 1:
                    print("\n" + current_string)
                    return print("\nDas Spiel ist vorbei. Du hast verloren!")

                sleep(3)


                return player_move()



    print("Wrong input. Please try again.")
    return player_move()



def com_move():
    global current_string

    move = random.randint(1, 9)
    if check_if_taken(move) == 1:
        return com_move()

    tic_list = []
    for letter in current_string:
        tic_list.append(letter)

    address = field_dictionary[move]
    tic_list[address] = com_zeichen

    current_string = ""

    for item in tic_list:
        current_string += item

    if is_it_won(com_zeichen) == 1:
        return 1



def is_it_won(sign):
    global current_string

    # Horizontal

    # Top
    if current_string[44] == sign and current_string[49] == sign and current_string[54] == sign:
        return 1

    # Middle
    elif current_string[155] == sign and current_string[160] == sign and current_string[165] == sign:
        return 1

    # Bottom
    elif current_string[270] == sign and current_string[275] == sign and current_string[280] == sign:
        return 1


    # Vertikal

    # Links
    elif current_string[44] == sign and current_string[155] == sign and current_string[270] == sign:
        return 1

    # Mitte
    elif current_string[49] == sign and current_string[160] == sign and current_string[275] == sign:
        return 1

    # Rechts
    elif current_string[54] == sign and current_string[165] == sign and current_string[280] == sign:
        return 1


    # Diagonal

    # Links oben - Rechts unten
    elif current_string[44] == sign and current_string[160] == sign and current_string[280] == sign:
        return 1

    # Rechts oben - Links unten
    elif current_string[54] == sign and current_string[160] == sign and current_string[270] == sign:
        return 1



def is_it_full():
    is_taken = []

    for element in field_dictionary:
        #print(field_dictionary[element])
        address = field_dictionary[element]

        if current_string[address] == "o" or current_string[address] == "x":
            is_taken.append(address)


    if len(is_taken) == 9:
        return 1




welcome_message()

user_zeichen = zeichen_wahl()
com_zeichen = evaluate_com_symbol()

player_move()
