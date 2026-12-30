# Exercise L6.E1 - Compute A * Transpose(B) for two n x m integer matrices using functions

matrix_a = []
matrix_b = []


def read_matrices(n, m):
    """Read matrices A and B of dimensions n x m into global variables."""
    global matrix_a, matrix_b
    matrix_a = []
    matrix_b = []

    print("Enter Matrix A:")
    for _ in range(n):
        row = [int(x) for x in input().split()]
        if len(row) != m:
            raise ValueError("Invalid Matrix")
        matrix_a.append(row)

    print("Enter Matrix B:")
    for _ in range(n):
        row = [int(x) for x in input().split()]
        if len(row) != m:
            raise ValueError("Invalid Matrix")
        matrix_b.append(row)


def transpose_matrix(matrix):
    """Return the transpose of a 2D matrix."""
    rows = len(matrix)
    cols = len(matrix[0])
    return [[matrix[r][c] for r in range(rows)] for c in range(cols)]


def multiply_matrices(mat_a, mat_b):
    """Compute the matrix product mat_a * mat_b."""
    rows_a = len(mat_a)
    cols_a = len(mat_a[0])
    cols_b = len(mat_b[0])

    product = []
    for i in range(rows_a):
        row = []
        for j in range(cols_b):
            total = 0
            for k in range(cols_a):
                total += mat_a[i][k] * mat_b[k][j]
            row.append(total)
        product.append(row)
    return product


def display_matrix(matrix):
    """Print each row of the resultant matrix with single-space separation."""
    print("Matrix A X Transpose(B):")
    for row in matrix:
        print(" ".join(str(val) for val in row))


def main():
    try:
        dim_text = input("Enter the dimension: ").strip()
        parts = dim_text.split(",")
        if len(parts) != 2:
            print("Error")
            return
        n, m = int(parts[0].strip()), int(parts[1].strip())
        if n <= 0 or m <= 0:
            print("Error")
            return

        read_matrices(n, m)
        b_transposed = transpose_matrix(matrix_b)
        result = multiply_matrices(matrix_a, b_transposed)
        display_matrix(result)
    except ValueError as exc:
        if str(exc) == "Invalid Matrix":
            print("Invalid Matrix")
        else:
            print("Error")
    except Exception:
        print("Error")


if __name__ == "__main__":
    main()
