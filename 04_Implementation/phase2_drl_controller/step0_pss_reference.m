function R = step0_pss_reference()
%STEP0_PSS_REFERENCE Step 0: the PSS alone on the 21 test starts, 0-10 s. For each of the nine angle
%   differences to generator 10 (bus 39): its value at 10 s as a percentage of its peak. These are the
%   references for test T4. No AI control is involved. Angles in electrical radians.
M = p2_load(); here = fileparts(mfilename('fullpath')); n = 501; t = (0:n-1)' * M.h;
X0 = [M.x_fig, M.x_test]; names = ["figure", "test " + (1:20)];
R.pct = zeros(21, 9); R.peak_rad = zeros(21, 9); R.end_rad = zeros(21, 9);
for k = 1:21
    X = p2_sim(M, X0(:, k), [], [1 0 0], n); a = X(M.ANGLE(1:9), :) - X(M.ANGLE(10), :);
    for g = 1:9
        m = thesis_metrics(t, a(g, :)', "rad"); R.peak_rad(k, g) = m.peak; R.end_rad(k, g) = abs(a(g, end));
        R.pct(k, g) = 100 * abs(a(g, end)) / m.peak;
    end
end
R.start = names; R.buses = 30:38; R.t_end = 10; R.limit_pct = 5; R.x0 = X0; R.over = sum(R.pct > 5, 2)';
R.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
save(fullfile(here, 'results', 'step0_pss_reference.mat'), '-struct', 'R');
fprintf('PSS alone, 21 test starts: angle difference to bus 39 at 10 s, as %% of its peak (electrical rad)\n');
fprintf('%-9s  worst %%  bus  | angle differences above 5 %%\n', 'start');
for k = 1:21
    [w, g] = max(R.pct(k, :)); fprintf('%-9s  %6.2f   %d   | %d\n', names(k), w, R.buses(g), R.over(k));
end
fprintf('starts with at least one angle difference above 5 %%: %d of 21 | largest value %.2f %%\n', sum(R.over > 0), max(R.pct(:)));
end
