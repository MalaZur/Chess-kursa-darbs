import chess

# читаем FEN'ы построчно из файла
with open("fens.txt", "r", encoding="utf-8") as f:
    fens_list = [line.strip() for line in f if line.strip()]

for i, fen in enumerate(fens_list, 1):
    try:
        b = chess.Board(fen)
        _ = list(b.legal_moves)  # проверка: есть хотя бы один легальный ход
        print(i, "OK")
    except Exception as e:
        print(i, "BAD:", e, "|", fen)