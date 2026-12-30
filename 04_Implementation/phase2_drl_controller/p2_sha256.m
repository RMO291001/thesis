function h = p2_sha256(file)
%P2_SHA256 SHA-256 of a file, as lower-case text.
fid = fopen(file, 'r'); c = onCleanup(@() fclose(fid)); b = fread(fid, Inf, '*uint8');
md = java.security.MessageDigest.getInstance('SHA-256'); md.update(b);
h = string(lower(reshape(dec2hex(typecast(md.digest(), 'uint8'), 2)', 1, [])));
end
