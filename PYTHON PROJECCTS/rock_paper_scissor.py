import random
def play():
    user = input("type 'r' for rock , 'p' for paper , 's' for scissor : ")
    computer=random.choice(['r','p','s'])
    print(f"the opponent choise is {computer}")
    #p>r,r>s,s>p
    if user==computer:
        return "It's a tie"
    if is_win(user,computer):
        return "you won!"
    return "you lost!"
def is_win(player,opponent):
    if(player=='r' and opponent=='s') or (player=='p' and opponent=='r') or (player=='s' and opponent=='p'):
        return True
print(play())
    