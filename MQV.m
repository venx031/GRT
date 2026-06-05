% MQV.m
% Modeling quantum vibration

% Constants. Initialisation
h = 1
hbar = h / (2 * pi)
m = 1
L = 1
x = linspace(0, L, 100)
n1 = 1
n2 = 2
t = 0;

% Basis calculation
E1 = (n1.^2 * pi.^2 * hbar.^2) / (2 * m * L.^2);
E2 = (n2.^2 * pi.^2 * hbar.^2) / (2 * m * L.^2);
t1 = pi / (hbar * (E2 - E1));

phi1 = sqrt(2 / L) .* sin(1 * pi * x / L);
phi2 = sqrt(2 / L) .* sin(2 * pi * x / L);

phi_t1 = 1 / sqrt(2) * phi1 * exp(-i * E1 * t1 / hbar) + 1 / sqrt(2) * phi2 * exp(-i * E2 * t1 / hbar);
phi_t0 = 1 / sqrt(2) * phi1 * exp(-i * E1 * t / hbar) + 1 / sqrt(2) * phi2 * exp(-i * E2 * t / hbar);

% Probe dencity
P1 = abs(phi_t0).^2;
P2 = abs(phi_t1).^2;
tr1 = trapz(x, P1);
tr2 = trapz(x, P2);

printf("Probe dencity: %.1f\n", tr1); # solve: Probe dencity: 1.0
printf("Probe dencity: %.1f\n", tr2); # solve: Probe dencity: 1.0