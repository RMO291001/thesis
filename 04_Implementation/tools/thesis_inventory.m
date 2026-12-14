function changed = thesis_inventory(modelFile, opts)
%THESIS_INVENTORY Write model_inventory.json and signal_registry.json next to the model.
%   Other models than thesis_wc get their name in front. Both carry the date and the model file's SHA-256. Nothing is queried again while the file is
%   unchanged, unless Force=true. Registry entries marked by="manual" survive a refresh.
arguments
    modelFile (1,1) string {mustBeFile}
    opts.Force (1,1) logical = false
end
[folder, mdl] = fileparts(modelFile);
pre = ''; if ~strcmp(mdl, 'thesis_wc'), pre = [char(mdl) '_']; end          % several models can share a folder
fi = fullfile(folder, [pre 'model_inventory.json']); fr = fullfile(folder, [pre 'signal_registry.json']);
sha = thesis_sha256(modelFile); changed = true; old = [];
if isfile(fr)
    old = jsondecode(fileread(fr));
    if strcmp(old.sha256, sha) && isfile(fi) && ~opts.Force
        fprintf('inventory current: %s, %s\n', old.date, sha(1:12)); changed = false; return
    end
end
was = bdIsLoaded(mdl); if ~was, load_system(modelFile); end
if strcmp(get_param(mdl, 'Dirty'), 'on'), error('thesis:inventory:dirty', '%s has unsaved changes.', mdl); end
find = @(varargin) find_system(mdl, 'LookUnderMasks', 'all', 'FollowLinks', 'off', varargin{:});
clean = @(s) regexprep(string(s), '\s+', ' ');

% Signals: Goto tags fed by a machine Bus Selector carry their unit in the bus label.
sig = struct('name', {}, 'units', {}, 'quantity', {}, 'source', {}, 'by', {});
for g = reshape(find('BlockType', 'Goto'), 1, [])
    c = get_param(g{1}, 'PortConnectivity'); u = "UNKNOWN"; q = "UNKNOWN"; src = clean(g{1});
    if ~isempty(c) && ~isempty(c(1).SrcBlock) && c(1).SrcBlock > 0
        src = clean(getfullname(c(1).SrcBlock)) + ":" + (c(1).SrcPort + 1);
        if strcmp(get_param(c(1).SrcBlock, 'BlockType'), 'BusSelector')
            lab = split(string(get_param(c(1).SrcBlock, 'OutputSignals')), ',');
            lab = clean(lab(c(1).SrcPort + 1)); t = regexp(lab, '\(([^()]*)\)\s*$', 'tokens', 'once');
            q = extractAfter(lab, '.'); if ismissing(q), q = lab; end
            if ~isempty(t), u = string(t{1}); q = strtrim(regexprep(q, '\([^()]*\)\s*$', '')); end
        end
    end
    sig(end+1) = struct('name', string(get_param(g{1}, 'GotoTag')), 'units', u, 'quantity', q, 'source', src, 'by', "model"); %#ok<AGROW>
end
for k = 1:numel(sig)   % a tag used twice cannot be picked by name alone
    if sum([sig.name] == sig(k).name) > 1, sig(k).units = "UNKNOWN (tag used more than once)"; end
end
if ~isempty(old)
    for m = reshape(old.signals, 1, [])
        i = find_name(sig, m.name);
        if strcmp(m.by, 'manual') && isscalar(i), sig(i).units = string(m.units); sig(i).quantity = string(m.quantity); sig(i).by = "manual"; end
    end
end
head = struct('file', clean(mdl) + ".slx", 'sha256', sha, 'date', string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss')), 'matlab', version);

all = find('Type', 'block'); ty = string(get_param(all, 'BlockType')); [u, ~, j] = unique(ty); n = accumarray(j, 1); [n, o] = sort(n, 'descend');
inv = head; inv.blocks = numel(all); inv.block_types = cell2struct(num2cell(n(1:min(15, end))), cellstr(matlab.lang.makeValidName(u(o(1:min(15, end))))), 1);
inv.top_level_subsystems = sort(clean(find_system(mdl, 'SearchDepth', 1, 'BlockType', 'SubSystem')));
for p = ["Solver","StartTime","StopTime","MaxStep","RelTol","SaveTime","SignalLogging"], inv.config.(p) = string(get_param(mdl, p)); end
inv.preload = string(get_param(mdl, 'PreLoadFcn'));
ph = find_system(mdl, 'FindAll', 'on', 'LookUnderMasks', 'all', 'FollowLinks', 'off', 'Type', 'port', 'DataLogging', 'on'); inv.logged_signals = numel(ph);
w = find('BlockType', 'ToWorkspace'); inv.to_workspace = reshape(clean(w) + " -> " + string(get_param(w, 'VariableName')), 1, []);
r = find('RegExp', 'on', 'ReferenceBlock', 'Three-Phase (Fault|Breaker)$'); inv.fault_and_breaker_blocks = reshape(clean(r), 1, []);
put(fi, inv); head.signals = sig; put(fr, head);
if ~was, close_system(mdl, 0); end
fprintf('inventory written: %d blocks, %d signals (%d with units), %d logged, %s\n', inv.blocks, numel(sig), sum(~startsWith([sig.units], "UNKNOWN")), inv.logged_signals, sha(1:12));
end

function i = find_name(sig, name)
i = find([sig.name] == string(name));
end

function put(f, s)
fid = fopen(f, 'w', 'n', 'UTF-8'); fwrite(fid, jsonencode(s, PrettyPrint=true), 'char'); fclose(fid);
end
