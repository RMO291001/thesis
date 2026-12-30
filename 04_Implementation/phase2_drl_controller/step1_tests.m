function R = step1_tests()
%STEP1_TESTS Phase 2, step 1: tests T1 (environment is correct) and T2 (energy measure is usable), with
%   the pass criteria of 06_Documenttaion/phase2_plan.md. T1(c) is done in step1_vectors.py; its verdict is read here.
%   Also tests whether THESIS_COMPARE accepts records of linear-model runs. Angles in electrical radians.
M = p2_load(); here = fileparts(mfilename('fullpath')); root = fileparts(fileparts(here));
V = load(fullfile(here, 'results', 'step1_vectors.mat'));
P1 = load(fullfile(root, '04_Implementation', 'phase1_pss_baseline', 'results', 'phase1_results.mat'), 'runs');

% T1(a): K = 0, no noise, against the Phase 1 run (PSS as published), 0-20 s
n = 1001; X = p2_sim(M, M.x_fig, zeros(5, 75), [1 0 0], n, false);
f = X(M.SPEED, :) / (2 * pi); a = X(M.ANGLE(1:9), :) - X(M.ANGLE(10), :); r1 = P1.runs(1);
R.T1a_matlab_pct = 100 * max(max(abs(f - r1.f), [], 'all') / max(abs(r1.f), [], 'all'), max(abs(a - r1.a), [], 'all') / max(abs(r1.a), [], 'all'));
fp = V.Xa(M.SPEED, :) / (2 * pi); ap = V.Xa(M.ANGLE(1:9), :) - V.Xa(M.ANGLE(10), :);
R.T1a_python_pct = 100 * max(max(abs(fp - r1.f), [], 'all') / max(abs(r1.f), [], 'all'), max(abs(ap - r1.a), [], 'all') / max(abs(r1.a), [], 'all'));
R.T1a = R.T1a_matlab_pct <= 1e-4 && R.T1a_python_pct <= 1e-4;
fprintf('T1(a) K = 0 against the Phase 1 run: MATLAB %.2e %%, Python environment %.2e %% of the peak (limit 1e-4 %%) -> %s\n', R.T1a_matlab_pct, R.T1a_python_pct, pf(R.T1a));

% T1(b): reward by a second calculation (this file's MATLAB code) against the Python code
G = {zeros(5, 75), V.K_lqr005, V.K_rand}; forms = ["C1" "C1" "P" "P"]; sets = {M.swing, M.all, M.swing, M.all}; R.rewards = zeros(3, 4);
for g = 1:3, for c = 1:4, R.rewards(g, c) = p2_reward(M, G{g}, forms(c), sets{c}); end, end
R.T1b_diff = max(abs(R.rewards - V.rewards), [], 'all'); R.T1b = R.T1b_diff <= 1e-6 && all(abs(R.rewards(1, :) + 10) < 1e-9);
fprintf('T1(b) rewards for K = 0, 0.05 x LQR and a random gain, 4 settings each: largest MATLAB-Python difference %.2e (limit 1e-6); K = 0 gives -10 -> %s\n', R.T1b_diff, pf(R.T1b));
fprintf('      MATLAB rewards, C1 swing | C1 all | P swing | P all:\n'); fprintf('      %10.4f %10.4f %10.4f %10.4f\n', R.rewards');
fprintf('      gain from action: largest MATLAB-Python difference %.2e\n', max(abs(p2_gain(M, V.a_rand) - V.K_rand), [], 'all'));

% T1(c): from Python; here the same two gains are checked with the MATLAB reward code
R.T1c = logical(V.t1c_pass) && p2_reward(M, V.K_bad, "C1", M.swing) == -300 && p2_reward(M, M.Klqr, "C1", M.swing) > -300;
fprintf('T1(c) destabilising gain flagged, LQR gain not, A7 equals the second check on 200 random gains (Python), same two gains in MATLAB -> %s\n', pf(R.T1c));

% T1(d): one step with a random action
x2 = expm((M.A - M.B * p2_gain(M, V.a_rand)) * M.h) * V.x1(:);
R.T1d_pct = 100 * max(abs(x2 - V.x2(:))) / max(abs(V.x2(:))); R.T1d = R.T1d_pct <= 1e-4;
fprintf('T1(d) one step, MATLAB against Python: %.2e %% of the largest state (limit 1e-4 %%) -> %s\n', R.T1d_pct, pf(R.T1d));
R.T1 = R.T1a && R.T1b && R.T1c && R.T1d; fprintf('T1 -> %s\n', pf(R.T1));

% T2: scaled P for PSS control against the visible red curve of Fig. 5(a)
F = load(fullfile(here, 'results', 'fig5a_red.mat')); vis = logical(F.visible(:)); t = (0:250)' * M.h;
for w = ["fitted" "equal"]
    [~, ~, P] = p2_sim(M, M.x_fig, [], M.kappa.(w), 251); R.T2_gap.(w) = sqrt(mean((P(vis)' - F.P(vis)').^2));
end
R.T2 = R.T2_gap.fitted <= 0.05;
fprintf('T2 scaled P, PSS control, against the red curve (%d of 251 times visible): RMS gap fitted weights %.4f (limit 0.05), equal weights %.4f (not a criterion) -> %s\n', sum(vis), R.T2_gap.fitted, R.T2_gap.equal, pf(R.T2));
fprintf('   fitted weights kappa = %.4f %.4f %.4f\n', M.kappa.fitted);

% does thesis_compare accept linear-model records, and does it still refuse a mismatch?
[~, ~, Pp] = p2_sim(M, M.x_fig, [], M.kappa.fitted, 251); [~, ~, Pl] = p2_sim(M, M.x_fig, M.Klqr, M.kappa.fitted, 251, false);
ra = p2_record(M, "PSS alone", "figure start", M.x_fig, t, Pp, "fitted"); rb = p2_record(M, "LQR gain, no switching (trial of the record format only)", "figure start", M.x_fig, t, Pl, "fitted");
T = thesis_compare(ra, rb, "scaled P"); R.compare_accepts = height(T) == 2;
rc = p2_record(M, "x", "test 1", M.x_test(:, 1), t, Pl, "fitted"); rd = p2_record(M, "y", "figure start", M.x_fig, t, Pl, "equal");
R.compare_refuses = refuses(ra, rc) && refuses(ra, rd);
fprintf('thesis_compare: accepts two linear-model records on the same start: %d | refuses another start and other weights: %d\n', R.compare_accepts, R.compare_refuses);
R.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
save(fullfile(here, 'results', 'step1_results.mat'), '-struct', 'R');
end

function b = refuses(a, c)
try, thesis_compare(a, c, "scaled P"); b = false; catch e, b = strcmp(e.identifier, 'thesis:compare:refused'); end
end

function s = pf(b)
if b, s = 'PASS'; else, s = 'FAIL'; end
end
