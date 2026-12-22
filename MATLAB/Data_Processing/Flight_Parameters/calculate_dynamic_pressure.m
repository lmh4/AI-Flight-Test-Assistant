function q = calculate_dynamic_pressure(rho, V)
% Calculate aircraft dynamic pressure
%
% Inputs:
%   rho - Air density (kg/m^3)
%   V   - True airspeed (m/s)
%
% Output:
%   q   - Dynamic pressure (Pa)

if rho < 0
    error('Density cannot be negative.');
end

if V < 0
    error('Velocity cannot be negative.');
end

q = 0.5 * rho * V^2;
end