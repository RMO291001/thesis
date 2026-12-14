function m = thesis_metrics(t, x, units, opts)
%THESIS_METRICS The one metric function for every controller result.
%   Integrates over the time vector, so variable-step results are handled correctly.
%   settling_time is NaN unless the signal stays inside the band until the end of the record.
%   x is a deviation; Final is the value it should settle to. Band is a fraction of the peak.
arguments
    t (:,1) double {mustBeFinite}
    x (:,1) double {mustBeFinite}
    units (1,1) string
    opts.Final (1,1) double = 0
    opts.Band (1,1) double {mustBePositive} = 0.02
end
if numel(t) ~= numel(x) || numel(t) < 3, error('thesis:metrics:size', 't and x need the same length, 3 or more.'); end
if any(diff(t) < 0) || t(end) <= t(1), error('thesis:metrics:time', 'Time must not go backwards.'); end
e = abs(x - opts.Final); T = t(end) - t(1);
[m.peak, i] = max(e);
m.peak_time = t(i);
m.peak_at_end = i == numel(e);          % true: the real peak may lie after the record
m.rms = sqrt(trapz(t, e.^2) / T);
m.iae = trapz(t, e);
out = find(e > opts.Band * m.peak, 1, 'last');
if m.peak == 0, m.settling_time = t(1); elseif out == numel(e), m.settling_time = NaN; else, m.settling_time = t(out + 1); end
m.settled = ~isnan(m.settling_time);
m.units = units; m.iae_units = units + "*s"; m.band = opts.Band; m.window = [t(1) t(end)]; m.samples = numel(t);
end
