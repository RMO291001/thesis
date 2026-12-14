function h = thesis_sha256(file)
%THESIS_SHA256 SHA-256 of a file, as upper-case hex.
fid = fopen(file, 'r');
if fid < 0, error('thesis:hash:open', 'Cannot read %s', file); end
bytes = fread(fid, Inf, '*uint8'); fclose(fid);
md = java.security.MessageDigest.getInstance('SHA-256');
h = upper(reshape(dec2hex(typecast(md.digest(bytes), 'uint8'), 2).', 1, []));
end
