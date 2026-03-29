import random
value=121
while True:
    user=int(input('Enter a number between (1 - 4): '))
    if user not in range(1,5):
        user=int(input('Again enter a number between (1 - 5): '))
    if value-user<=0:
        print("You have been won !!!")
        break
    value=value-user
    
    print('\n')
    print("Remaining value: ",value)
    cmpt=random.randrange(1,5)
    print('Enter via computer value (1 -5): ',cmpt)
    if value-cmpt<=0:
        print("Computer have been won !!!")
        break
    value=value-cmpt
    print('\n\n')
    print("Remaining value: ",value)
    if value<=0:
        start_again=input("If again start then 'yes' or 'no' type: ")
        if start_again in ('Yes', 'yes','YES','YEs','yES','yeS','yEs'):
            continue
        if start_again not in ('Yes', 'yes','YES','YEs','yES','yeS','yEs'):
            break
        value=21
        continue
    
