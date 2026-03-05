   import random
def pick_balls_experiment():
    balls=['Blue','Red','Green']
    result=random.choice(balls)

    pro=balls.count('Red')/len(balls)
    print("Probability of Picking Red Balls is:",pro)
    if result =='Red':
        return 'Red Ball was Picked'
    else:
        return 'Better Luck next time'
res=pick_balls_experiment()
print(res)


    

