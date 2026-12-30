function r = wc_run(mdl, label, o)
%WC_RUN  One run of the model as it is set now. Returns all logged signals by name every 10 ms (option out), and their extremes over every solver step.
%   raw=true: also the voltage of buses 6 and 16 and the voltage that the protection reads, at every solver step (raw_t, raw_V, raw_reading).
%   wc_case("thesis_wc", point="S09", event="dip16"); r = wc_run('thesis_wc','S09 dip'); plot(r.t, r.frequency_Hz)
%   Order in every vector: generators at buses 30 to 39; buses 1 to 39; plants at buses 6 and 16. Speeds: Hz from 60. Angles: electrical degrees.
arguments, mdl (1,:) char, label (1,:) char = 'run', o.tend (1,1) double = 60, o.maxstep (1,1) double = 0.01, o.reltol (1,1) double = 1e-4, o.abstol (1,1) double = 1e-5, o.timeout (1,1) double = 3600, o.out (1,1) double = 0.01, o.raw (1,1) logical = false, end
t0 = tic; out = sim(mdl, 'StopTime',num2str(o.tend), 'MaxStep',num2str(o.maxstep), 'RelTol',num2str(o.reltol), 'AbsTol',num2str(o.abstol), 'Solver','ode23tb', 'TimeOut',o.timeout); L = out.logsout; data = which('wc_data.json'); W = get_param(mdl,'ModelWorkspace'); Pt = getVariable(W,'Pt');
r = struct('label',label, 'seconds',toc(t0), 'message',out.ErrorMessage, 'tend',o.tend, 'maxstep',o.maxstep, 'reltol',o.reltol, 'abstol',o.abstol, 'solver','ode23tb', 'model_md5',Simulink.getFileChecksum(get_param(mdl,'FileName')), 'data_md5',Simulink.getFileChecksum(data), 'case_md5',Simulink.getFileChecksum(which('wc_case')), 'run_md5',Simulink.getFileChecksum(which('wc_run')), 'on',Pt.on); r.t = (0:o.out:o.tend)'; x = struct;
for i = 1:L.numElements
    n = L{i}.Name; v = L{i}.Values; y = squeeze(double(v.Data)); if size(y,1) ~= numel(v.Time), y = y.'; end
    [tu,k] = unique(v.Time,'last'); if numel(tu) < 2, r.(n) = repmat(y(end,:),numel(r.t),1); else, r.(n) = interp1(tu, y(k,:), r.t, 'linear', NaN); end
    x.(n) = [min(y,[],1); max(y,[],1)];
    if o.raw && strcmp(n,'V_pu'), r.raw_t = v.Time(:); r.raw_V = y(:,[6 16]); elseif o.raw && strcmp(n,'plant_Vprot_pu'), r.raw_reading = y; end
    if strcmp(n,'plant_connected'), r.trip_time = NaN(1,2); for j = 1:2, h = find(y(:,j) < .5, 1); if ~isempty(h), r.trip_time(j) = v.Time(h); end, end, end
end
if o.raw && size(r.raw_reading,1) ~= numel(r.raw_t), error('wc_run:raw','The two signals are not logged at the same steps.'), end
r.steps = numel(L{1}.Values.Time); r.reached = v.Time(end); r.extremes = x;
fprintf('%s: %d steps, %.0f s, reached %.2f s; frequency %.4f to %.4f, end %.4f Hz %s\n', label, r.steps, r.seconds, r.reached, x.frequency_Hz(1), x.frequency_Hz(2), r.frequency_Hz(end), r.message);
end
