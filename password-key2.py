import random
import string
import time

user_password = input('enter your password :')
guss =[]

y = int(input('the first range :'))
z = int(input('the last range :'))


while True :

    x = string.ascii_lowercase + string.ascii_uppercase + string.digits
    password =  random.sample(x,random.randint(y,z))
    password2 = "".join(password)
    
    
    
    if user_password == password2 :
        print('the password found:)')
        print('the password is :',password2)
        break
    else :
        guss.append(password2)
        print(password2)
    

print(f' count of guss : {len(guss)}')
time.sleep(20)