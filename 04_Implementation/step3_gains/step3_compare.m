function cost = step3_compare(file, outFile)
%STEP3_COMPARE Costs of the time runs of step 3, taken through THESIS_COMPARE.
%   FILE is written by timecheck.py. Each run becomes a record whose signal "cost rate" is the energy measure plus the
%   control signal squared; its integral (iae) is the cost of the run. THESIS_COMPARE refuses unless the model code, data
%   file, operating point, start, solver and limits are the same in both runs.
%   cost(point, mode, controller, size, start); NaN where a run did not finish. Saved in OUTFILE.
S = load(file); sz = size(S.rate); sz(end+1:6) = 1; cost = nan(sz(1:5)); t = S.t(:); ctrl = string(S.controllers(:)); modes = string(S.modes(:)); pts = string(S.points(:));
for p = 1:sz(1)
    if ~S.kept(p), continue, end
    for m = 1:sz(2)
        for a = 1:sz(4)
            for s = 1:sz(5)
                dist = pts(p) + " | start " + s + " of seed " + S.seed + ", largest speed " + S.amps(a) + " Hz | speeds, buses 30-39, as shares of the largest: " + strjoin(compose("%.6f", S.speeds(s, :)), " ") + " | other states at rest";
                r = cell(1, sz(3));
                for c = 1:sz(3)
                    x = squeeze(S.rate(p, m, c, a, s, :));
                    if all(isfinite(x)), r{c} = rec(S, ctrl(c), dist, modes(m), t, x(:)); end
                end
                if isempty(r{1}), continue, end
                for c = 2:sz(3)
                    if isempty(r{c}), continue, end
                    T = thesis_compare(r{1}, r{c}, "cost rate");
                    cost(p, m, 1, a, s) = T.iae(T.controller == ctrl(1)); cost(p, m, c, a, s) = T.iae(T.controller == ctrl(c));
                end
            end
        end
    end
end
controllers = cellstr(ctrl); points = cellstr(pts); modes = cellstr(modes); amps = S.amps; kept = S.kept; %#ok<NASGU>
save(outFile, 'cost', 'controllers', 'points', 'modes', 'amps', 'kept');
end

function r = rec(S, controller, dist, mode, t, x)
r.controller = controller;
r.model = struct('file', string(S.model_file), 'sha256', string(S.model_sha));
r.data = struct('file', string(S.data_file), 'sha256', string(S.data_sha));
r.disturbance = dist;
r.solver = struct('Method', string(S.solver_method), 'Step', string(S.solver_step), 'Model', mode);
r.signals = struct('name', "cost rate", 'units', "cost per second", 'quantity', string(S.quantity), 'time', t, 'data', x);
r.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
end
