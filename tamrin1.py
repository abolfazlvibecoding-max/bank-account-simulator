balance = input('enter your balance :')

try :
    balance = int(balance)
except ValueError:
    print('please enter a valid number')
    exit()
    
if balance < 0 :
    print('your balance must be positive ')
    exit()    
    
menu = {
        1 : "1:show balance" ,
        2 : "2:add money" ,
        3 : "3:take money" ,
        4 : "4:exit"
    }


def show_balance () :
        print(balance)


def add_money () :
    
    global balance 
    
    try :
        add = int(input("enter the number for adding money :"))
    except ValueError:
        print('please enter a valid number')
        return
        
    if add <= 0 :
        print('your number must be positive ')
    else :
        balance += add

def take_money () :
    
    global balance
    
    try :
        take = int(input('enter the number you want to take :'))
    except ValueError:
        print('please enter a valid number')
        return

    if take > balance :
        print('the number is bigger than balance:)')
        
    elif take <= 0 :
        print('your number must be positive ')

    else :
        balance -= take

while True :
    
    for option in menu.values() :
        print(option)
    
    try :
        choice = int(input("your answer :"))
    except ValueError:
        print('you must choose 1 to 4')
        continue

    if choice == 1:
        show_balance()
    
    elif choice == 2 :
        add_money()
     
    elif choice == 3 :
        take_money()  

    elif choice == 4 :

        break
        
    else:
        print('you must choose 1 to 4')