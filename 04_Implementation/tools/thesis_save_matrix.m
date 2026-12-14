function thesis_save_matrix(file, M, info)
%THESIS_SAVE_MATRIX Save a matrix with the facts needed to use it later, and print one line.
%   Every row and column needs a name and a unit, e.g. state names in their exact order.
arguments
    file (1,1) string {mustBeNonzeroLengthText}
    M (:,:) double
    info.RowNames (1,:) string
    info.RowUnits (1,:) string
    info.ColNames (1,:) string
    info.ColUnits (1,:) string
    info.Source (1,1) string
end
need = ["RowNames","RowUnits","ColNames","ColUnits","Source"];
gone = need(~isfield(info, cellstr(need)));
if ~isempty(gone), error('thesis:matrix:missing', 'Missing: %s', strjoin(gone, ', ')); end
[r, c] = size(M);
if numel(info.RowNames) ~= r || numel(info.ColNames) ~= c, error('thesis:matrix:names', 'Need %d row and %d column names.', r, c); end
if numel(info.RowUnits) ~= r || numel(info.ColUnits) ~= c, error('thesis:matrix:units', 'Need a unit for every row and column.'); end
if isfile(file), error('thesis:matrix:exists', '%s exists; choose a new name.', file); end
meta = info; meta.size = [r c]; meta.created = string(datetime('now', 'Format', 'yyyy-MM-dd HH:mm:ss'));
save(file, 'M', 'meta');
fprintf('saved %s: %dx%d, nnz %d, max|M| %.4g\n', file, r, c, nnz(M), max(abs(M(:))));
end
