function r = p2_record(M, controller, startName, x0, t, P, weights)
%P2_RECORD A run of the linear model in the record format THESIS_COMPARE expects.
%   The disturbance is the starting state, written out so that two runs are compared only on the same start.
r.controller = string(controller);
r.model = struct('file', string(M.modelFile), 'sha256', M.sha.model);
r.data = struct('file', string(M.valuesFile), 'sha256', M.sha.values);
r.disturbance = string(startName) + " | speeds Hz, generators 1-10 (buses 30-39): " + strjoin(compose("%.6f", x0(M.SPEED) / (2 * pi)), " ") + " | other states zero | noise off";
r.solver = struct('Method', "matrix exponential, gain held for one step", 'Step', "0.02 s");
r.signals = struct('name', "scaled P", 'units', "1", 'quantity', "energy measure eq. 19, " + string(weights) + " weights, divided by its start value", 'time', t(:), 'data', P(:));
r.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
end
