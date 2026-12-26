function [n, info] = surveySampleSize(population, margin, confidence, p)
%SURVEYSAMPLESIZE Sample size for a survey of a finite population (Cochran).
%   n = surveySampleSize(1000) returns how many answers are needed to
%   estimate a share within 5 points at 95 % confidence, in a population of
%   1000 people. Use Inf for a very large population.
%
%   n = surveySampleSize(population, margin, confidence, p) sets the margin
%   (default 0.05), the confidence (0.95) and the expected share p (0.5,
%   which is the safe choice). population may be an array.
%
%   [n, info] = surveySampleSize(...) also returns
%     info.margin          margin really reached with n answers
%     info.krejcieMorgan   value from the Krejcie and Morgan (1970) formula
%     info.coverage        exact chance that a random sample of n lands
%                          within the margin (hypergeometric; NaN for Inf)
%
%   No toolbox is needed.
%
%   Example
%     [n, info] = surveySampleSize([100 1000 Inf])

if nargin < 2, margin = 0.05; end
if nargin < 3, confidence = 0.95; end
if nargin < 4, p = 0.5; end
if any(population(:) < 1 | population(:) ~= round(population(:)))
    error('surveySampleSize:population', 'population must be whole numbers of at least 1, or Inf.');
end
if ~(margin > 0 && margin < 1 && confidence > 0 && confidence < 1 && p > 0 && p < 1)
    error('surveySampleSize:range', 'margin, confidence and p must be between 0 and 1.');
end

z  = sqrt(2) * erfinv(confidence);
n0 = z^2 * p * (1 - p) / margin^2;
n  = min(population, ceil(n0 ./ (1 + (n0 - 1) ./ population) - 1e-9));

if nargout > 1
    fpc = (population - n) ./ (population - 1);
    fpc(isinf(population)) = 1;
    fpc(population == 1) = 0;
    info.margin = z * sqrt(p * (1 - p) ./ n .* fpc);
    a = 3.841 * 0.25;
    km = a * population ./ (0.05^2 * (population - 1) + a);
    km(isinf(population)) = a / 0.05^2;
    info.krejcieMorgan = floor(km + 0.5);
    info.coverage = nan(size(n));
    for i = 1:numel(n)
        if isfinite(population(i))
            info.coverage(i) = coverage(n(i), population(i), round(p * population(i)), margin);
        end
    end
end
end

function c = coverage(n, N, yes, margin)
% Exact chance that the share in a random sample is within the margin.
k = max(0, n - N + yes):min(n, yes);
k = k(abs(k / n - yes / N) <= margin + 1e-12);
c = sum(exp(logComb(yes, k) + logComb(N - yes, n - k) - logComb(N, n)));
end

function y = logComb(a, b)
y = gammaln(a + 1) - gammaln(b + 1) - gammaln(a - b + 1);
end
