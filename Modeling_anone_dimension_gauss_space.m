% Modeling_an_one_dimension_gauss_space.m
% Profile of dencity probability the space particle

% Constants
sigma = 1
k0 = 5

% space vector
x = -5:.05:5;

% func wave
psi = (1 / (2 * pi * sigma^2)^(1/4)) * exp(-x.^2 / (4 * sigma.^2)) .* exp(i* k0 * x);
P = abs(psi).^2;

printf("Prob dencity is: %d/n", P);
printf("Max prob dencity: %f/n", max(P)) # result: 0.398942