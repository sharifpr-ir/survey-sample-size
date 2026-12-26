%% Survey sample size: is 278 out of 1000 enough?
% How many answers are needed, and what do they give?

population = [50 100 200 500 1000 5000 10000];
[n, info] = surveySampleSize(population);
fprintf('%10s %8s %10s %10s\n', 'people', 'answers', 'margin', 'coverage');
fprintf('%10d %8d %9.2f%% %9.1f%%\n', [population; n; 100*info.margin; 100*info.coverage]);

%% The number stops growing
% From 5000 people on, a larger population needs almost no extra answers.

N = round(logspace(1, 5, 200));
semilogx(N, surveySampleSize(N, 0.05), N, surveySampleSize(N, 0.03), 'LineWidth', 1.5)
grid on
xlabel('People in the population')
ylabel('Answers needed')
legend('margin 5 %', 'margin 3 %', 'Location', 'northwest')

%% What the formula does not do
% It holds for a random sample. If only the interested people answer, more
% answers do not remove the bias.
