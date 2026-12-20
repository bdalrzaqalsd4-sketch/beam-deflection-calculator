import math


def validate_inputs(
    length_m: float,
    load_n: float,
    e_pa: float,
    i_m4: float,
) -> None:
    """Validate beam length, load magnitude, modulus of elasticity, and inertia."""
    # Reject non-positive geometric/material parameters and negative loads.
    if length_m <= 0:
        raise ValueError("Beam length L must be positive.")
    if load_n < 0:
        raise ValueError("Point load P must be non-negative.")
    if e_pa <= 0:
        raise ValueError("Modulus of elasticity E must be positive.")
    if i_m4 <= 0:
        raise ValueError("Moment of inertia I must be positive.")


def center_point_load_analysis(
    length_m: float,
    load_n: float,
    e_pa: float,
    i_m4: float,
) -> dict[str, float]:
    """Compute reactions, max bending moment, and max deflection for center point load."""
    validate_inputs(length_m, load_n, e_pa, i_m4)
    # Simply supported beam under center point load: R = P/2, M_max = P*L/4, delta = P*L^3 / (48*E*I).
    r_a = load_n / 2.0
    r_b = load_n / 2.0
    m_max = (load_n * length_m) / 4.0
    delta_max_m = (load_n * (length_m ** 3)) / (48.0 * e_pa * i_m4)
    delta_max_mm = delta_max_m * 1000.0
    return {
        "r_a_n": r_a,
        "r_b_n": r_b,
        "m_max_nm": m_max,
        "delta_max_mm": delta_max_mm,
    }


def uniform_load_analysis(
    length_m: float,
    w_n_per_m: float,
    e_pa: float,
    i_m4: float,
) -> dict[str, float]:
    """Compute reactions, max bending moment, and max deflection for uniform load."""
    # Reuse input validation with total equivalent load w * L for non-negativity check.
    validate_inputs(length_m, w_n_per_m * length_m, e_pa, i_m4)
    # Simply supported beam under UDL: R = w*L/2, M_max = w*L^2/8, delta = 5*w*L^4 / (384*E*I).
    r_a = (w_n_per_m * length_m) / 2.0
    r_b = (w_n_per_m * length_m) / 2.0
    m_max = (w_n_per_m * (length_m ** 2)) / 8.0
    delta_max_m = (5.0 * w_n_per_m * (length_m ** 4)) / (384.0 * e_pa * i_m4)
    delta_max_mm = delta_max_m * 1000.0
    return {
        "r_a_n": r_a,
        "r_b_n": r_b,
        "m_max_nm": m_max,
        "delta_max_mm": delta_max_mm,
    }


def run_verification() -> None:
    """Run verification cases matching README examples and print formatted outputs."""
    # Case 1: Center point load (L=4 m, P=10000 N, E=200e9 Pa, I=1e-5 m^4).
    point_res = center_point_load_analysis(4.0, 10000.0, 200e9, 1e-5)
    assert math.isclose(point_res["r_a_n"], 5000.0, rel_tol=1e-6)
    assert math.isclose(point_res["m_max_nm"], 10000.0, rel_tol=1e-6)
    assert math.isclose(point_res["delta_max_mm"], 6.6666667, rel_tol=1e-5)
    print(
        "Input  -> Case: point | L=4.0 m | P=10000.0 N | E=2.00e+11 Pa | I=1.00e-05 m^4\n"
        f"Output -> R_A = R_B = {point_res['r_a_n']:.2f} N | "
        f"M_max = {point_res['m_max_nm']:.2f} N*m | "
        f"delta_max = {point_res['delta_max_mm']:.4f} mm"
    )

    # Case 2: Uniform distributed load (L=6 m, w=2000 N/m, E=200e9 Pa, I=2e-5 m^4).
    udl_res = uniform_load_analysis(6.0, 2000.0, 200e9, 2e-5)
    assert math.isclose(udl_res["r_a_n"], 6000.0, rel_tol=1e-6)
    assert math.isclose(udl_res["m_max_nm"], 9000.0, rel_tol=1e-6)
    assert math.isclose(udl_res["delta_max_mm"], 10.125, rel_tol=1e-5)
    print(
        "Input  -> Case: udl   | L=6.0 m | w=2000.0 N/m | E=2.00e+11 Pa | I=2.00e-05 m^4\n"
        f"Output -> R_A = R_B = {udl_res['r_a_n']:.2f} N | "
        f"M_max = {udl_res['m_max_nm']:.2f} N*m | "
        f"delta_max = {udl_res['delta_max_mm']:.4f} mm"
    )


if __name__ == "__main__":
    run_verification()
