from mcp.server import MCPServer
from flight_parameters import calculate_dynamic_pressure, calculate_Mach

mcp = MCPServer("AI Flight Test Assistant")

@mcp.tool()
def calculate_dynamic_pressure_tool(density_kg_m3: float, velocity_m_s: float) -> float:
    """
    Calculate aircraft dynamic pressure.

    Args:
        density_kg_m3: Air density in kg/m^3.
        velocity_m_s: Air velocity in m/s.
    """
    return calculate_dynamic_pressure(density_kg_m3, velocity_m_s)

@mcp.tool()
def calculate_mach_tool(velocity_m_s: float, a_m_s: float) -> float:
    """
    Calculate Mach number.

    Args:
        velocity_m_s: true velocity in m/s.
        a_m_s: speed of sound in m/s.
    """
    return calculate_Mach(velocity_m_s, a_m_s)

if __name__ == "__main__":
    mcp.run()