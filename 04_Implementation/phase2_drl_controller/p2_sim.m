function [X, on, P] = p2_sim(M, x0, K, kappa, n, switching)
%P2_SIM Exact stepping with the gain held for one 0.02 s step (A10), noise off (A12).
%   K = [] is the PSS alone. With switching (A19) the AI gain is on while scaled P is above T = 0.035.
%   P is eq. 19 with weights kappa, divided by its value at the start x0 (A16). X is 75 x n.
arguments
    M struct, x0 (75,1) double, K, kappa (1,3) double, n (1,1) double, switching (1,1) logical = true
end
X = zeros(75, n); X(:, 1) = x0; on = false(1, n); p0 = kappa * p2_terms(M, x0);
if ~isempty(K), Pcl = expm((M.A - M.B * K) * M.h); end
for k = 2:n
    if ~isempty(K), on(k-1) = ~switching || kappa * p2_terms(M, X(:, k-1)) / p0 > M.T; end
    if on(k-1), X(:, k) = Pcl * X(:, k-1); else, X(:, k) = M.Pol * X(:, k-1); end
end
P = kappa * p2_terms(M, X) / p0;
end
