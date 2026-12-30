function S = p2_terms(M, X)
%P2_TERMS The three sums of Paper 2's eq. 19 (rule A16), one column per time. Speeds rad/s, angles rad.
%   Row 1: sum over all pairs i, j of the ten generators of (w_i - w_j)^2. Row 2: sum of w_i^2 over
%   generators 1-9. Row 3: sum of (angle_i - angle_10)^2 over generators 1-9.
w = X(M.SPEED, :); th = X(M.ANGLE(1:9), :) - X(M.ANGLE(10), :); s1 = zeros(1, size(X, 2));
for i = 1:10, for j = 1:10, s1 = s1 + (w(i, :) - w(j, :)).^2; end, end
S = [s1; sum(w(1:9, :).^2, 1); sum(th.^2, 1)];
end
