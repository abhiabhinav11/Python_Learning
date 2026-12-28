# check the word belong to which line in the file 

def check_word():
    word="learning"
    line=1
    data=True
    with open("practice.txt","r") as f:
        while data:
            data=f.readline()
            if(word in data):
                print(line)
                return
            line +=1
        
        return -1

check_word()    
        