board = {'1':' ','2':' ','3':' ',
         '4':' ','5':' ','6':' ',
         '7':' ','8':' ','9':' ',}
boardKey = []

for key in board:
    boardKey.append(key)

#board
def Board(row):
    print("|"+row['1']+"|"+row['2']+"|"+row['3']+"|")
    print("--+--+--")
    print("|"+row['4']+"|"+row['5']+"|"+row['6']+"|")
    print("--+--+--")
    print("|"+row['7']+"|"+row['8']+"|"+row['9']+"|")

def game():
    turn = "x"
    count = 0

    for i in range(10):
        Board(board)
        print("It's",turn,"'s turn")
        move = input()

        if board[move] == " ":
            board[move] = turn
            count+=1
        else:
            print("Space is allready used.Pick a new space_")
            continue
        
        if count>=5:
            if board['1']==board['2']==board['3']!=" ":
                print(turn," Wins")
                break
            elif board['4']==board['5']==board['6']!=" ":
                print(turn," Wins")
                break
            elif board['7']==board['8']==board['9']!=" ":
                print(turn," Wins")
                break
            elif board['1']==board['5']==board['9']!=" ":
                print(turn," Wins")
                break
            elif board['3']==board['5']==board['7']!=" ":
                print(turn," Wins")
                break
            elif board['1']==board['4']==board['7']!=" ":
                print(turn," Wins")
                break
            elif board['2']==board['5']==board['8']!=" ":
                print(turn," Wins")
                break
            elif board['3']==board['6']==board['9']!=" ":
                print(turn," Wins")
                break
        
        if count==9:
            print("It's a tie")
        
        if turn == "x":
            turn="o"
        else:
            turn="x"
    
    restart = input("Do you want to play another round?(Y/N): ")
    if restart.lower() == "y":
        for key in boardKey:
            board[key] = " "
        game()
if __name__ == "__main__":
    game()
