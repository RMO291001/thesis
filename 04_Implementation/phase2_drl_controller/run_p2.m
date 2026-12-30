function varargout = run_p2(name)
%RUN_P2 Runs one Phase 2 MATLAB function from a clean function workspace, with the thesis tools on the path.
here = fileparts(mfilename('fullpath')); addpath(fullfile(fileparts(here), 'tools')); thesis_setup; addpath(here);
[varargout{1:nargout}] = feval(name);
end
