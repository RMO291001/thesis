function K = p2_gain(M, a)
%P2_GAIN Actor output a (5 x 75, each in [-1, 1]) to the gain K: rule A5 (scale per state), then A6 (angle shift).
K = reshape(a, 5, 75) .* M.s;
K(:, M.ANGLE) = K(:, M.ANGLE) - mean(K(:, M.ANGLE), 2);
end
