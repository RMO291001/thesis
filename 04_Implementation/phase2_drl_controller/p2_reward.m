function [r, mu] = p2_reward(M, K, form, idx)
%P2_REWARD Reward -J of the gain K. form "C1" or "P" (eq. 10a as printed). idx: open-loop eigenvalues used.
%   Unstable gain (A7): -300. Matching by rule A4 over all 75 eigenvalues. Written separately from the
%   Python version, as the second calculation for test T1(b).
w = eig(M.A - M.B * K); mu = [];
if max(real(w)) > 1e-6, r = -300; return, end
d = abs(M.lam0 - w.');
pairs = matchpairs(d + 1e-6 * d.^2, 1e9);        % A4 with its tie-break: distance + 1e-6 x distance^2
m = zeros(75, 1); m(pairs(:, 1)) = pairs(:, 2);
mu = w(m(idx)); l0 = M.lam0(idx); ab = 10 / sum(imag(l0).^2);
switch string(form)
    case "C1", J = ab * (sum((real(mu) - real(l0)).^2) + sum(imag(mu).^2));
    case "P",  J = ab * (sum(real(mu).^2 - real(l0).^2) + sum(imag(mu).^2));
    case "D"                                    % variant D, plan section 5b (our own, not Paper 2's)
        z = -real(mu) ./ abs(mu); z0 = -real(l0) ./ abs(l0);
        J = 10 / sum((1 - z0).^2) * (sum(max(0, real(mu) - real(l0)).^2) + sum((1 - z).^2));
    otherwise, error('p2:form', 'Unknown reward form.');
end
r = -J;
end
