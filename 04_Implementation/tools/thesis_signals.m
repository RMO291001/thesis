function S = thesis_signals(logs, names, registry, opts)
%THESIS_SIGNALS Pick logged signals by exact name, with units and source.
%   S = thesis_signals(logsout, ["w4-w10","theta4-theta10"], "signal_registry.json")
%   "a-b" gives a difference. Positions in logsout are never used: the old baseline mixed up
%   generators that way. Refuses a missing or ambiguous name, or a signal whose units are unknown.
%   AngleUnits="rad" or "deg" converts every angle; units_original keeps the logged unit.
arguments
    logs (1,1) Simulink.SimulationData.Dataset
    names (1,:) string
    registry {mustBeFile}
    opts.AngleUnits (1,1) string {mustBeMember(opts.AngleUnits, ["as logged","rad","deg"])} = "as logged"
end
reg = jsondecode(fileread(registry)); reg = reg.signals; regNames = string({reg.name});
n = logs.numElements; block = strings(1, n); label = strings(1, n);
for k = 1:n
    e = logs{k}; label(k) = string(e.Name);
    if e.BlockPath.getLength > 0, block(k) = regexprep(string(e.BlockPath.getBlock(1)), '\s+', ' '); end
end
last = regexp(block, '[^/]*$', 'match', 'once');
S = struct('name', {}, 'units', {}, 'units_original', {}, 'quantity', {}, 'source', {}, 'time', {}, 'data', {});
for want = names
    parts = split(want, '-');
    if numel(parts) > 2, error('thesis:signals:name', 'Use "a" or "a-b", not "%s".', want); end
    p = cell(1, numel(parts));
    for j = 1:numel(parts), p{j} = pick(strtrim(parts(j))); end
    s = p{1};
    if numel(p) == 2
        if p{1}.units ~= p{2}.units || ~isequal(p{1}.time, p{2}.time)
            error('thesis:signals:mismatch', '%s: units or time vectors differ.', want);
        end
        s.data = p{1}.data - p{2}.data; s.name = want; s.source = p{1}.source + " minus " + p{2}.source;
    end
    S(end+1) = s; %#ok<AGROW>
end
    function s = pick(nm)
        hit = find(label == nm | last == nm | last == "From_" + nm);
        if numel(hit) ~= 1
            error('thesis:signals:match', '"%s" matches %d logged signals; exactly 1 is needed.', nm, numel(hit));
        end
        r = reg(regNames == nm);
        if numel(r) ~= 1 || startsWith(string(r.units), "UNKNOWN")
            error('thesis:signals:units', 'Units of "%s" are not in the registry. Establish them first.', nm);
        end
        v = logs{hit}.Values; u = string(r.units); x = double(v.Data);
        if ~isvector(x), error('thesis:signals:shape', '"%s" is not a single channel.', nm); end
        s = struct('name', nm, 'units', u, 'units_original', u, 'quantity', string(r.quantity), ...
            'source', block(hit), 'time', v.Time(:), 'data', x(:));
        if any(u == ["deg","rad"]) && opts.AngleUnits ~= "as logged" && opts.AngleUnits ~= u
            if opts.AngleUnits == "rad", s.data = deg2rad(s.data); else, s.data = rad2deg(s.data); end
            s.units = opts.AngleUnits;
        end
    end
end
