function runTests
%RUNTESTS Check surveySampleSize against published and exact values.
[n, info] = surveySampleSize([1000 Inf]);
assert(isequal(n, [278 385]))
assert(isequal(info.krejcieMorgan, [278 384]))
assert(abs(info.coverage(1) - 0.9434) < 5e-5)
assert(isnan(info.coverage(2)))

% Krejcie and Morgan (1970), published table
[~, info] = surveySampleSize([10 50 100 200 500 1000 5000 10000 1000000]);
assert(isequal(info.krejcieMorgan, [10 44 80 132 217 278 357 370 384]))

assert(surveySampleSize(Inf, 0.05, 0.99) == 664)
assert(all(surveySampleSize(1:400, 0.01) <= 1:400))
[n, info] = surveySampleSize(1);
assert(n == 1 && info.margin == 0 && info.coverage == 1)

% Same numbers as the Python version, if its table is next to this folder
file = fullfile(fileparts(mfilename('fullpath')), '..', 'table.csv');
if exist(file, 'file')
    t = dlmread(file, ',', 1, 0); %#ok<DLMRD>
    m = [0.03 0.05 0.07 0.10];
    for j = 1:4
        assert(isequal(surveySampleSize(t(:,1), m(j)), t(:,j+1)))
    end
end

failed = false;
try
    surveySampleSize(1000, 5);
catch
    failed = true;
end
assert(failed)
disp('All tests passed.')
end
