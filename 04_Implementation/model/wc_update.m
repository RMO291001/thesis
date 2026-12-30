function mdl = wc_update(mdl)
%WC_UPDATE  Brief B-007 (decision D-073): turns the first version of the formal model (29 December 2026, made by wc_build.m) into the present one, in memory. Saves nothing.
%   Changes: (1) the protection of both plants reads the true average of the voltage over the last cycle; the old lag stays behind a switch (Opt.average);
%   (2) short circuit at bus 26, with switches at both ends of line 26-27; (3) one more logged signal: the voltage that the protection reads;
%   (4) red buttons and notes. Every other block stays as it is.
arguments, mdl (1,:) char = 'thesis_wc', end
if ~bdIsLoaded(mdl), load_system(fullfile(fileparts(mfilename('fullpath')),[mdl '.slx'])); end
if ~isempty(find_system(mdl,'SearchDepth',1,'Name','Short circuit at bus 26')), error('wc_update:twice','This model is already the new version.'), end

for bus = [6 16]                                                                 % (1) average = start value + (integral now - integral one cycle ago); the integral is of (voltage - start value)/cycle
    b = sprintf('%s/Solar plant bus %d/Protection',mdl,bus); v0 = sprintf('Pt.Vm(%d)',bus); L = @(a,c) add_line(b,a,c,'autorouting','on');
    set_param([b '/average over one cycle'],'Name','lag of one cycle (comparison only)'); set_param([b '/1 over one cycle'],'Name','1 over the lag'); delete_line(b,'lag of one cycle (comparison only)/1','distance to the level/1');
    add_block('simulink/Sources/Constant',[b '/voltage at the start'],'Position',[20 240 80 260],'Value',v0); add_block('simulink/Math Operations/Sum',[b '/change'],'Position',[110 215 130 235],'Inputs','+-','IconShape','round');
    add_block('simulink/Math Operations/Gain',[b '/1 over one cycle'],'Position',[150 210 200 240],'Gain','1/Prot.window'); add_block('simulink/Continuous/Integrator',[b '/integral until now'],'Position',[220 210 250 240],'InitialCondition','0');
    add_block('simulink/Continuous/Transport Delay',[b '/integral one cycle ago'],'Position',[280 250 320 280],'DelayTime','Prot.window','InitialOutput','0','BufferSize','4096'); add_block('simulink/Math Operations/Sum',[b '/last cycle'],'Position',[345 215 365 235],'Inputs','+-','IconShape','round');
    add_block('simulink/Math Operations/Sum',[b '/true average over the last cycle'],'Position',[385 215 405 235],'Inputs','++','IconShape','round'); add_block('simulink/Sources/Constant',[b '/average or lag'],'Position',[385 180 425 200],'Value','Opt.average');
    add_block('simulink/Signal Routing/Switch',[b '/what the protection reads'],'Position',[300 60 325 110],'Criteria','u2 > Threshold','Threshold','0.5'); add_block('simulink/Sinks/Out1',[b '/voltage that the protection reads (pu)'],'Position',[1000 163 1030 177]);
    L('size/1','change/1'); L('voltage at the start/1','change/2'); L('change/1','1 over one cycle/1'); L('1 over one cycle/1','integral until now/1'); L('integral until now/1','last cycle/1'); L('integral until now/1','integral one cycle ago/1'); L('integral one cycle ago/1','last cycle/2');
    L('last cycle/1','true average over the last cycle/1'); L('voltage at the start/1','true average over the last cycle/2'); L('true average over the last cycle/1','what the protection reads/1'); L('average or lag/1','what the protection reads/2'); L('lag of one cycle (comparison only)/1','what the protection reads/3');
    L('what the protection reads/1','distance to the level/1'); L('what the protection reads/1','voltage that the protection reads (pu)/1');
    Simulink.BlockDiagram.arrangeSystem(b);
    s = sprintf('%s/Solar plant bus %d',mdl,bus); add_block('simulink/Signal Routing/Goto',[s '/set reading'],'Position',[730 392 790 406],'GotoTag',sprintf('R%d',bus),'TagVisibility','global','ShowName','off'); add_line(s,'Protection/2','set reading/1','autorouting','on');      % (3)
end
s = [mdl '/Measurements']; add_block('simulink/Signal Routing/Mux',[s '/both readings'],'Position',[180 2240 185 2320],'Inputs','2'); bus = [6 16];
for k = 1:2, add_block('simulink/Signal Routing/From',sprintf('%s/get R%d',s,bus(k)),'Position',[60 2212+40*k 110 2228+40*k],'GotoTag',sprintf('R%d',bus(k)),'ShowName','off'); add_line(s,sprintf('get R%d/1',bus(k)),sprintf('both readings/%d',k),'autorouting','on'); end
add_block('simulink/Sinks/Terminator',[s '/plant_Vprot_pu'],'Position',[420 2265 480 2295]); h = add_line(s,'both readings/1','plant_Vprot_pu/1','autorouting','on'); set_param(h,'Name','plant_Vprot_pu'); set_param(get_param(h,'SrcPortHandle'),'DataLogging','on','DataLoggingNameMode','Custom','DataLoggingName','plant_Vprot_pu');

% (2) the reactance to earth is a copy of the one at bus 16; the switches are copies of those in line 16-17; the values of the line itself stay
new = [mdl '/Short circuit at bus 26']; p = get_param([mdl '/Bus 26'],'Position'); add_block([mdl '/Voltage dip at bus 16'],new,'Position',[p(1)-190 p(2)-130 p(1)-110 p(2)-60]);
set_param([new '/Switch'],'SwitchTimes','[Ev.t26(1) Ev.t26(2)]'); set_param([new '/Reactance to earth'],'BranchType','L','Inductance','1/((Ev.b26/Net.Zb)*Net.w0)'); f = get_param(new,'PortHandles'); a = get_param([mdl '/Bus 26'],'PortHandles'); f = [f.LConn f.RConn];
for q = 1:3, add_line(mdl,a.RConn(q),f(q),'autorouting','on'); end
s = [mdl '/Line 26-27']; h = find_system(s,'FindAll','on','SearchDepth',1,'Type','line'); for k = 1:numel(h), if ishandle(h(k)), delete_line(h(k)); end, end                    % drawn again with the switches, as wc_build's source drew line 16-17
for e = 1:2, add_block(sprintf('%s/Line 16-17/Switch %d',mdl,e),sprintf('%s/Switch %d',s,e)); set_param(sprintf('%s/Switch %d',s,e),'SwitchTimes','Ev.open_26_27'); end
P = @(n) get_param([s '/' n],'PortHandles'); r = P('R and X'); h1 = P('Half of the charging 1'); h2 = P('Half of the charging 2'); b1 = P('Switch 1'); b2 = P('Switch 2'); join = @(x,y) add_line(s,x,y,'autorouting','on');
for q = 1:3, c = char(64+q); join(one(P([c '1'])),b1.LConn(q)); join(r.LConn(q),b1.RConn(q)); join(r.RConn(q),b2.LConn(q)); join(b2.RConn(q),one(P([c '2']))); join(r.LConn(q),h1.LConn(q)); join(r.RConn(q),h2.LConn(q)); end
colour = get_param([mdl '/Voltage dip at bus 16'],'BackgroundColor'); set_param(new,'BackgroundColor',colour);

b = find_system(mdl,'SearchDepth',1,'RegExp','on','OpenFcn','wc_case'); for k = 1:numel(b), delete_block(b{k}); end                                                          % (4)
ev = {'400 MW loss at plant 6','loss400_6'; 'loss of all of plant 6','loss6'; 'voltage dip at bus 16','dip16'; 'SHORT CIRCUIT at bus 26, line 26-27 off','short26'; 'hard case: short circuit at bus 16 (plant 16 trips)','short16'; 'no event','none'}; pt = {'T09','S09'};
for i = 1:2, for k = 1:6
    x = 200+(k-1)*400; y = -545+(i-1)*62; add_block('built-in/Subsystem',sprintf('%s/%s, %s',mdl,pt{i},strrep(ev{k,1},':',',')),'Position',[x y x+375 y+50],'BackgroundColor','[1 0.8 0.78]','ShowName','off','OpenFcn',sprintf('wc_case(bdroot(gcb), point="%s", event="%s");',pt{i},ev{k,2}),'MaskDisplay',sprintf('disp(''%s: %s'')',pt{i},ev{k,1}),'MaskIconOpaque','opaque-with-ports');
end, end
note = {'Grid version 1. The Python model','Grid version 1.','Grid version 1, with the changes of 30 December 2026 (short circuit at bus 26, true average in the protection).'; 'Grid version 1.','Grid version 1.','Grid version 1, with the changes of 30 December 2026 (short circuit at bus 26, true average in the protection).'; ...
    'Protection: trips by the voltage table','read at the 345 kV bus.','read at the 345 kV bus as a true average over the last cycle (1/60 s).'; 'With the event "short16"','With the event "short16" it is a short circuit','Hard case: with the event "short16" it is a short circuit'};
used = false(4,1); a = find_system(mdl,'FindAll','on','LookUnderMasks','all','Type','annotation');
for k = 1:numel(a), t = get_param(a(k),'Text'); for i = 1:4, if contains(t,note{i,1}) && contains(t,note{i,2}) && ~contains(t,note{i,3}), t = strrep(t,note{i,2},note{i,3}); set_param(a(k),'Text',t); used(i) = true; break, end, end, end
if ~(any(used(1:2)) && all(used(3:4))), error('wc_update:notes','A note was not found: %s',mat2str(used')), end
d = add_block('built-in/Note',[new '/Main short circuit: a very small reactance to earth at bus 26 for 0.1 s, then line 26-27 is switched off for good. Sizes and times are set by wc_case.'],'Position',[40 260]); set_param(d,'HorizontalAlignment','left');
old = find_system(new,'FindAll','on','SearchDepth',1,'Type','annotation'); for k = 1:numel(old), if contains(get_param(old(k),'Text'),'short16'), delete(old(k)); end, end
set_param(mdl,'Description','Formal model, grid version 1 (decisions D-063, D-073). Made by wc_build.m from the exploration model grid39_solar.slx, then changed by wc_update.m. Data: wc_data.json. Settings: wc_case.m. One run: wc_run.m.');
old = find_system([mdl '/Voltage dip at bus 6'],'FindAll','on','SearchDepth',1,'Type','annotation');                                                                     % "short16" acts at bus 16 only
for k = 1:numel(old), t = get_param(old(k),'Text'); q = strfind(t,'Hard case:'); if ~isempty(q), set_param(old(k),'Text',strtrim(t(1:q-1))); end, end
wc_case(mdl);
left = find_system(mdl,'FindAll','on','LookUnderMasks','all','FollowLinks','off','Type','line','Connected','off'); if ~isempty(left), error('wc_update:lines','%d lines are not connected',numel(left)), end
end

function h = one(p), if isempty(p.LConn), h = p.RConn(1); else, h = p.LConn(1); end, end
