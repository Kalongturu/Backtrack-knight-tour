def solve_knights_tour(board_size, start_x, start_y):
    # Initialize the board with unvisited markers (e.g., -1 or 0)
    board = [[-1 for _ in range(board_size)] for _ in range(board_size)]
    
    # Define knight's possible moves (x and y offsets)
    move_x = [2, 1, -1, -2, -2, -1, 1, 2]
    move_y = [1, 2, 2, 1, -1, -2, -2, -1]
    
    # Start the tour
    board[start_x][start_y] = 0 # Mark the first move as 0
    
    if not solve_util(board_size, start_x, start_y, 1, board, move_x, move_y):
        print("Solution does not exist")
    else:
        # Code to visualize or print the solution
        print_solution(board)

def solve_util(board_size, curr_x, curr_y, move_count, board, move_x, move_y):
    if move_count == board_size * board_size:
        return True # Solution found

    # Try all 8 possible moves
    for i in range(8):
        next_x = curr_x + move_x[i]
        next_y = curr_y + move_y[i]

        if is_valid(board_size, next_x, next_y, board):
            board[next_x][next_y] = move_count # Make the move

            if solve_util(board_size, next_x, next_y, move_count + 1, board, move_x, move_y):
                return True # Solution continues

            # Backtrack: if the move fails, unmark the cell
            board[next_x][next_y] = -1 
            
    return False # No solution from this cell

def is_valid(board_size, x, y, board):
    # Check if the coordinates are within the board and the cell is unvisited
    return 0 <= x < board_size and 0 <= y < board_size and board[x][y] == -1

def print_solution(board):
    for row in board:
        print(" ".join([f"{cell:2}" for cell in row]))

# Example usage (8x8 board, starting at 0,0)
solve_knights_tour(8, 0, 0)
