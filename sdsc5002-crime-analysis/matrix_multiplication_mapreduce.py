"""
Map-Reduce Matrix Multiplication Implementation Example
Compute C = AB, where A ∈ ℝᴹˣᴷ, B ∈ ℝᴷˣᴺ
"""

from collections import defaultdict
from typing import List, Tuple, Any


def map_phase(input_data: List[Tuple[Any, Tuple[str, int, int, float]]], 
              M: int, K: int, N: int) -> List[Tuple[Tuple[int, int], Tuple[str, int, float]]]:
    """
    Map Phase: Transform input data into intermediate key-value pairs
    
    Args:
        input_data: Input data list, format: (null, (matrix_type, i, j, value))
        M: Number of rows in matrix A
        K: Number of columns in matrix A (also number of rows in matrix B)
        N: Number of columns in matrix B
    
    Returns:
        Intermediate key-value pairs list, format: ((i, j), (matrix_type, k, value))
    """
    intermediate = []
    
    for key, value in input_data:
        matrix_type, row, col, val = value
        
        if matrix_type == 'A':
            # Element of A: A_ik, needs to multiply with all elements in row k of B
            i = row
            k = col
            A_ik = val
            
            # For each j, output ((i, j), ('A', k, A_ik))
            for j in range(1, N + 1):
                intermediate.append(((i, j), ('A', k, A_ik)))
        
        elif matrix_type == 'B':
            # Element of B: B_kj, needs to multiply with all elements in column j of A
            k = row
            j = col
            B_kj = val
            
            # For each i, output ((i, j), ('B', k, B_kj))
            for i in range(1, M + 1):
                intermediate.append(((i, j), ('B', k, B_kj)))
    
    return intermediate


def reduce_phase(intermediate: List[Tuple[Tuple[int, int], Tuple[str, int, float]]], 
                 K: int) -> List[Tuple[Any, Tuple[str, int, int, float]]]:
    """
    Reduce Phase: Compute C_ij for each key (i, j)
    
    Args:
        intermediate: Output from Map phase
        K: Number of columns in matrix A (also number of rows in matrix B)
    
    Returns:
        Final result list, format: (null, ('C', i, j, C_ij))
    """
    # Group by key
    grouped = defaultdict(list)
    for key, value in intermediate:
        grouped[key].append(value)
    
    # Compute C_ij for each key
    results = []
    for (i, j), values in sorted(grouped.items()):
        # Store values of A and B separately
        A_dict = {}  # key: k, value: A_ik
        B_dict = {}  # key: k, value: B_kj
        
        # Process all values
        for value in values:
            matrix_type, k, val = value
            if matrix_type == 'A':
                A_dict[k] = val
            elif matrix_type == 'B':
                B_dict[k] = val
        
        # Compute C_ij = Σ(k=1 to K) A_ik × B_kj
        C_ij = 0.0
        for k in range(1, K + 1):
            if k in A_dict and k in B_dict:
                C_ij += A_dict[k] * B_dict[k]
        
        # Output result
        results.append((None, ('C', i, j, C_ij)))
    
    return results


def map_reduce_matrix_multiplication(A: List[List[float]], B: List[List[float]]) -> List[List[float]]:
    """
    Complete Map-Reduce matrix multiplication implementation
    
    Args:
        A: M×K matrix
        B: K×N matrix
    
    Returns:
        C: M×N matrix, where C = AB
    """
    M = len(A)
    K = len(A[0])
    N = len(B[0])
    
    # Prepare input data
    input_data = []
    
    # Add elements of matrix A
    for i in range(M):
        for k in range(K):
            input_data.append((None, ('A', i + 1, k + 1, A[i][k])))
    
    # Add elements of matrix B
    for k in range(K):
        for j in range(N):
            input_data.append((None, ('B', k + 1, j + 1, B[k][j])))
    
    # Map phase
    intermediate = map_phase(input_data, M, K, N)
    
    # Reduce phase
    results = reduce_phase(intermediate, K)
    
    # Build result matrix
    C = [[0.0 for _ in range(N)] for _ in range(M)]
    for key, value in results:
        matrix_type, i, j, val = value
        C[i - 1][j - 1] = val
    
    return C


def print_matrix(matrix: List[List[float]], name: str):
    """Print matrix"""
    print(f"\n{name}:")
    for row in matrix:
        print([round(x, 2) for x in row])


# Example test
if __name__ == "__main__":
    # Example 1: 2×2 matrices
    print("=" * 50)
    print("Example 1: 2×2 Matrix Multiplication")
    print("=" * 50)
    
    A = [[1, 2],
         [3, 4]]
    
    B = [[5, 6],
         [7, 8]]
    
    print_matrix(A, "Matrix A")
    print_matrix(B, "Matrix B")
    
    C = map_reduce_matrix_multiplication(A, B)
    print_matrix(C, "Result Matrix C (using Map-Reduce)")
    
    # Verification: using standard matrix multiplication
    C_expected = [[0, 0], [0, 0]]
    for i in range(2):
        for j in range(2):
            C_expected[i][j] = sum(A[i][k] * B[k][j] for k in range(2))
    print_matrix(C_expected, "Result Matrix C (standard method verification)")
    
    # Example 2: 3×2 and 2×3 matrices
    print("\n" + "=" * 50)
    print("Example 2: 3×2 and 2×3 Matrix Multiplication")
    print("=" * 50)
    
    A2 = [[1, 2],
          [3, 4],
          [5, 6]]
    
    B2 = [[1, 2, 3],
          [4, 5, 6]]
    
    print_matrix(A2, "Matrix A")
    print_matrix(B2, "Matrix B")
    
    C2 = map_reduce_matrix_multiplication(A2, B2)
    print_matrix(C2, "Result Matrix C (using Map-Reduce)")
    
    # Verification
    C2_expected = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(3):
        for j in range(3):
            C2_expected[i][j] = sum(A2[i][k] * B2[k][j] for k in range(2))
    print_matrix(C2_expected, "Result Matrix C (standard method verification)")

