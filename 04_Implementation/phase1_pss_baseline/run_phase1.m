% Runs Phase 1 from a clean function workspace.
addpath(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'tools')); thesis_setup;
addpath(fileparts(mfilename('fullpath'))); phase1_run();
