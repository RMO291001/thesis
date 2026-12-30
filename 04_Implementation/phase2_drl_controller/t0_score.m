function R = t0_score()
%T0_SCORE Phase 2, test T0, part 2: score the best constant gain of each reward form as T5 scores a
%   trained controller (plan section 5a, T0.4 to T0.6). Gains come from t0_search.py.
%   Score = time-average of scaled P with the gain, divided by the same with the PSS alone, 0-5 s,
%   0.02 s steps, noise off. Each pair of runs goes through THESIS_COMPARE; on one time window the ratio
%   of its two IAE values is the ratio of the time-averages (P is never negative).
%   Starts: the figure's start and the 20 gate starts (rule A13, seed 2027). The test set is not used.
%   Each score is computed with the fitted and with the equal weights; the switching rule uses the same
%   weights as the score. T0 passes if the main gain, with switching, scores at most 0.95 on the figure's
%   start and on at least 16 of the 20 gate starts, with both sets of weights.
M = p2_load(); here = fileparts(mfilename('fullpath')); S = load(fullfile(here, 'results', 't0_search.mat'));
n = 251; t = (0:n-1)' * M.h; X0 = [M.x_fig, M.x_gate]; names = ["figure start", "gate start " + (1:20) + " (seed 2027)"];
gains = struct('tag', {"main", "P", "C1all", "lqr"}, ...
    'label', {"best constant gain, reward C1 with swing modes (main setting)", "best constant gain, reward P as printed with swing modes", ...
              "best constant gain, reward C1 with all eigenvalues", "LQR gain clipped to the A5 limits, with the A6 shift"}, ...
    'K', {S.K_main, S.K_P, S.K_C1all, S.K_lqr_clipped});
weights = ["fitted" "equal"]; sws = ["switching at T = 0.035", "no switching"]; R.names = names; R.gain_labels = [gains.label]; R.weights = weights;
R.score = zeros(4, 2, 2, 21); R.on_share = zeros(4, 2, 2, 21); R.pss_mean = zeros(2, 21);    % gain x weights x (switching, none) x start
for w = 1:2
    kap = M.kappa.(weights(w));
    for k = 1:21
        [~, ~, Pp] = p2_sim(M, X0(:, k), [], kap, n); rp = p2_record(M, "PSS alone", names(k), X0(:, k), t, Pp, weights(w));
        for g = 1:4
            for sw = 1:2
                [~, on, Pg] = p2_sim(M, X0(:, k), gains(g).K, kap, n, sw == 1);
                lab = gains(g).label + ", " + sws(sw);
                T = thesis_compare(rp, p2_record(M, lab, names(k), X0(:, k), t, Pg, weights(w)), "scaled P");
                R.score(g, w, sw, k) = T.iae(T.controller == lab) / T.iae(T.controller == "PSS alone");
                R.on_share(g, w, sw, k) = mean(on(1:end-1)); R.pss_mean(w, k) = T.iae(T.controller == "PSS alone") / (t(end) - t(1));
            end
        end
    end
end
R.rewards = [S.r_main S.r_P S.r_C1all]; R.damping = [S.damping_main S.damping_P S.damping_C1all S.damping_lqr_clipped]; R.damping_zero = S.damping_zero;
R.limit = 0.95; R.gate_pass = squeeze(sum(R.score(:, :, 1, 2:21) <= R.limit, 4));         % gain x weights
R.fig_pass = R.score(:, :, 1, 1) <= R.limit;
R.T0 = all(R.fig_pass(1, :)) && all(R.gate_pass(1, :) >= 16);
R.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
save(fullfile(here, 'results', 't0_scores.mat'), '-struct', 'R');

fprintf('Score = average scaled P with the gain / with the PSS alone, 0-5 s. Below 1 is better than the PSS. Limit 0.95.\n');
short = ["best gain, C1 swing (main)", "best gain, P as printed", "best gain, C1 all eigenvalues", "clipped LQR gain"];
for g = 1:4
    fprintf('\n%s | smallest swing damping ratio %.4f (PSS alone %.4f)\n', short(g), R.damping(g), R.damping_zero);
    for w = 1:2
        s = squeeze(R.score(g, w, 1, :)); u = squeeze(R.score(g, w, 2, :));
        fprintf('  %-6s weights, with switching: figure start %.3f | gate starts: %d of 20 at or below 0.95, median %.3f, range %.3f to %.3f | AI on for %.0f %% of steps (median)\n', ...
            weights(w), s(1), R.gate_pass(g, w), median(s(2:end)), min(s(2:end)), max(s(2:end)), 100 * median(R.on_share(g, w, 1, :)));
        fprintf('  %-6s weights, no switching:   figure start %.3f | gate starts: %d of 20 at or below 0.95, median %.3f, range %.3f to %.3f\n', ...
            weights(w), u(1), sum(u(2:end) <= R.limit), median(u(2:end)), min(u(2:end)), max(u(2:end)));
    end
end
fprintf('\nT0 (main gain, with switching, both weights: figure start at most 0.95 and at least 16 of 20 gate starts) -> %s\n', pf(R.T0));
end

function s = pf(b)
if b, s = 'PASS'; else, s = 'FAIL'; end
end
