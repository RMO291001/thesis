function mdl = wc_build(src)
%WC_BUILD  Makes the formal model (grid version 1) in memory from the exploration model grid39_solar.slx. Saves nothing; the source file stays as it is.
%   Changes: (1) converter with inner current loops taken out of both plants, version 1 does not have it; (2) notes and red buttons for the approved events;
%   (3) data from wc_data.json through wc_case.m; (4) opening state: version 1, point T09, 400 MW loss at plant 6. No equation of the parts in use is changed.
arguments, src (1,:) char = fullfile(fileparts(mfilename('fullpath')),'..','..','Experimental work 2','model','grid39_solar.slx'), end
[~,mdl] = fileparts(src); load_system(src);

for bus = [6 16]                                                                % (1)
    s = sprintf('%s/Solar plant bus %d',mdl,bus); q = @(n) get_param([s '/' n],'PortHandles'); h = get_param([s '/Converter with inner loops'],'LineHandles'); for k = 1:3, wipe(h.RConn(k)); end        % the three phase cables started here
    v = q('Voltage at the plant'); n = q('Transformers and collector'); for k = 1:3, e = q(['Source ' char(64+k)]); add_line(s, v.LConn(k), e.RConn(1), 'autorouting','on'); add_line(s, v.LConn(k), n.LConn(k), 'autorouting','on'); end
    cut([s '/Converter with inner loops']); cut([s '/which converter']); cut([s '/inner loops on?']);
    for t = {'Iin','dir','con'}, for b = [find_system(s,'SearchDepth',1,'BlockType','From','GotoTag',t{1}); find_system(s,'SearchDepth',1,'BlockType','Goto','GotoTag',t{1})]', cut(b{1}); end, end
    f = find_system(s,'SearchDepth',1,'BlockType','From','GotoTag','iref'); for k = 1:numel(f), h = get_param(f{k},'LineHandles'); if h.Outport(1) == -1, delete_block(f{k}); end, end
    f = find_system(s,'SearchDepth',1,'BlockType','From','GotoTag','V'); for k = 1:numel(f), h = get_param(f{k},'LineHandles'); if h.Outport(1) == -1, delete_block(f{k}); end, end
    f = find_system(s,'SearchDepth',1,'BlockType','From','GotoTag','Ic'); add_line(s, [strrep(get_param(f{1},'Name'),'/','//') '/1'], 'conjugate/1', 'autorouting','on');
    for c = 'ABC', g = [s '/amperes ' c]; set_param(g,'Gain',erase(get_param(g,'Gain'),'(1-Opt.inner)*')); end
end
b = [mdl '/Loads, difference to constant current/not below 0.3']; set_param(b,'LowerLimit','Opt.low_load'); set_param(b,'Name','not below the limit');            % (3) the only model value that was typed into a block
w = get_param(mdl,'ModelWorkspace'); for n = whos(w)', evalin(w,['clear ' n.name]); end                                                  % wc_case fills it again; nothing of the exploration is left

b = find_system(mdl,'SearchDepth',1,'RegExp','on','OpenFcn','grid39_case'); for k = 1:numel(b), delete_block(b{k}); end             % (2)
ev = {'400 MW loss at plant 6','loss400_6'; 'loss of all of plant 6','loss6'; 'voltage dip at bus 16','dip16'; 'short circuit at bus 16, line 16-17 off','short16'; 'no event','none'}; pt = {'T09','S09'};
for i = 1:2, for k = 1:5
    b = sprintf('%s/%s, %s',mdl,pt{i},ev{k,1}); x = 200+(k-1)*400; y = -545+(i-1)*62;
    add_block('built-in/Subsystem', b, 'Position',[x y x+375 y+50], 'BackgroundColor','[1 0.8 0.78]', 'ShowName','off', 'OpenFcn',sprintf('wc_case(bdroot(gcb), point="%s", event="%s");',pt{i},ev{k,2}), 'MaskDisplay',sprintf('disp(''%s: %s'')',pt{i},ev{k,1}), 'MaskIconOpaque','opaque-with-ports');
end, end
new = {'Exploration of 29 December 2026', ['39-bus grid (IEEE New England) with two solar plants of 1,239 MVA at buses 6 and 16. 60 Hz, phasor simulation. Grid version 1.' newline 'The Python model grid_v1/gridv1.py leads; this model is its check. Plan: 06_Documenttaion/pss_drl_plan.md, section 1.7.'];
    'How to run:', ['How to run: 1. double-click a red button (it sets point and event)   2. press Run   3. double-click a scope in the green block "Measurements".' newline 'T09: all generators on. S09: generators 35 and 36 off. All other cases: wc_case(bdroot, point="S09", mode="V", event="dip16", off="hydro") - see "help wc_case".'];
    'No number is typed', ['Blue: generators (machine, exciter, PSS, governor).  Yellow: solar plants.  Grey: loads.  Red: events.  Green: measurements.  Purple: controller socket (7 signals in, 21 measured signals out).  Black bars: buses.' newline 'No number is typed into a block. Blocks hold names such as Mac.H(3); the values come from wc_data.json, written by grid_v1/export_data.py from the Python model.'];
    'Bus 39 stands for', 'Bus 39 stands for the large outside grid (H 50 s on 1,000 MVA). Its field voltage is fixed: no exciter and no PSS. Damping D = 0 in version 1 (50 in the data file, without a published source). Its governor acts on half of 5,000 MVA.';
    'The plant is a controlled current source', ['The plant is a controlled current source. Phase-locked loop: follows the angle of the grid voltage.' newline 'Controls: hold reactive power (mode Q) or voltage (mode V), support the voltage in a dip.' newline 'Current limit 1.1 p.u., reactive current first. After a dip the active current returns with a limited rate.' newline 'Protection: trips by the voltage table of PRC-029-1, read at the 345 kV bus. The plant stands behind its transformers and collector cables.'];
    'A reactance to earth is switched in', 'A reactance to earth is switched in and out. Its size and times are set by wc_case. With the event "short16" it is a short circuit (almost no reactance).';
    'Place for a controller', ['Place for a controller. In: 10 speeds (Hz from 60), 9 angles against bus 39 (deg), 2 plant voltages (p.u.). Out: extra signals for the exciters of buses 30, 31, 32, 33, 38 (p.u.) and extra reactive current of plants 6 and 16 (p.u. of the plant).' newline 'No controller is in it; it only holds the test signal of check V5.'];
    'Two-axis machine', ''};
a = find_system(mdl,'FindAll','on','LookUnderMasks','all','Type','annotation'); used = false(size(new,1),1);
for k = 1:numel(a)
    t = get_param(a(k),'Text'); i = find(cellfun(@(q) contains(t,q), new(:,1)),1); if isempty(i), continue, end, used(i) = true;
    if i == 8, u = 'No governor: nuclear plant.'; g = str2double(extractAfter(get_param(get_param(a(k),'Parent'),'Name'),'Gen bus ')); if ismember(g,[33 34 36]), u = 'Governor: droop 5 % on the rating of the plant, dead band 0.036 Hz, valve limits, steam turbine with reheater.'; elseif g == 30, u = 'Governor: hydro plant, droop 5 %, temporary droop, gate servo and gate limit, dead band 0.036 Hz; the water first pushes the wrong way.'; end, new{8,2} = regexprep(t,'Governor: [^\n]*?reheater\.',u); end
    set_param(a(k),'Text',new{i,2});
end
if ~all(used), error('wc_build:notes','Note not found: %s',strjoin(new(~used,1),' | ')), end
place = {'Set now',[200 -405]; 'Blue: generators',[200 -355]}; for k = 1:2, for j = a', if get_param(j,'Parent') == string(mdl) && startsWith(get_param(j,'Text'),place{k,1}), p = get_param(j,'Position'); set_param(j,'Position',[place{k,2} place{k,2}+p(3:4)-p(1:2)]); end, end, end
set_param(mdl,'Description','Formal model, grid version 1 (decision D-063). Made by wc_build.m from the exploration model grid39_solar.slx. Data: wc_data.json. Settings: wc_case.m. One run: wc_run.m.');

wc_case(mdl);                                                                    % (3) and (4)
left = find_system(mdl,'FindAll','on','LookUnderMasks','all','FollowLinks','off','Type','line','Connected','off'); if ~isempty(left), error('wc_build:lines','%d lines are not connected',numel(left)), end
end

function cut(b)
% deletes a block together with its lines; branches to other blocks stay
s = get_param(b,'Parent'); delete_block(b); before = inf; h = find_system(s,'FindAll','on','SearchDepth',1,'Type','line','Connected','off');
while ~isempty(h) && numel(h) < before, before = numel(h); for k = 1:numel(h), if ishandle(h(k)) && isempty(get_param(h(k),'LineChildren')), delete_line(h(k)); end, end, h = find_system(s,'FindAll','on','SearchDepth',1,'Type','line','Connected','off'); end
end

function wipe(h)
% deletes a whole line with all its branches; the branches of a physical line can name each other as parent and child, so every line is visited once
all_ = h; k = 1;
while k <= numel(all_), c = get_param(all_(k),'LineChildren'); p = get_param(all_(k),'LineParent'); n = [c(:); p(p ~= -1)]; all_ = [all_; n(~ismember(n,all_))]; k = k+1; end %#ok<AGROW>
for k = numel(all_):-1:1, if ishandle(all_(k)), delete_line(all_(k)); end, end
end
