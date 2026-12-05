import sys

def main():
    user=sys.argv[1]
    if user=="add":
        file=open("todo.txt", "a")
        file.write(f"{sys.argv[2]}\n")
        print("Task added.")
    elif user=="list":
        try:
            file=open("todo.txt", "r")
            contents=file.readlines()
            counter=0
            for line in contents:
                counter+=1
                print(f"{counter}. {line}", end="")
        except FileNotFoundError:
            print("No tasks.")
    elif user=="delete":
        file=open("todo.txt", "r")
        contents=file.readlines()
        contents.pop(int(sys.argv[2])-1)
        file=open("todo.txt", "w")
        for line in contents:
            file.write(line)
        print("Task deleted.")
main() 
        
    
