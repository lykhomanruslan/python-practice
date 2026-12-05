maze = [
    ["S", ".", ".", "#", "."],
    ["#", "#", ".", "#", "."],
    [".", ".", ".", ".", "."],
    [".", "#", "#", "#", "#"],
    [".", ".", ".", ".", "E"]
]
position=[0,0]
def main():
    print("Start position: (0, 0)")
    while True:
        user=input("Move (N/S/E/W): ")
        if user=="N":
            if position[1]-1<0 or position[1]+1>4:
                print("You can\'t go there!")
            elif maze[position[1]-1][position[0]]=="#":
                print("There is a wall there!")
            elif maze[position[1]-1][position[0]]=="E":
                position[1]-=1
                print(f"Current position: ({position[0]}, {position[1]})")
                print("You found the exit! You win!")
                break
            else:
                position[1]-=1
                print(f"Current position: ({position[0]}, {position[1]})")
        elif user=="S":
            if position[1]+1<0 or position[1]+1>4:
                print("You can\'t go there!")
            elif maze[position[1]+1][position[0]]=="#":
                print("There is a wall there!")
            elif maze[position[1]+1][position[0]]=="E":
                position[1]+=1
                print(f"Current position: ({position[0]}, {position[1]})")
                print("You found the exit! You win!")
                break
            else:
                position[1]+=1
                print(f"Current position: ({position[0]}, {position[1]})")
        elif user=="E":
            if position[0]+1<0 or position[0]+1>4:
                print("You can\'t go there!")
            elif maze[position[1]][position[0]+1]=="#":
                print("There is a wall there!")
            elif maze[position[1]][position[0]+1]=="E":
                position[0]+=1
                print(f"Current position: ({position[0]}, {position[1]})")
                print("You found the exit! You win!")
                break
            else:
                position[0]+=1
                print(f"Current position: ({position[0]}, {position[1]})")
        elif user=="W":
            if position[0]-1<0 or position[0]-1>4:
                print("You can\'t go there!")
            elif maze[position[1]][position[0]-1]=="#":
                print("There is a wall there!")
            elif maze[position[1]][position[0]-1]=="E":
                position[0]-=1
                print(f"Current position: ({position[0]}, {position[1]})")
                print("You found the exit! You win!")
                break
            else:
                position[0]-=1
                print(f"Current position: ({position[0]}, {position[1]})")
main()
