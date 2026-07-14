import random

def main():
    print("Juego de piedra, papel o tijera")
    print("===============================")

    option_list = ["piedra", "papel", "tijera"]
    # captura y verifica que la opción del usuario esté en la lista
    user_option = input_validator(option_list)
    print("===============================")
    bot_option = random.choice(option_list)

    if user_option == bot_option:
        print(f"Tú: {user_option}, Bot: {bot_option}")
        print("Empate")

    elif user_option == "piedra" and bot_option == "tijera":
        print(f"Tú: {user_option}, Bot: {bot_option}")
        print("Piedra le gana a Tijera.")
        print("Has ganado")

    elif user_option == "tijera" and bot_option == "papel":
        print(f"Tú: {user_option}, Bot: {bot_option}")
        print("Tijera le gana a Papel.")
        print("Has ganado")

    elif user_option == "papel" and bot_option == "piedra":
        print(f"Tú: {user_option}, Bot: {bot_option}")
        print("Papel le gana a piedra")
        print("Has ganado")

    else:
        print(f"Tú: {user_option}, Bot: {bot_option}")
        print(f"{bot_option} le gana a {user_option}")
        print("Has perdido")

def input_validator(option_list):
    error_message = "Digita una opción válida"
    while True:
        try:
            option = input("Escriba su opción (piedra, papel, tijera) ")
            if option.lower() in option_list:
                choice = option
                return choice
            else:
                print(error_message)
        except:
            print(error_message)

if __name__ == "__main__":
    main()