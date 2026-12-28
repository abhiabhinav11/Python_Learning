word="java"
def searching(word):
    with open("practice.txt","r") as f :
        data=f.read()
        if(data.find(word) != -1):
            print("foundd")
        else:
            print("not found")    

searching("learning")

# in function we right how the word exist or not
