chess_board = [["#" for _ in range(8)] for _ in range(8)]
coordinates = {
               "rows": {"1": 7, 
                        "2": 6, 
                        "3": 5, 
                        "4": 4, 
                        "5": 3, 
                        "6": 2, 
                        "7": 1, 
                        "8": 0},

               "columns": {"a": 0,
                           "b": 1, 
                           "c": 2, 
                           "d": 3, 
                           "e": 4, 
                           "f": 5, 
                           "g": 6, 
                           "h": 7}
               }



def display_board(board: list[list[str]]) -> None:
    for row in board:
        row_string = ""
        for i in row:
            row_string += i
            row_string += " "
        print(row_string)


def set_starting_position(board: list[list[str]]) -> None:
    board[0][0], board[0][7] = "r", "r"
    board[0][1], board[0][6] = "n", "n"
    board[0][2], board[0][5] = "b", "b"
    board[0][3], board[0][4] = "q", "k"
    for i in range(8):
        board[1][i] = "p"

    board[7][0], board[7][7] = "R", "R"
    board[7][1], board[7][6] = "N", "N"
    board[7][2], board[7][5] = "B", "B"
    board[7][3], board[7][4] = "Q", "K"
    for i in range(8):
         board[6][i] = "P"

def is_valid_notation(coords: str) -> bool:
    if len(coords) < 2:
        return False
    elif len(coords) == 2 and coords[0] in coordinates["columns"] and coords[1] in coordinates["rows"]:
        return True
    else:
        return False

def convert_coords(coords: str) -> tuple[int, int]:
    column = coords[0]
    row = coords[1]
    column = coordinates["columns"][column]
    row = coordinates["rows"][row]
    return (row, column)

def is_valid_rook_move(start: tuple[int, int], end: tuple[int, int]) -> bool:
    return start[0] == end[0] or start[1] == end[1]

def is_valid_bishop_move(start: tuple[int, int], end: tuple[int, int]) -> bool:
    return abs(start[0] - end[0]) == abs(start[1] - end[1])

def is_valid_queen_move(start: tuple[int, int], end: tuple[int, int]) -> bool:
    return (start[0] == end[0] or start[1] == end[1]) or (abs(start[0] - end[0]) == abs(start[1] - end[1]))

def is_valid_king_move(start: tuple[int, int], end: tuple[int, int]) -> bool:
    return ((start[0] == end[0] or start[1] == end[1]) or (abs(start[0] - end[0]) == abs(start[1] - end[1]))) and (abs(start[0] - end[0]) <= 1 and abs(start[1] - end[1]) <= 1)

def is_valid_knight_move(start: tuple[int, int], end: tuple[int, int]) -> bool:
    return (abs(start[0] - end[0]) == 2 and abs(start[1] - end[1]) == 1) or (abs(start[0] - end[0]) == 1 and abs(start[1] - end[1]) == 2)

def is_valid_black_pawn_move(start: tuple[int, int], end: tuple[int, int]) -> bool:
    return start[0] < end[0] and abs(start[0] - end[0]) == 1

def is_valid_white_pawn_move(start: tuple[int, int], end: tuple[int, int]) -> bool:
    return start[0] > end[0] and abs(start[0] - end[0]) == 1

def move(board: list[list[str]], start: tuple[int, int], end: tuple[int, int]):
    piece = board[start[0]][start[1]]
    whats_on_end = board[end[0]][end[1]]
    if piece != "#" and start != end:
        if piece.lower() == "r":
            if is_valid_rook_move(start, end):
                board[start[0]][start[1]], board[end[0]][end[1]] = "#", piece
            else:
                print("illegal move")

        elif piece.lower() == "b":
            if is_valid_bishop_move(start, end):
                board[start[0]][start[1]], board[end[0]][end[1]] = "#", piece
            else:
                print("illegal move")

        elif piece.lower() == "q":
            if is_valid_queen_move(start, end):
                board[start[0]][start[1]], board[end[0]][end[1]] = "#", piece
            else:
                print("illegal move")

        elif piece.lower() == "k":
            if is_valid_king_move(start, end):
                board[start[0]][start[1]], board[end[0]][end[1]] = "#", piece
            else:
                print("illegal move")

        elif piece.lower() == "n":
            if is_valid_knight_move(start, end):
                board[start[0]][start[1]], board[end[0]][end[1]] = "#", piece
            else:
                print("illegal move")

        elif piece == "p":
            if is_valid_black_pawn_move(start, end):
                if whats_on_end == "#" and start[1] == end[1]:
                    board[start[0]][start[1]], board[end[0]][end[1]] = "#", piece
                elif whats_on_end != "#" and abs(start[1] - end[1]) == 1:
                    board[start[0]][start[1]], board[end[0]][end[1]] = "#", piece
                else:
                    print("illegal move")

        elif piece == "P":
            if is_valid_white_pawn_move(start, end):
                if whats_on_end == "#" and start[1] == end[1]:
                    board[start[0]][start[1]], board[end[0]][end[1]] = "#", piece
                elif whats_on_end != "#" and abs(start[1] - end[1]) == 1:
                    board[start[0]][start[1]], board[end[0]][end[1]] = "#", piece
                else:
                    print("illegal move")


            else:
                print("illegal move")


    else:
        print("illegal move")

set_starting_position(chess_board)
display_board(chess_board)
while True:
    while True:
        start = input("start: ")
        if is_valid_notation(start):
            start = convert_coords(start)
            break
        else:
            print("Invalid notation! (examples of correct notaion: a1, e4, h8, d5)")

    while True:
        end = input("end: ")
        if is_valid_notation(end):
            end = convert_coords(end)
            break
        else:
            print("Invalid notation! (examples of correct notaion: a1, e4, h8, d5)")

    move(chess_board, start, end)
    display_board(chess_board)