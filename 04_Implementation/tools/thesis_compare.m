function T = thesis_compare(a, b, names)
%THESIS_COMPARE Compare two controllers, or refuse.
%   Both inputs are THESIS_RUN records. Model file, data file, disturbance, solver, time window, and each
%   signal's units and quantity must match; otherwise every mismatch is listed and no number is returned.
arguments
    a (1,1) struct
    b (1,1) struct
    names (1,:) string
end
bad = strings(0, 1);
if a.model.sha256 ~= b.model.sha256, bad(end+1) = "model file differs"; end
if a.data.sha256 ~= b.data.sha256, bad(end+1) = "model data file differs"; end
if ~isequal(a.disturbance, b.disturbance), bad(end+1) = "disturbance differs"; end
if isfield(a, 'solver') ~= isfield(b, 'solver') || (isfield(a, 'solver') && ~isequal(a.solver, b.solver)), bad(end+1) = "solver settings differ"; end
if a.controller == b.controller, bad(end+1) = "same controller in both runs"; end
rows = cell(1, numel(names));
for k = 1:numel(names)
    x = one(a, names(k)); y = one(b, names(k));
    if isempty(x) || isempty(y), bad(end+1) = names(k) + ": not in both runs"; continue, end %#ok<AGROW>
    if x.units ~= y.units, bad(end+1) = names(k) + ": units differ (" + x.units + " vs " + y.units + ")"; end %#ok<AGROW>
    if x.quantity ~= y.quantity, bad(end+1) = names(k) + ": quantity differs"; end %#ok<AGROW>
    wx = x.time([1 end]); wy = y.time([1 end]);
    if any(abs(wx - wy) > 1e-6)
        bad(end+1) = names(k) + sprintf(": time window differs (%g-%g s vs %g-%g s)", wx, wy); %#ok<AGROW>
    end
    rows{k} = {x, y};
end
if ~isempty(bad), error('thesis:compare:refused', 'Comparison refused:\n - %s', strjoin(bad, newline + " - ")); end
T = table();
for k = 1:numel(names)
    for s = [rows{k}; {a.controller, b.controller}]
        m = thesis_metrics(s{1}.time, s{1}.data, s{1}.units);
        T = [T; table(names(k), s{2}, m.peak, m.rms, m.iae, m.settling_time, m.peak_at_end, m.units, ...
            'VariableNames', {'signal','controller','peak','rms','iae','settling_time','peak_at_end','units'})]; %#ok<AGROW>
    end
end
end

function s = one(r, name)
s = r.signals([r.signals.name] == name);
if numel(s) ~= 1, s = []; end
end
