while True: #3
    x = int(input("Player no 1 put a number between 1 -10 (hide it from player 2)""\n"))

    if x <= 10 and x>=1:
        count = 1 
        while True:
            y = int(input("guess the true no:"))
            if y==x :
                print("the number was right in", count , "times")
                restart = input("do you want to restart game :   ").lower()
                if restart != 'yes':
                    exit()
                else:
                     break
                

            else:
                print("haha the number was not right try again")
                count = count + 1
                count2 = input ("want to try again yes/no").lower()
                if count2!= "yes":
                    restart2 = input ("do you want to restart game  :").lower()
                    if restart2 != "yes":
                        exit()
                    else:
                        break
            
    else:
        print("wrong input don't play with me")
        count3 = input("want to continue yes / no ").lower()
        if count3!="yes":
            break
