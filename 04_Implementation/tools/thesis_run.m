function r = thesis_run(controller, modelFile, dataFile, signals, extra)
%THESIS_RUN Record of one simulation: controller, model, data, disturbance and signals.
%   Call while the model is loaded, after the simulation. The disturbance is read from the model's
%   fault and breaker blocks. Refuses a model with unsaved changes, since its file hash would not
%   describe what ran. Settings passed through Simulink.SimulationInput are not seen here: put
%   controller choices in CONTROLLER, set tolerances in the model file, and never override fault or breaker blocks that way.
%   r.settings holds solver settings and PSSMODEL. EXTRA adds facts such as the size of a test step.
arguments
    controller (1,1) string
    modelFile {mustBeFile}
    dataFile (1,:) string {mustBeFile}
    signals struct
    extra (1,1) struct = struct()
end
[~, mdl] = fileparts(modelFile);
if ~bdIsLoaded(mdl), error('thesis:run:load', 'Load %s first.', mdl); end
if ~strcmpi(get_param(mdl, 'FileName'), modelFile), error('thesis:run:file', 'A different %s is loaded.', mdl); end
if strcmp(get_param(mdl, 'Dirty'), 'on'), error('thesis:run:dirty', '%s has unsaved changes.', mdl); end
r.controller = controller;
r.model = struct('file', string(modelFile), 'sha256', string(thesis_sha256(modelFile)));
h = strings(1, numel(dataFile)); for k = 1:numel(dataFile), h(k) = thesis_sha256(dataFile(k)); end
r.data = struct('file', strjoin(dataFile, "; "), 'sha256', strjoin(h, "; "));   % list every data file the model loads
r.disturbance = disturbance(mdl);
r.signals = signals;
for p = ["Solver","RelTol","AbsTol","MaxStep"], r.solver.(p) = string(get_param(mdl, p)); end
r.settings = extra;
if evalin('base', 'exist(''PSSMODEL'',''var'')'), r.settings.PSSMODEL = evalin('base', 'PSSMODEL'); end
r.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
end

function d = disturbance(mdl)
% One text line per fault or breaker block, so two runs can be compared exactly.
b = find_system(mdl, 'LookUnderMasks', 'none', 'FollowLinks', 'off', 'RegExp', 'on', 'ReferenceBlock', 'Three-Phase (Fault|Breaker)$');
keys = ["SwitchTimes","InitialState","InitialStates","FaultA","FaultB","FaultC","GroundFault", ...
    "FaultResistance","GroundResistance","BreakerResistance","External"];
d = strings(0, 1);
for k = 1:numel(b)
    p = fieldnames(get_param(b{k}, 'DialogParameters')); s = extractAfter(string(b{k}), mdl + "/");
    for q = keys(ismember(keys, string(p))), s = s + " | " + q + "=" + string(get_param(b{k}, q)); end
    d(end+1, 1) = s; %#ok<AGROW>
end
if isempty(d), d = "none"; end
d = sort(d);
end
