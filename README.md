<div align="center">
  <img src="icon.ico" alt="MatrixSolver icon" width="140" />

  # MatrixSolver

  **Learn linear algebra, one matrix operation at a time.**

  A menu-driven Python terminal application for matrix calculations, Gaussian elimination, Gauss-Jordan reduction and solving linear systems — with intermediate steps and built-in explanations.

  [![Python 3](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![Pure Python](https://img.shields.io/badge/Dependencies-Zero-238636?style=for-the-badge)](#quick-start)
  [![Terminal application](https://img.shields.io/badge/Interface-CLI-475569?style=for-the-badge&logo=gnubash&logoColor=white)](#main-menu)

  [![Windows and Linux](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-2563EB?style=for-the-badge)](#download)
  [![Release v1.0.0](https://img.shields.io/badge/Release-v1.0.0-7C3AED?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Ezzyky/MatrixSolver/releases)
  [![MIT License](https://img.shields.io/badge/License-MIT-238636?style=for-the-badge)](LICENSE)

  [Download](#download) · [Features](#features) · [Quick start](#quick-start) · [Example](#worked-example) · [Roadmap](#roadmap)

</div>

---

## About

MatrixSolver is an educational linear algebra project written in pure Python. It is designed for students who want to understand how matrix calculations work rather than simply obtain an answer.

Choose an operation from the French-language terminal menu, enter the dimensions and coefficients of your matrix, and follow the calculation. The program accepts integer and real coefficients (stored as floats) and implements its algorithms without NumPy, SymPy or other third-party libraries.

## Features

| Category | Supported operations |
| --- | --- |
| Matrix arithmetic | Addition, subtraction, matrix multiplication, scalar multiplication |
| Transformations | Transpose, non-negative integer powers (including the identity for power zero) |
| Reduction | Gaussian elimination (row echelon form), Gauss-Jordan elimination (reduced row echelon form) |
| Linear systems | Solve Ax = b for a unique solution; detect inconsistent and infinitely-many-solution systems |
| Matrix analysis | Rank, determinant, trace, inverse using the adjugate method |
| Properties | Invertibility, symmetry and diagonal checks |
| Determinant identities | det(Aᵀ), det(AB), det(kA), det(A⁻¹) |

### Learning and productivity

- Follow intermediate calculations for supported operations, including pivot row swaps and row elimination.
- Access built-in explanations, mathematical formulas and worked examples from the result submenu.
- Review recorded operations in the current session's history.
- Save supported results to a dated UTF-8 text report (`DD-MM-YYYY.txt`).
- Receive French-language input validation messages for invalid dimensions and incompatible operations.

## Download

Standalone executables are available on the [GitHub Releases page](https://github.com/Ezzyky/MatrixSolver/releases).

| Platform | Download |
| --- | --- |
| Windows | [MatrixSolver.exe](https://github.com/Ezzyky/MatrixSolver/releases/download/v1.0.0/MatrixSolver.exe) |
| Linux | [MatrixSolver](https://github.com/Ezzyky/MatrixSolver/releases/download/V1.0.0.0/MatrixSolver) |

On Windows, open the downloaded executable. On Linux, open a terminal in the download directory and run:

```bash
chmod +x MatrixSolver
./MatrixSolver
```

The packaged releases may differ from the current source code on `main`. To use the latest implementation, run the Python source below.

## Quick start

### Run from source

Requirements: Python 3, Git (or download the repository as a ZIP), and a terminal that supports Unicode matrix symbols.

```bash
git clone https://github.com/Ezzyky/MatrixSolver.git
cd MatrixSolver
python main.py
```

On Linux, use `python3 main.py` if `python` is not available. No `pip install` step is required.

### Main menu

```text
 MATRIX OPERATIONS                 REDUCTION & SOLVING
 [1] Addition                     [7] Gaussian elimination
 [2] Subtraction                  [8] Gauss-Jordan elimination
 [3] Matrix multiplication        [9] Solve a linear system
 [4] Scalar multiplication        [10] Rank
 [5] Transpose
 [6] Matrix power

 PROPERTIES & ANALYSIS             TOOLS
 [11] Determinant                  [17] History
 [12] Invertibility                [18] Information
 [13] Symmetry                     [19] Home
 [14] Diagonal check
 [15] Trace                        [0] Exit
 [16] Inverse
```

The menu above is an English translation of the application's French interface.

Select a numbered operation, enter the requested matrix dimensions and coefficients, then review the result. Where available, the result submenu lets you save the calculation, view history, read an explanation or return to the main menu.

## Worked example

Solve this linear system using option **9**:

```text
2x + y = 5
 x - y = 1
```

Enter a 2 × 2 coefficient matrix A and the constants vector b:

```text
A = [ 2   1 ]     b = [ 5 ]
    [ 1  -1 ]         [ 1 ]
```

Gauss-Jordan elimination reduces the augmented matrix to:

```text
[ 1  0 | 2 ]
[ 0  1 | 1 ]
```

Expected solution:

```text
x1 = 2.000
x2 = 1.000
```

This is a mathematical illustration of the solver's workflow, not a captured terminal transcript.

## Project structure

```text
MatrixSolver/
├── main.py              # Main application and menu routing
├── operations.py        # Arithmetic, transpose and matrix powers
├── gauss.py             # Gaussian elimination, Gauss-Jordan, rank and Ax = b
├── analyse.py           # Determinant, inverse, trace and diagonal checks
├── matrice_io.py        # Matrix input, validation and display
├── menu_txtes.py        # French menus and educational explanations
├── utils.py             # History, report export and interface utilities
├── tests/
│   └── test_gauss.py    # Rank regression tests
├── icon.ico             # Application icon
├── LICENSE
└── README.md
```

## Testing

The repository includes standard-library `unittest` tests for rank computation, covering missing pivot columns, row swaps, zero matrices and single-row matrices.

From the repository root:

```bash
python -m unittest discover -s tests -v
```

## Current limitations

- Calculations use floating-point arithmetic and exact zero comparisons in several algorithms; nearly singular matrices or rounding errors can affect results.
- The linear-system solver reports infinitely many solutions but does not construct a parametric solution.
- Negative matrix powers are not supported. The current cofactor-based inverse implementation also needs special handling for 1 × 1 matrices.
- Determinants of larger matrices use recursive cofactor expansion, which is intended for learning rather than high-performance numerical computing.
- Some terminal-clearing behavior is Windows-specific, and session history is not a persistent audit log.

## Roadmap

- [x] Basic matrix operations and transformations
- [x] Gaussian elimination and rank
- [x] Gauss-Jordan elimination
- [x] Linear-system solving
- [x] Determinant, inverse and matrix property checks
- [x] Educational explanations and text report export
- [ ] Eigenvalues and eigenvectors
- [ ] Kernel and image (Ker(A), Im(A))
- [ ] LU decomposition
- [ ] Singular value decomposition (SVD)

## Contributing

Suggestions, bug reports and pull requests are welcome. For a mathematical bug, include the input matrix, the selected operation, the expected result and the actual result.

## Author & license

Developed by **[Abdellah Ezzyky](https://github.com/Ezzyky)** as an educational linear algebra project.

Released under the [MIT License](LICENSE).

---

<div align="center">
  If MatrixSolver helps you learn linear algebra, consider giving the repository a star.
</div>
