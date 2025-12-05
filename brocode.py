#slot machine

import random
import time


def spin_row():
    symbols = ['🍒', '🍉', '🥭', '🔔',]

    results = []

    for i in range (3):
        results.append(random.choice(symbols))
    return results

def print_row(row,):
    print("***************")
    print(" | ".join(row))
    print("***************")

def get_payout(row,bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 2
        elif row[0] == '🍉':
            return bet * 3
        elif row[0] == '🥭':
            return bet * 4
        elif row[0] == '🔔':
            return bet * 5
    return 0

def main():
    balance = 100
    print("========================")
    print("welcome to python slots")
    print("symbols : 🍒 🍉 🥭 🔔")
    print("========================")

    while balance > 0:
        print(f"Current balance : ${balance}")

        bet = input("palce your bet : ")
        
        if not bet.isdigit :
            print("please enter a valid number")
            continue
        bet = int(bet)
        if bet > balance:
            print("insufficinet balnace ")
            continue
        elif bet<0:
            print("bet must be greater than 0")
            continue
        else :
            balance = balance- bet 
            row =  spin_row()
            print("spinning........")
            time.sleep(2)
            print_row(row)

            payout = get_payout(row,bet)
            if payout >0:
                balance+= payout 
                print(f"You won 🤑 ${payout}")
                play_agian =  input("Do you want to play again (Y/N) : ").lower() 
                if play_agian != "y":
                    print("============================================")
                    print(f"Game Over! Your final balance is ${balance}")
                    print("============================================")
                    break
            else :
                print("You lost!😯 ")    
    

            
if __name__=='__main__':
    main()