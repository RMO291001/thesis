function R = phase1_run()
%PHASE1_RUN Phase 1: normal PSS response of Paper 2 on the linear 39-bus model, scored against the
%   published curves with the pass criteria of 06_Documenttaion/phase1_plan.md (approved, D-003).
%   Units: speed states are rad/s (figure Hz times 2*pi); angles are electrical radians.
%   Generators 1-10 are buses 30-39. Run read_figures.py first. Prints a summary, saves results.
here = fileparts(mfilename('fullpath')); root = fileparts(fileparts(here));
S = load(fullfile(root, '05_Thesis_Knowledge', 'Paper2_data', 'neData.mat'), 'A'); A = full(S.A);
ref = load(fullfile(here, 'results', 'reference_curves.mat'));
SPEED = [2 9 17 25 33 41 49 57 65 73]; ANGLE = SPEED - 1; EXC = [7 15 23 31 39 47 55 63 71];
h = 0.02; t = (0:1000)' * h;
x0 = zeros(75, 1); x0(SPEED) = 2 * pi * ref.f6(:, 1);            % start read from the figure, other states zero

% mode 1 (generators 1-9 against 10), for T1 and for the wrong-start version
[V, E] = eig(A); [~, i1] = min(abs(diag(E) - complex(-0.6347, 3.7672))); v = V(:, i1);
s = real(v(SPEED) / v(SPEED(5))); xm = zeros(75, 1); xm(SPEED) = 2 * pi * 0.2 * s / s(10);

% --- T1b: a start in pure mode 1 gives back its frequency and decay
y = sim(A, real(v), h, numel(t)); y = y(SPEED(10), :)';
c = [y(2:end-1) y(1:end-2)] \ y(3:end); z = roots([1 -c(1) -c(2)]); lam = log(z(imag(z) > 0)) / h;
R.T1b = struct('freq_radps', imag(lam), 'decay_per_s', -real(lam), ...
    'freq_err_pct', 100 * abs(imag(lam) - 3.7672) / 3.7672, 'decay_err_pct', 100 * abs(-real(lam) - 0.6347) / 0.6347);
R.T1b.pass = R.T1b.freq_err_pct <= 0.1 && R.T1b.decay_err_pct <= 0.1;

% --- runs
runs = struct('name', {"PSS as published", "wrong: PSS gains halved", "wrong: PSS gains doubled", "wrong: start in mode 1 shape", "no PSS (illustration)"}, ...
    'A', {A, gain(A, 0.5), gain(A, 2), A, nopss(A)}, 'x0', {x0, x0, x0, xm, x0});
for k = 1:numel(runs)
    X = sim(runs(k).A, runs(k).x0, h, numel(t));
    runs(k).f = X(SPEED, :) / (2 * pi);                          % Hz, generators 1-10
    runs(k).a = X(ANGLE(1:9), :) - X(ANGLE(10), :);              % rad, relative to generator 10
    runs(k).T2 = t2(ref, runs(k).f, runs(k).a);
    runs(k).T3 = t3(ref, t, runs(k).f, runs(k).a);
end
R.t = t; R.runs = rmfield(runs, 'A'); R.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
save(fullfile(here, 'results', 'phase1_results.mat'), '-struct', 'R');

fprintf('T1b pure mode 1: %.4f rad/s (%.4f%% off), decay %.4f /s (%.4f%% off) -> %s\n', R.T1b.freq_radps, R.T1b.freq_err_pct, R.T1b.decay_per_s, R.T1b.decay_err_pct, pf(R.T1b.pass));
for k = 1:numel(runs)
    q = runs(k).T2; w = runs(k).T3;
    fprintf('\n%s\n  T2 (0-5 s): %d of 19 curves pass | worst RMS gap %.1f%% of height | worst turning point: size %.1f%% off, time %.2f s off -> %s\n', ...
        runs(k).name, sum(q.pass), max(q.rms_pct), max(q.size_err_pct), max(q.time_err_s), pf(all(q.pass)));
    fprintf('  T3 (5-9.5 s): red %.5f Hz (limit 0.0012) | top edge %.5f, bottom edge %.5f rad (limit 0.0039) -> %s\n', w.red, w.top, w.bottom, pf(w.pass));
    fprintf('  angle differences: largest at 10 s %.4f rad, at 20 s %.4f rad\n', max(abs(runs(k).a(:, 501))), max(abs(runs(k).a(:, 1001))));
end
q = runs(1).T2; fprintf('\nPSS as published, each curve: RMS gap %% of height | turning point size %% off | time s off\n');
for c = 1:19, fprintf('  %-9s %5.2f | %5.2f | %.2f  %s\n', q.name(c), q.rms_pct(c), q.size_err_pct(c), q.time_err_s(c), pf(q.pass(c))); end
end

function X = sim(A, x0, h, n)
P = expm(A * h); X = zeros(numel(x0), n); X(:, 1) = x0;
for k = 2:n, X(:, k) = P * X(:, k-1); end
end

function A = gain(A, k)
% The PSS gain multiplies the four speed-column entries in the three PSS rows and the exciter row.
SPEED = [2 9 17 25 33 41 49 57 65]; EXC = [7 15 23 31 39 47 55 63 71];
for g = 1:9, r = EXC(g)-3:EXC(g); A(r, SPEED(g)) = k * A(r, SPEED(g)); end
end

function A = nopss(A)
SPEED = [2 9 17 25 33 41 49 57 65]; EXC = [7 15 23 31 39 47 55 63 71];
for g = 1:9, A(EXC(g), SPEED(g)) = 0; A(EXC(g), EXC(g)-3:EXC(g)-1) = 0; end
end

function q = t2(ref, f, a)
% T2: each of the 19 published curves, 0-5 s. (a) RMS gap <= 5% of the curve's height.
% (b) largest turning point after 0.1 s: size within 5%, time within 0.04 s. No shifting or scaling.
n = numel(ref.t6); tt = ref.t6(:); P = [ref.f6; ref.a6]; M = [f(:, 1:n); a(:, 1:n)];
u = [repmat("Hz", 1, 10) repmat("rad", 1, 9)]; q.name = ["speed " + (1:10), "angle " + (1:9)];
for c = 1:19
    m = thesis_metrics(tt, (M(c, :) - P(c, :))', u(c));
    q.rms_pct(c) = 100 * m.rms / (max(P(c, :)) - min(P(c, :)));
    [pv, pt] = turn(tt, P(c, :)); [sv, st] = turn(tt, M(c, :));
    q.size_err_pct(c) = 100 * abs(abs(sv) - abs(pv)) / abs(pv); q.time_err_s(c) = abs(st - pt);
    q.pass(c) = q.rms_pct(c) <= 5 && q.size_err_pct(c) <= 5 && q.time_err_s(c) <= 0.04 + 1e-9 && sign(sv) == sign(pv);
end
end

function [v, tv] = turn(t, y)
% Largest turning point after 0.1 s, measured from zero.
i = find(t(2:end-1) > 0.1 & (y(2:end-1)' - y(1:end-2)') .* (y(3:end)' - y(2:end-1)') < 0) + 1;
[~, j] = max(abs(y(i))); v = y(i(j)); tv = t(i(j));
end

function w = t3(ref, t, f, a)
% T3: Paper 2, Fig. 4(a, d), 5-9.5 s: red curve within 0.0012 Hz, each edge of 4(d) within 0.0039 rad (RMS).
k = round(ref.t4(:) / (t(2) - t(1))) + 1; tt = t(k);
w.red = getfield(thesis_metrics(tt, f(10, k)' - ref.red4(:), "Hz"), 'rms');
w.top = getfield(thesis_metrics(tt, max(a(:, k))' - ref.top4(:), "rad"), 'rms');
w.bottom = getfield(thesis_metrics(tt, min(a(:, k))' - ref.bot4(:), "rad"), 'rms');
w.pass = w.red <= 0.0012 && w.top <= 0.0039 && w.bottom <= 0.0039;
end

function s = pf(b)
if b, s = 'PASS'; else, s = 'FAIL'; end
end
