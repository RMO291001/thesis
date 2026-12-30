function R = t0_score_D()
%T0_SCORE_D Phase 2, test T0 for variant D (plan section 5b): the best constant gain of the damping-based
%   reward, scored exactly as in T0_SCORE: same figure start and gate starts (seed 2027), 0-5 s, 0.02 s
%   steps, noise off, fitted and equal weights, with and without switching, each pair of runs through
%   THESIS_COMPARE. Passes if, with switching and both sets of weights, the score is at most 0.95 on the
%   figure's start and on at least 16 of the 20 gate starts. The clipped LQR gain is scored beside it.
M = p2_load(); here = fileparts(mfilename('fullpath')); S = load(fullfile(here, 'results', 't0_search_D.mat'));
n = 251; t = (0:n-1)' * M.h; X0 = [M.x_fig, M.x_gate]; names = ["figure start", "gate start " + (1:20) + " (seed 2027)"];
gains = struct('label', {"best constant gain, reward variant D with swing modes", "LQR gain clipped to the A5 limits, with the A6 shift"}, 'K', {S.K_D, S.K_lqr_clipped});
weights = ["fitted" "equal"]; sws = ["switching at T = 0.035", "no switching"]; R.names = names; R.gain_labels = [gains.label]; R.weights = weights;
R.score = zeros(2, 2, 2, 21); R.on_share = zeros(2, 2, 2, 21);                                % gain x weights x (switching, none) x start
for w = 1:2
    kap = M.kappa.(weights(w));
    for k = 1:21
        [~, ~, Pp] = p2_sim(M, X0(:, k), [], kap, n); rp = p2_record(M, "PSS alone", names(k), X0(:, k), t, Pp, weights(w));
        for g = 1:2
            for sw = 1:2
                [~, on, Pg] = p2_sim(M, X0(:, k), gains(g).K, kap, n, sw == 1); lab = gains(g).label + ", " + sws(sw);
                T = thesis_compare(rp, p2_record(M, lab, names(k), X0(:, k), t, Pg, weights(w)), "scaled P");
                R.score(g, w, sw, k) = T.iae(T.controller == lab) / T.iae(T.controller == "PSS alone"); R.on_share(g, w, sw, k) = mean(on(1:end-1));
            end
        end
    end
end
R.reward_D = S.r_D; R.reward_refs = S.refs_D; R.damping = [S.damping_D S.damping_lqr_clipped]; R.damping_zero = S.damping_zero;
R.limit = 0.95; R.gate_pass = squeeze(sum(R.score(:, :, 1, 2:21) <= R.limit, 4)); R.fig_pass = R.score(:, :, 1, 1) <= R.limit;
R.T0 = all(R.fig_pass(1, :)) && all(R.gate_pass(1, :) >= 16);
R.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
save(fullfile(here, 'results', 't0_scores_D.mat'), '-struct', 'R');
fprintf('Score = average scaled P with the gain / with the PSS alone, 0-5 s. Below 1 is better than the PSS. Limit 0.95.\n');
short = ["best gain, variant D", "clipped LQR gain"];
for g = 1:2
    fprintf('\n%s | smallest swing damping ratio %.4f (PSS alone %.4f)\n', short(g), R.damping(g), R.damping_zero);
    for w = 1:2
        s = squeeze(R.score(g, w, 1, :)); u = squeeze(R.score(g, w, 2, :));
        fprintf('  %-6s weights, with switching: figure start %.3f | gate starts: %d of 20 at or below 0.95, median %.3f, range %.3f to %.3f | AI on for %.0f %% of steps (median)\n', ...
            weights(w), s(1), R.gate_pass(g, w), median(s(2:end)), min(s(2:end)), max(s(2:end)), 100 * median(R.on_share(g, w, 1, :)));
        fprintf('  %-6s weights, no switching:   figure start %.3f | gate starts: %d of 20 at or below 0.95, median %.3f, range %.3f to %.3f\n', ...
            weights(w), u(1), sum(u(2:end) <= R.limit), median(u(2:end)), min(u(2:end)), max(u(2:end)));
    end
end
fprintf('\nT0 for variant D (with switching, both weights: figure start at most 0.95 and at least 16 of 20 gate starts) -> %s\n', pf(R.T0));
end

function s = pf(b)
if b, s = 'PASS'; else, s = 'FAIL'; end
end
