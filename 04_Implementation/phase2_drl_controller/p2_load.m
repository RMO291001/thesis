function M = p2_load()
%P2_LOAD Phase 2 model and fixed values for MATLAB: neData.mat plus results/step0_values.mat.
%   Units: speed states rad/s, angles electrical rad. Generators 1-10 are buses 30-39.
%   The open-loop eigenvalues and the swing-mode set are computed here, not read from Python.
here = fileparts(mfilename('fullpath')); root = fileparts(fileparts(here));
M.modelFile = fullfile(root, '05_Thesis_Knowledge', 'Paper2_data', 'neData.mat');
M.valuesFile = fullfile(here, 'results', 'step0_values.mat');
S = load(M.modelFile, 'A', 'B2'); V = load(M.valuesFile);
M.A = full(S.A); B = full(S.B2); M.gens = double(V.gens(:))'; M.B = B(:, M.gens);
M.SPEED = double(V.speed_index(:))'; M.ANGLE = double(V.angle_index(:))';
M.s = V.s(:)'; M.Klqr = V.Klqr; M.h = 0.02; M.T = 0.035;
M.kappa = struct('fitted', V.kappa_fitted(:)', 'equal', V.kappa_equal(:)');
M.x_fig = V.x_fig(:); M.x_test = V.x_test'; M.x_gate = V.x_gate';      % one start per column
M.lam0 = eig(M.A); f = abs(imag(M.lam0)) / (2 * pi); M.swing = find(f >= 0.1 & f <= 2); M.all = (1:75)';
M.Pol = expm(M.A * M.h);
M.sha = struct('model', p2_sha256(M.modelFile), 'values', p2_sha256(M.valuesFile));
end
