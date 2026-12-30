function R = t0s_score(tag)
%T0S_SCORE Phase 2, reward check T0-S (plan section 5c), part 2: score the constant gains found by
%   t0s_search.py for reward variant S, exactly as T5 scores a trained controller (T0.4).
%   Score = time-average of scaled P with the gain, divided by the same with the PSS alone, 0-5 s,
%   0.02 s steps, noise off. Each pair of runs goes through THESIS_COMPARE; on one time window the ratio
%   of its two IAE values is the ratio of the time-averages (P is never negative).
%   Starts: the figure's start and the 20 new gate starts (rule A13, seed 2028). The test set is not used.
%   Scored gains: every converged run within 1 % of the best value (near-best rule), and the best run in
%   any case. The clipped LQR gain is scored beside them. Fitted and equal weights; the switching rule
%   uses the same weights as the score.
%   T0-S passes if every near-best gain, with switching, scores at most 0.95 on the figure's start and on
%   at least 16 of the 20 gate starts, with both sets of weights. If the best run did not converge, the
%   result is "not decided".
%   tag: "g950" (discount 0.95, decides) or "g996" (discount 0.996, reported only).
arguments
    tag (1,1) string = "g950"
end
M = p2_load(); here = fileparts(mfilename('fullpath')); S = load(fullfile(here, 'results', "t0s_search_" + tag + ".mat"));
n = 251; t = (0:n-1)' * M.h; X0 = [M.x_fig, S.x_gate']; names = ["figure start", "gate start " + (1:20) + " (seed " + double(S.gate_seed) + ")"];
near = find(logical(S.near_best(:)))'; best = double(S.best); idx = unique([near best], 'stable'); ng = numel(idx) + 1;
sn = strtrim(string(S.start_names)); K = cell(1, ng); label = strings(1, ng);
for g = 1:ng - 1
    K{g} = squeeze(S.K(idx(g), :, :)); label(g) = "constant gain of reward S, discount " + S.gamma + ", search start: " + sn(idx(g));
end
K{ng} = S.K_lqr_clipped; label(ng) = "LQR gain clipped to the A5 limits, with the A6 shift";
weights = ["fitted" "equal"]; sws = ["switching at T = 0.035", "no switching"];
R.tag = tag; R.gamma = S.gamma; R.names = names; R.gain_labels = label; R.run_index = idx; R.weights = weights;
R.score = zeros(ng, 2, 2, 21); R.on_share = zeros(ng, 2, 2, 21); R.u_max = zeros(ng, 21);          % gain x weights x (switching, none) x start
for w = 1:2
    kap = M.kappa.(weights(w));
    for k = 1:21
        [~, ~, Pp] = p2_sim(M, X0(:, k), [], kap, n); rp = p2_record(M, "PSS alone", names(k), X0(:, k), t, Pp, weights(w));
        for g = 1:ng
            for sw = 1:2
                [X, on, Pg] = p2_sim(M, X0(:, k), K{g}, kap, n, sw == 1); lab = label(g) + ", " + sws(sw);
                T = thesis_compare(rp, p2_record(M, lab, names(k), X0(:, k), t, Pg, weights(w)), "scaled P");
                R.score(g, w, sw, k) = T.iae(T.controller == lab) / T.iae(T.controller == "PSS alone"); R.on_share(g, w, sw, k) = mean(on(1:end-1));
                if w == 1 && sw == 1, U = K{g} * X(:, on); R.u_max(g, k) = max([abs(U(:)); 0]); end   % AI control signal while it is on
            end
        end
    end
end
R.F = S.F(idx); R.converged = logical(S.converged(idx)); R.is_near_best = ismember(idx, near); R.refs = S.refs;
R.damping = [S.damping(idx), NaN]; R.damping_zero = S.damping_zero; R.reward_C1 = S.reward_C1(idx); R.reward_D = S.reward_D(idx); R.at_limit = S.at_limit(idx);
R.limit = 0.95; R.gate_pass = reshape(sum(R.score(:, :, 1, 2:21) <= R.limit, 4), ng, 2); R.fig_pass = reshape(R.score(:, :, 1, 1) <= R.limit, ng, 2);
R.gain_pass = all(R.fig_pass, 2)' & all(R.gate_pass >= 16, 2)';
R.best_converged = logical(S.converged(best)); R.finished = logical(S.finished);
if ~R.best_converged || ~R.finished || isempty(near), R.verdict = "NOT DECIDED";
elseif all(R.gain_pass(R.is_near_best)), R.verdict = "PASS"; else, R.verdict = "FAIL"; end
R.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
save(fullfile(here, 'results', "t0s_scores_" + tag + ".mat"), '-struct', 'R');

fprintf('Reward S, discount %g. Score = average scaled P with the gain / with the PSS alone, 0-5 s. Below 1 is better than the PSS. Limit 0.95.\n', S.gamma);
fprintf('Search: best value %.6f | K = 0 %.6f | clipped LQR %.6f | best of 1000 random %.6f | best run converged: %d | T0.2 condition met: %d\n', ...
    S.F(best), S.refs(1), S.refs(2), S.refs(3), R.best_converged, R.finished);
for g = 1:ng
    if g < ng
        fprintf('\nGain from search start "%s" | value %.6f | converged %d | near-best %d | entries at a limit %d of 375 | smallest swing damping ratio %.4f (PSS alone %.4f) | reward C1 %.3f | reward D %.3f\n', ...
            sn(idx(g)), R.F(g), R.converged(g), R.is_near_best(g), R.at_limit(g), R.damping(g), R.damping_zero, R.reward_C1(g), R.reward_D(g));
    else
        fprintf('\nClipped LQR gain (beside them, not judged)\n');
    end
    for w = 1:2
        s = squeeze(R.score(g, w, 1, :)); u = squeeze(R.score(g, w, 2, :));
        fprintf('  %-6s weights, with switching: figure start %.3f | gate starts: %d of 20 at or below 0.95, median %.3f, range %.3f to %.3f | AI on for %.0f %% of steps (median)\n', ...
            weights(w), s(1), R.gate_pass(g, w), median(s(2:end)), min(s(2:end)), max(s(2:end)), 100 * median(R.on_share(g, w, 1, :)));
        fprintf('  %-6s weights, no switching:   figure start %.3f | gate starts: %d of 20 at or below 0.95, median %.3f, range %.3f to %.3f\n', ...
            weights(w), u(1), sum(u(2:end) <= R.limit), median(u(2:end)), min(u(2:end)), max(u(2:end)));
    end
    fprintf('  largest AI control signal while on (fitted weights, 21 starts, model input units): %.4g\n', max(R.u_max(g, :)));
end
fprintf('\nT0-S, discount %g (every near-best gain, with switching, both weights: figure start at most 0.95 and at least 16 of 20 gate starts) -> %s\n', S.gamma, R.verdict);
end
