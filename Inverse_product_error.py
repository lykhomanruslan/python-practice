import numpy as np

def make_A(eps, dtype=np.float64):
    return np.array([
        [11, 10, 14],
        [12, 11 + 1/922 - eps, -13],
        [14, 13, -66]
    ], dtype=dtype)

def run(dtype=np.float64, eps_list=(1e-4, 1e-6, 1e-9, 1e-12, 1e-15, 1e-18)):
    print("dtype:", dtype)
    for eps in eps_list:
        A = make_A(eps, dtype=dtype)
        invA = np.linalg.inv(A)
        P = A @ invA
        err = P - np.eye(3, dtype=dtype)

        # condition number (computed in float64 for a stable estimate)
        cond2 = np.linalg.cond(A.astype(np.float64))
        max_err = np.max(np.abs(err.astype(np.float64)))

        print(f"\neps = {eps:.0e}")
        print(f"cond2(A) ≈ {cond2:.3e}")
        print(f"max|A@invA - I| ≈ {max_err:.3e}")

        print("A^{-1} =\n", invA)
        print("A @ A^{-1} =\n", P)

# Run both:
run(np.float64)
run(np.float32)
