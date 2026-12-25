#local and global variable

# this is the way to update a variable inside the function by assign variable as global
score=20
def update_score():
    global score
    score=25
    print(score)
update_score()    

# we can also update global varible without call varibale or update it inside the funtion

score=20
def multiply():
    return score*3
x=multiply()
print(x)

score=25  #here we update global variable
x=multiply()
print(x)

