function thesis_setup()
%THESIS_SETUP Per-session setup: paths, and Simulink cache outside OneDrive.
here = fileparts(mfilename('fullpath'));
addpath(here);
models = fullfile(fileparts(here), 'model'); if isfolder(models), addpath(models); end
cache = fullfile(getenv('USERPROFILE'), 'thesis-matlab-cache');
if ~isfolder(cache), mkdir(cache); end
Simulink.fileGenControl('set', 'CacheFolder', cache, 'CodeGenFolder', cache);
cd(cache);   % sims write slprj here, never into the project
fprintf('thesis setup ok, cache %s\n', cache);
end
