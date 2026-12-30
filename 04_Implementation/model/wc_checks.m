function wc_checks(part)
%WC_CHECKS  Simulink runs of the checks (06_Documenttaion/pss_drl_plan.md, sections 2A and 2B). Saves grid_v1/results_B007/sim_<label>.mat; run_checks.py compares them with Python.
%   wc_checks('W2') | 'W3' | 'W5' | 'W6' | 'V5' | wc_checks('S09_V_dip16')   one case: point_mode_event, 60 s
%   Events with an ending: short16off = protection switched off; short16lag = protection reads the old lag (10 s); fine26, fine16 = short circuit, 1.3 s, every solver step
arguments, part (1,1) string = "W5", end
here = fileparts(mfilename('fullpath')); out = fullfile(here,'..','grid_v1','results_B007'); mdl = 'thesis_wc'; load_system(fullfile(here,[mdl '.slx'])); close_it = onCleanup(@() close_system(mdl,0));
switch part
    case "W2", c = ["T09_Q_fine26" "S09_Q_fine26" "T09_Q_fine16" "S09_Q_fine16"];
    case "W3", c = ["T09_Q_low" "T09_Q_high" "T09_Q_over"];
    case "W5", c = ["T09_Q_short26" "T09_V_short26" "S09_Q_short26" "S09_V_short26"];
    case "W6", c = ["T09_Q_short16" "S09_Q_short16" "T09_Q_short16off" "S09_Q_short16off" "T09_Q_short16lag" "S09_Q_short16lag"];
    case "V5", c = [compose("T09_Q_%s",["loss400" "loss6" "dip16"]), compose("S09_Q_%s",["loss400" "loss6" "dip16"]), "S09_V_loss400", "S09_V_dip16", "T09_Q_none", "S09_Q_none", "T09_Q_pulse30", "T09_Q_pulse16", "S09_V_shallow"];
    otherwise, c = part;
end
for l = c
    p = split(l,"_"); e = p(3); more = {}; T = 60; step = 0.01; big = 0.01; raw = false; shallow = false;
    if startsWith(e,"pulse"), u = zeros(7,1); if e == "pulse30", u(1) = 0.005; else, u(7) = 0.05; end, more = {'pulse',u}; e = "none"; T = 20;
    elseif e == "none", T = 20;
    elseif any(e == ["low" "high" "over"]), e = e+"16"; T = 8; step = 0.001; raw = true;      % the trip runs are logged every 1 ms and at every solver step
    elseif startsWith(e,"fine"), e = "short"+extractAfter(e,"fine"); T = 1.3; step = 5e-4; big = 1e-3; raw = true;
    elseif e == "shallow", e = "dip16"; shallow = true;                                         % smaller and shorter dip, S09_V only
    elseif endsWith(e,"off"), e = extractBefore(e,"off"); more = {'off',"protection"};
    elseif endsWith(e,"lag"), e = extractBefore(e,"lag"); more = {'reading',"lag"}; T = 10;
    elseif e == "loss400", e = "loss400_6"; end
    wc_case(mdl, 'point',p(1), 'mode',p(2), 'event',e, more{:});
    if shallow, D = jsondecode(fileread(fullfile(here,'wc_data.json'))); assert(p(1)+"_"+p(2) == string(D.events.shallow.point), 'the size of this dip is known for one point only'); W = get_param(mdl,'ModelWorkspace'); Ev = getVariable(W,'Ev'); Ev.b16 = D.events.shallow.b; Ev.t16 = [1 1+D.events.shallow.length]; assignin(W,'Ev',Ev); end   % in memory only
    r = wc_run(mdl, char(l), tend=T, out=step, maxstep=big, raw=raw); save(fullfile(out,"sim_"+l+".mat"),'r','-v7');
end
end
