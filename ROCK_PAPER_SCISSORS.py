import random

emoji = {'r':'⛰','p':'📄','s':'✂'}
choices = ('r','p','s')






while True:

    def get_user_choice():
        user_choice = input('Rock,Paper or Scissors?(r/p/s): ').lower()
        if user_choice  in choices:
            return user_choice
        else:
            print('Invalid choice!')



    def display_choices(user_choice,computer_choice):
        print(f'You chose {emoji[user_choice]}')
        print(f'Computer chose {emoji[computer_choice]}')

    def determining_winner(user_choice,computer_choice):
        if user_choice == computer_choice:
            print('🤞You Tie.')
        elif (user_choice == 'r' and computer_choice == 's') or (user_choice == 's' and computer_choice == 'p') or (user_choice == 'p'and computer_choice == 'r'):
            print('🎉You win.')
        else:
            print('😥You lose')


    
    def play_game():
        while True:
            user_choice = get_user_choice()

            computer_choice = random.choice(choices)

            display_choices(user_choice,computer_choice)

            determining_winner(user_choice,computer_choice)

            while True:
                user_proceed = input('Do you want to continue?(y/n): ').lower()
                if user_proceed == 'y':
                    continue
                elif user_proceed == 'n':
                    break
                else:
                    print('Invalid choice!')
                    continue


