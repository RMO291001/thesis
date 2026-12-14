classdef tThesisTools < matlab.unittest.TestCase
    %TTHESISTOOLS Tests for the shared thesis functions. No simulation is run.
    properties (Constant)
        Old = fullfile(fileparts(fileparts(fileparts(mfilename('fullpath')))), '03_Previous_Work', 'NE39bus', 'NE39bus')
    end
    methods (TestClassSetup)
        function path(tc)
            tc.applyFixture(matlab.unittest.fixtures.PathFixture(fileparts(mfilename('fullpath'))));
        end
    end
    methods
        function [logs, reg] = oldBaseline(tc)
            L = load(fullfile(tc.Old, 'baseline_simulation_result.mat'), 'logsout_baseline'); logs = L.logsout_baseline;
            s = struct('name', {}, 'units', {}, 'quantity', {});
            for g = 1:10
                s(end+1) = struct('name', "w" + g, 'units', "pu", 'quantity', "speed"); %#ok<AGROW>
                s(end+1) = struct('name', "theta" + g, 'units', "deg", 'quantity', "angle"); %#ok<AGROW>
            end
            f = tc.applyFixture(matlab.unittest.fixtures.TemporaryFolderFixture); reg = fullfile(f.Folder, 'r.json');
            fid = fopen(reg, 'w'); fwrite(fid, jsonencode(struct('signals', s))); fclose(fid);
        end
        function r = run1(~, ctrl, t, x, varargin)
            p = struct('units', "pu", 'model', "M", 'dist', "fault A");
            for k = 1:2:numel(varargin), p.(varargin{k}) = varargin{k+1}; end
            r = struct('controller', ctrl, 'model', struct('sha256', p.model), 'data', struct('sha256', "D"), 'disturbance', p.dist, ...
                'signals', struct('name', "w4", 'units', p.units, 'quantity', "speed", 'time', t(:), 'data', x(:)));
        end
    end
    methods
        function refused(tc, a, b, names, why)
            % Refused for this reason, and for no reason hidden by another error.
            try, thesis_compare(a, b, names); id = ""; msg = ""; catch e, id = string(e.identifier); msg = string(e.message); end
            tc.verifyEqual(id, "thesis:compare:refused"); tc.verifySubstring(msg, why);
        end
    end
    methods (Test)
        function metricsIgnoreStepSize(tc)
            % |sin| over one period: IAE 4, RMS 1/sqrt(2), on an uneven grid with a tiny first step.
            t = [0, 1e-6, sort(2*pi*linspace(0, 1, 4000).^1.7), 2*pi]; t = unique(t); m = thesis_metrics(t, sin(t), "pu");
            tc.verifyEqual([m.iae m.rms m.peak], [4 1/sqrt(2) 1], 'AbsTol', 1e-4);
            tc.verifyEqual(m.iae_units, "pu*s");
        end
        function notSettledIsNaN(tc)
            t = linspace(0, 1, 101); m = thesis_metrics(t, t, "pu");
            tc.verifyTrue(isnan(m.settling_time) && m.peak_at_end && ~m.settled);
            m = thesis_metrics(linspace(0, 10, 1001), exp(-linspace(0, 10, 1001)), "pu"); tc.verifyEqual(m.settling_time, -log(.02), 'AbsTol', .011);
        end
        function badTimeRefused(tc)
            tc.verifyError(@() thesis_metrics([0 2 1], [1 1 1], "pu"), 'thesis:metrics:time');
        end
        function oldBaselineIae(tc)
            [logs, reg] = tc.oldBaseline(); s = thesis_signals(logs, "w4-w10", reg); m = thesis_metrics(s.time, s.data, s.units);
            tc.verifyEqual(m.iae, 0.00172897, 'RelTol', 1e-4); tc.verifyTrue(isnan(m.settling_time));
        end
        function nameNotPosition(tc)
            [logs, reg] = tc.oldBaseline(); s = thesis_signals(logs, ["w1-w10", "theta1-theta10"], reg);
            tc.verifyGreaterThan(max(abs(s(1).data)), 0.008); tc.verifySubstring(s(1).source, "From_w1 minus");
        end
        function unitsConvertedAndKept(tc)
            [logs, reg] = tc.oldBaseline(); d = thesis_signals(logs, "theta4", reg); r = thesis_signals(logs, "theta4", reg, AngleUnits="rad");
            tc.verifyEqual(r.data, d.data * pi / 180, 'RelTol', 1e-12); tc.verifyEqual([r.units r.units_original], ["rad" "deg"]);
        end
        function unknownNameOrUnitRefused(tc)
            [logs, reg] = tc.oldBaseline();
            tc.verifyError(@() thesis_signals(logs, "w11", reg), 'thesis:signals:match');
            tc.verifyError(@() thesis_signals(logs, "w4-theta4", reg), 'thesis:signals:mismatch');
            fid = fopen(reg, 'w'); fwrite(fid, jsonencode(struct('signals', struct('name', "w4", 'units', "UNKNOWN", 'quantity', "x")))); fclose(fid);
            tc.verifyError(@() thesis_signals(logs, "w4", reg), 'thesis:signals:units');
        end
        function compareMatching(tc)
            t = 0:.1:1; T = thesis_compare(tc.run1("PSS", t, sin(t)), tc.run1("DRL", t, .5*sin(t)), "w4");
            tc.verifyEqual(T.iae(1), 2*T.iae(2), 'RelTol', 1e-12); tc.verifyEqual(T.controller, ["PSS"; "DRL"]);
        end
        function compareRefusesEachMismatch(tc)
            t = 0:.1:1; a = tc.run1("PSS", t, t);
            tc.refused(a, tc.run1("DRL", t, t, 'model', "N"), "w4", "model file differs");
            tc.refused(a, tc.run1("DRL", t, t, 'dist', "none"), "w4", "disturbance differs");
            tc.refused(a, tc.run1("DRL", t, t, 'units', "rad"), "w4", "units differ (pu vs rad)");
            tc.refused(a, tc.run1("DRL", t*5, t), "w4", "time window differs (0-1 s vs 0-5 s)");
            tc.refused(a, tc.run1("DRL", t, t), "w5", "not in both runs");
            tc.refused(a, a, "w4", "same controller");
            s = tc.run1("DRL", t, t); s.solver = struct('RelTol', "1e-6"); tc.refused(a, s, "w4", "solver settings differ");
        end
        function oldBlock5Refused(tc)
            % The old comparison: different models and windows.
            D = load(fullfile(tc.Old, 'Block5', 'block5_data_v2.mat'), 'time_theta', 'dwrel_mat');
            p = tc.run1("PSS", D.time_theta, D.dwrel_mat(:, 4), 'model', "nonlinear", 'dist', "fault 0.1-0.5 s");
            q = tc.run1("DRL", 0:.02:4.98, zeros(1, 250), 'model', "linear", 'dist', "start from x(0.5 s)");
            for why = ["model file differs", "disturbance differs", "time window differs"], tc.refused(p, q, "w4", why); end
        end
        function matrixNeedsFacts(tc)
            f = tc.applyFixture(matlab.unittest.fixtures.TemporaryFolderFixture); n = fullfile(f.Folder, 'A.mat');
            tc.verifyError(@() thesis_save_matrix(n, eye(2), RowNames=["a" "b"]), 'thesis:matrix:missing');
            g = {"RowUnits", ["pu" "rad"], "ColUnits", ["pu" "rad"], "Source", "test"};
            tc.verifyError(@() thesis_save_matrix(n, eye(2), "RowNames", "a", "ColNames", ["a" "b"], g{:}), 'thesis:matrix:names');
            evalc('thesis_save_matrix(n, eye(2), "RowNames", ["a" "b"], "ColNames", ["a" "b"], g{:})');
            s = load(n); tc.verifyEqual(s.meta.RowNames, ["a" "b"]); tc.verifyEqual(s.meta.size, [2 2]);
        end
    end
end
