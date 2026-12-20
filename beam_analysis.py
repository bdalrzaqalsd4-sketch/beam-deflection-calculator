import math


def validate_inputs(length_m: float, load_n: float, e_pa: float, i_m4: float) -> None:
    if length_m <= 0:
        raise ValueError("Beam length L must be positive.")
    if load_n < 0:
        raise ValueError("Point load P must be non-negative.")
    if e_pa <= 0:
        raise ValueError("Modulus of elasticity E must be positive.")
    if i_m4 <= 0:
        raise ValueError("Moment of inertia I must be positive.")


def center_point_load_analysis(length_m: float, load_n: float, e_pa: float, i_m4: float) -> dict:
    validate_inputs(length_m, load_n, e_pa, i_m4)
    r_a = load_n / 2.0
    r_b = load_n / 2.0
    max_moment_nm = (load_n * length_m) / 4.0
    max_deflection_m = (load_n * (length_m ** 3)) / (48.0 * e_pa * i_m4)
    return {
        "reaction_a_n": r_a,
        "reaction_b_n": r_b,
        "max_moment_nm": max_moment_nm,
        "max_deflection_m": max_deflection_m,
    }


def uniform_load_analysis(length_m: float, w_n_per_m: float, e_pa: float, i_m4: float) -> dict:
    if length_m <= 0:
        raise ValueError("Beam length L must be positive.")
    if w_n_per_m < 0:
        raise ValueError("Distributed load w must be non-negative.")
    if e_pa <= 0 or i_m4 <= 0:
        raise ValueError("E and I must be positive.")
    total_load = w_n_per_m * length_m
    r_a = total_load / 2.0
    r_b = total_load / 2.0
    max_moment_nm = (w_n_per_m * (length_m ** 2)) / 8.0
    max_deflection_m = (5.0 * w_n_per_m * (length_m ** 4)) / (384.0 * e_pa * i_m4)
    return {
        "reaction_a_n": r_a,
        "reaction_b_n": r_b,
        "max_moment_nm": max_moment_nm,
        "max_deflection_m": max_deflection_m,
    }


def run_verification_cases() -> None:
    case_1 = center_point_load_analysis(length_m=4.0, load_n=10000.0, e_pa=200e9, i_m4=1e-5)
    assert math.isclose(case_1["reaction_a_n"], 5000.0, rel_tol=1e-6)
    assert math.isclose(case_1["max_moment_nm"], 10000.0, rel_tol=1e-6)
    assert math.isclose(case_1["max_deflection_m"], 10000 * 64 / (48 * 200e9 * 1e-5), rel_tol=1e-6)

    case_2 = uniform_load_analysis(length_m=6.0, w_n_per_m=2000.0, e_pa=200e9, i_m4=2e-5)
    assert math.isclose(case_2["reaction_a_n"], 6000.0, rel_tol=1e-6)
    assert math.isclose(case_2["max_moment_nm"], 9000.0, rel_tol=1e-6)


if __name__ == "__main__":
    run_verification_cases()
    res = center_point_load_analysis(length_m=4.0, load_n=10000.0, e_pa=200e9, i_m4=1e-5)
    print(f"R_A = R_B = {res['reaction_a_n']:.2f} N")
    print(f"M_max = {res['max_moment_nm']:.2f} N*m")
    print(f"delta_max = {res['max_deflection_m']*1000:.4f} mm")
