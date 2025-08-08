# Tic Tac Toe Game in Python 3 version 1.0
def create_board():
    # Создаём игровое поле как список из 9 элементов, изначально пустых
    return [' ' for _ in range(9)]

def print_board(board):
    # Выводим поле в виде 3х3 сетки
    print()
    for i in range(3):
        row = board[i*3:(i+1)*3]
        print('|'.join(row))
        if i < 2:
            print('-' * 5)
    print()

def player_move(board, player_symbol):
    while True:
        move = input(f"Игрок {player_symbol}, введите номер клетки (1-9): ")
        if not move.isdigit():
            print("Пожалуйста, введите число от 1 до 9.")
            continue
        move = int(move)
        if move < 1 or move > 9:
            print("Номер клетки должен быть от 1 до 9.")
            continue
        if board[move - 1] != ' ':
            print("Эта клетка уже занята, выберите другую.")
            continue
        board[move - 1] = player_symbol
        break

# Проверяем победителя
def check_winner(board, player_symbol):
    win_conditions = [
        [0, 1, 2],  # первая строка
        [3, 4, 5],  # вторая строка
        [6, 7, 8],  # третья строка
        [0, 3, 6],  # первый столбец
        [1, 4, 7],  # второй столбец
        [2, 5, 8],  # третий столбец
        [0, 4, 8],  # диагональ слева направо
        [2, 4, 6],  # диагональ справа налево
    ]
    for condition in win_conditions:
        if all(board[i] == player_symbol for i in condition):
            return True
    return False

# Проверяем ничью
def check_draw(board):
    return all(cell != ' ' for cell in board)

# Главная функция
def main():
    board = create_board()
    current_player = 'X'
    while True:
        print_board(board)
        player_move(board, current_player)
        
        if check_winner(board, current_player):
            print_board(board)
            print(f"Поздравляем! Игрок {current_player} выиграл!")
            break
        
        if check_draw(board):
            print_board(board)
            print("Ничья!")
            break
        
        # Меняем игрока
        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    main()
