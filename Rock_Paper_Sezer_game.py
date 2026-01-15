# About : In this code i make a game of rock, paper, seazer.

# Decleare a function who's name is rock_paper_seazer.
def rock_paper_seazer():
    import random as r

    # make a loop to start the game again, if user want play again.
    while True:

        # Take a input by user
        user = input('enter "r" : Rock🪨, "p" : Paper📄 , "s" : Seazer✂️  and "b" :Break : ').lower()
        
        # Create the Dic to show that user and computer selected. 
        dic = {"r" : "rock", "s" : 'seazer','p':'paper'}

        # if user don't want to play then by press b, Quit the game and see this massage. 
        if user == 'b':
            print('Thank you to play the game🥰')
            break

        # if user enter any other key the show this massage and tell to again enter.
        if user not in dic:
            print('please enter a valid input')
            continue

        # Computer select romdomly any one option.
        computer = r.choice(['r','p','s'])

        # show the user that what user choose.
        print(f'chosen by you : {dic[user]}')

        # show to the user that computer choose.
        print(f'chosen by computer : {dic[computer]}')

        # Here i declere the condetions and decide that who will win and who will lose.
        if (computer == user):
            print('Match Tai')
        elif (computer == "r" and user == "p") or (computer == "p" and user == 's') or (computer == 's' and user == 'r'):
            print('You are the winner 🥰')
        else :
            print('Computer is the winner🤗')

 # Finally call the function.
rock_paper_seazer()