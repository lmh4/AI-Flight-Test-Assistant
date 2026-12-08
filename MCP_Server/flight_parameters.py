def calculate_dynamic_pressure(density_kg_m3: float, velocity_m_s: float) -> float:
    """
    Calculate aircraft dynamic pressure

    Args: air density, kg/m^3
            air velocity, m/s
    Returns: dynamic pressure, Pascals, Pa
    Raises: Checks input for negative values
    """
    if density_kg_m3 < 0:
        raise ValueError("Density cannot be negative")
    if velocity_m_s < 0:
        raise ValueError("Velocity cannot be negative.")
    q = 0.5*density_kg_m3*velocity_m_s**2
    return q