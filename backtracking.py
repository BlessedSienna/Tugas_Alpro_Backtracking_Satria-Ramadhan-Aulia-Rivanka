import time

def is_safe(board, row, col, n):
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Cek diagonal atas di sebelah kiri
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    # Cek diagonal bawah di sebelah kiri
    for i, j in zip(range(row, n, 1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    return True

def print_board(board, n, step_type, row, col):
    print(f"\n--- [LANGKAH] Coba letakkan Ratu di ({row}, {col}) -> Status: {step_type} ---")
    for r in range(n):
        row_str = ""
        for c in range(n):
            if board[r][c] == 1:
                row_str += " Q "
            elif r == row and c == col:
                row_str += " X "  
            else:
                row_str += " . "
        print(row_str)
    time.sleep(0.5)  # Delay agar visualisasi langkah bisa terbaca oleh pengguna

def solve_n_queens_util(board, col, n):
    # Jika semua ratu sudah diletakkan, kembalikan True
    if col >= n:
        return True

    # Cek semua baris untuk kolom saat ini
    for i in range(n):
        if is_safe(board, i, col, n):
            # Letakkan ratu
            board[i][col] = 1
            print_board(board, n, "AMAN / PLACED", i, col)

            # Rekursi untuk menempatkan ratu di kolom berikutnya
            if solve_n_queens_util(board, col + 1, n):
                return True

            # Jika meletakkan ratu di (i, col) tidak membawa ke solusi,
            # lakukan BACKTRACK (angkat kembali ratunya)
            board[i][col] = 0
            print_board(board, n, "BACKTRACK / REMOVED", i, col)
        else:
            # Visualisasi jika posisi tidak aman untuk ditempati
            print_board(board, n, "TIDAK AMAN / BERTABRAKAN", i, col)

    return False

def solve_n_queens(n=4):
    # Inisialisasi papan catur NxN dengan nilai 0
    board = [[0 for _ in range(n)] for _ in range(n)]

    print(f"Memulai Pencarian Solusi untuk {n}-Queens Problem...")
    if not solve_n_queens_util(board, 0, n):
        print("\nSolusi tidak ditemukan!")
        return False

    print("\n=====================================")
    print("SOLUSI AKHIR DITEMUKAN:")
    print("=====================================")
    for row in board:
        print(" ".join(" Q " if cell == 1 else " . " for cell in row))
    return True

# Menjalankan program untuk N=4 (bisa diganti menjadi 8 atau angka lainnya)
if __name__ == "__main__":
    solve_n_queens(n=4)