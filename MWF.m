% MWF.m
% one-sphere quantum potential

% Variables
n_sym = 3.0;
L_sym = 1.0;
x = linspace(0, L_sym, 100); # points array

% Formulas
psi = (sqrt(2) / L_sym) .* sin((n_sym .* pi .* x) ./ L_sym); # wave function
P = psi.^2;

disp(P(1:10));