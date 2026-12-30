function wc_case(mdl, o)
%WC_CASE  Sets operating point, event and switches of the formal model thesis_wc (grid version 1).
%   wc_case(mdl)                                               T09, 400 MW loss at plant 6, all seven parts on
%   wc_case(mdl, point="S09", mode="V", event="dip16")
%   wc_case(mdl, off=["hydro","dead_band"])                    parts switched off; off="all" gives the grid of step 4
%   wc_case(mdl, event="loss6", pss_out=38, return_rate=1)
%   point: T09, T12, T30, S09, S12 (more: python 04_Implementation/grid_v1/export_data.py T05 ...); S = generators 35 and 36 off
%   mode:  "Q" constant reactive power of the plants | "V" voltage control
%   event: "none" | "loss400_6", "loss400_16" 400 MW of a plant lost | "loss6", "loss16" whole plant lost | "dip6", "dip16" dip of the voltage
%          "short26" main short circuit: bus 26, 0.1 s, then line 26-27 switched off for good
%          "short16" hard case: bus 16, 0.1 s, then line 16-17 off (or line="15-16"); plant 16 trips
%          "low16", "high16", "over16" check only: make the protection of plant 16 trip
%   reading: "average" the protection reads the true average of the last cycle | "lag" the old first-order lag, for comparison only
%   Every number of the grid, its parts and the events comes from wc_data.json, which export_data.py writes from the Python model gridv1.py.
%   Typed here are only numerical aids: the block just below, and the almost-zero impedances that stand for "no transformers" when the part "connection" is off.
arguments
    mdl (1,:) char
    o.point (1,1) string = "T09"
    o.mode (1,1) string {mustBeMember(o.mode,["Q","V"])} = "Q"
    o.event (1,1) string {mustBeMember(o.event,["none","loss400_6","loss400_16","loss6","loss16","dip6","dip16","short26","short16","low16","high16","over16"])} = "loss400_6"
    o.off (1,:) string {mustBeMember(o.off,["bus39","by_type","dead_band","hydro","loads","connection","protection","all"])} = strings(1,0)
    o.line (1,1) string {mustBeMember(o.line,["16-17","15-16"])} = "16-17"     % line switched off after the short circuit at bus 16
    o.reading (1,1) string {mustBeMember(o.reading,["average","lag"])} = "average"
    o.t_on (1,1) double = 1
    o.pss_out (1,:) double = []                                                % stabilisers out of service, by bus number
    o.return_rate (1,1) double = NaN                                           % return of the active current after a dip (p.u. per second); NaN = data file (10)
    o.pulse (7,1) double = zeros(7,1)                                          % test signal: exciters 30, 31, 32, 33, 38 (p.u.), plants 6 and 16 (p.u. of the plant)
    o.pulse_t (1,2) double = [1 2]
end
D = jsondecode(fileread(fullfile(fileparts(mfilename('fullpath')),'wc_data.json'))); m = D.machine; q = m.has_q == 1; B = D.base; key = char(o.point + "_" + o.mode);
if ~isfield(D.points,key), error('wc_case:point','Point %s is not in wc_data.json. Run first: python 04_Implementation/grid_v1/export_data.py %s',key,o.point), end
P = D.points.(key); on = P.on == 1; is_on = @(part) ~any(o.off==part | o.off=="all"); W = get_param(mdl,'ModelWorkspace'); give = @(name,value) assignin(W,name,value); O = @(x) char(matlab.lang.OnOffSwitchState(x));

% base values, and numerical aids that only the library blocks need
Net = struct('Sb',B.S_MVA*1e6, 'Vb',B.V_kV*1e3, 'f',B.f_Hz, 'w0',2*pi*B.f_Hz); Net.Zb = Net.Vb^2/Net.Sb; Net.Zm = Net.Vb^2/(m.size(1)*1e6); Net.plant_pu = B.plant_MVA/B.S_MVA; Net.Zp = Net.Zb/Net.plant_pu; Net.Vamp = sqrt(2/3)*Net.Vb; Net.Iamp = sqrt(2)*Net.Sb/(sqrt(3)*Net.Vb);
Net.Ron = 1e-6*Net.Zb; Net.Rsnub = 1e6*Net.Zb; Net.Rm = 1e6; Net.Tload = 0.002;             % closed switches, very large resistances (p.u.), delay of the load current (s)
eps_sub = 1e-3; T_sub = 0.03;                                                               % the unused subtransient winding: 0.1 % below x'd, 0.03 s

% machines, exciters, PSS; governors by type with dead band; hydro governor
Mac = struct('Sn',m.size*1e6, 'Xl',m.Xl, 'Xd',m.Xd, 'Xdp',m.Xdp, 'Xdpp',m.Xdp*(1-eps_sub), 'Xq',m.Xq, 'Xqpp',m.Xqp, 'Tdo',m.Tdo, 'Tdopp',T_sub*ones(10,1), 'Tqopp',m.Tqo, 'Ra',0, 'H',m.H, 'D',m.D, 'KA',m.KA, 'TA',m.TA, 'KP',m.KP, 'Tw',m.Tw, 'T1',m.T1, 'T2',m.T2, 'T3',m.T3, 'T4',m.T4);
Mac.Xqpp(~q) = m.Xq(~q)*(1-eps_sub); Mac.Tqopp(~q) = T_sub; Mac.KP(o.pss_out-29) = 0;       % bus 30 has no q-axis winding in the data
x = pick(D.parts.bus39, is_on("bus39")); Mac.D(10) = x.D39; x = pick(D.parts.by_type, is_on("by_type")); Gov = D.governor; Gov.part = x.gain; Gov.VMAX = x.VMAX; Hy = D.parts.hydro.on; Hy.RP = Gov.R;
Opt = D.option; Opt.gov_on = 1; Opt.external = double(any(o.pulse)); x = pick(D.parts.dead_band, is_on("dead_band")); Opt.dead_band = x.dead_band; Opt.hydro = double(is_on("hydro")); Opt.protection = double(is_on("protection")); Opt.average = double(o.reading=="average"); x = pick(D.parts.loads, is_on("loads")); Opt.load_I = x.load_I;
if ~isnan(o.return_rate), Opt.RRPWR = o.return_rate; end
r = D.parts.protection.on; Prot = struct('level',r.level, 'time',r.time, 'sign',r.sign, 'window',r.window);

% operating point; plants behind their transformers or straight at the 345 kV bus
if is_on("connection"), Pn = D.parts.connection.on; v = P.plants; else, Pn = struct('xm',1e-5, 'rc',1e-7, 'xc',1e-5, 'bc',1e-6, 'xu',1e-5); v = P.plants_direct; end
Pt = struct('name',P.name, 'on',P.on, 'rotor_deg',P.rotor_deg, 'Efd0',P.Efd0, 'Pm0',P.Pm0, 'Vref',P.Vref, 'Pgen_W',P.Pgen*Net.Sb, 'Vm',P.Vm, 'Va_deg',P.Va_deg, 'Pload',P.Pload, 'Qload',P.Qload, 'Bshunt',D.bus_shunt+P.Bextra, ...
    'ic',[zeros(10,1), P.rotor_deg-90, repmat(P.Im,1,3), P.Ia_deg, P.Ia_deg-120, P.Ia_deg+120, P.Efd0], 'plant_P',v.P, 'plant_Q',v.Q, 'plant_Vref',v.Vref, 'plant_angle_deg',v.angle_deg, 'volt_control',P.volt_control);
b = D.load_bus; Lod = struct('I0',-P.Pload(b)*Opt.load_I./P.Vm(b), 'G',P.Pload(b)*Opt.load_I./P.Vm(b).^2); L = D.line;

% event
never = [1e6 1e6+1]; Ev = struct('t26',never, 'b26',D.events.short_b, 'open_26_27',never, 't6',never, 't16',never, 'b6',P.dip_b(1), 'b16',P.dip_b(2), 'loss_t',never(1)*[1 1], 'loss_share',[0 0], 'pulse',o.pulse, 'pulse_t',o.pulse_t, 'open_16_17',never, 'open_15_16',never); kind = 'L'; t = o.t_on;
switch o.event
    case {"loss400_6","loss400_16"}, j = 1 + (o.event=="loss400_16"); Ev.loss_t(j) = t; Ev.loss_share(j) = D.events.loss_MW/P.plant_MW(j); if Ev.loss_share(j) >= 1, error('wc_case:loss','The plant gives less than %g MW at this point.',D.events.loss_MW), end
    case {"loss6","loss16"}, j = 1 + (o.event=="loss16"); Ev.loss_t(j) = t; Ev.loss_share(j) = 1;
    case "dip6", Ev.t6 = t + [0 D.events.dip_length];
    case "dip16", Ev.t16 = t + [0 D.events.dip_length];
    case "short26", c = D.events.short.short26; if c.bus ~= 26 || string(c.line) ~= "26-27", error('wc_case:short26','The data file has another place for the main short circuit than this model.'), end, Ev.t26 = t + [0 c.length]; Ev.open_26_27 = [Ev.t26(2) 1e6];
    case "short16", Ev.b16 = D.events.short_b; Ev.t16 = t + [0 D.events.short.short16.length]; Ev.("open_"+replace(o.line,"-","_")) = [Ev.t16(2) 1e6];
    case {"low16","high16","over16"}, Ev.b16 = D.shunt.(extractBefore(o.event,"16")); Ev.t16 = [t 1e6]; if Ev.b16 < 0, kind = 'C'; end
end
z = [mdl '/Voltage dip at bus 16/Reactance to earth']; if ~strcmp(get_param(z,'BranchType'),kind), set_param(z,'BranchType',kind); end
if kind == 'C', set_param(z,'Capacitance','-Ev.b16/(Net.Zb*Net.w0)'); end                     % check only: a capacitor for the test with high voltage

% blocks that take part only with some switches
quiet = [{[mdl '/Loads, difference to constant current']}; compose([mdl '/Load %d/Difference to constant current'],b)]; for k = 1:numel(quiet), put(quiet{k}, O(Opt.load_I == 0)); end
for g = 1:10, put(sprintf('%s/Gen bus %d',mdl,29+g), O(~on(g))); end
give('Net',Net); give('Mac',Mac); give('Gov',Gov); give('Hy',Hy); give('Opt',Opt); give('Prot',Prot); give('Pn',Pn); give('Pt',Pt); give('Pll',struct('Kp',D.pll(1),'Ki',D.pll(2))); give('Lod',Lod); give('Ev',Ev); give('Lin',struct('from',L(:,1), 'to',L(:,2), 'r',L(:,3), 'x',L(:,4), 'b',L(:,5), 'tap',L(:,6)));
a = find_system(mdl,'FindAll','on','SearchDepth',1,'Type','annotation','Tag','settings');
if ~isempty(a), n = "all seven on"; if ~isempty(o.off), n = "off: "+join(o.off,', '); end, w = ""; if ~isempty(o.pss_out), w = "; PSS out of service: "+join(string(o.pss_out),', '); end, if o.reading=="lag", w = w+"; protection reads the old lag"; end, if ~isnan(o.return_rate), w = w+"; return "+o.return_rate+" p.u. per second"; end
    c = "constant reactive power (Q)"; if o.mode=="V", c = "voltage control (V)"; end, set_param(a(1),'Text',char("Set now: point "+o.point+", plants with "+c+"; event "+o.event+" at "+o.t_on+" s; parts of version 1: "+n+w)); end
end

function x = pick(part, on), if on, x = part.on; else, x = part.off; end, end

function put(block, state), if ~strcmp(get_param(block,'Commented'),state), set_param(block,'Commented',state); end, end
