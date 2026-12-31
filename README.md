# Survey Sample Size

How many answers does a survey need? Small functions in Python and MATLAB for the Cochran and the Krejcie and Morgan formulas, with an exact check of what the answer is worth. No extra package or toolbox.

[راهنمای فارسی](#راهنمای-فارسی)

## Answers needed at 95 % confidence

| People in the population | margin 3 % | margin 5 % | margin 7 % | margin 10 % | Krejcie and Morgan |
|---|---|---|---|---|---|
| 50 | 48 | 45 | 40 | 34 | 44 |
| 100 | 92 | 80 | 67 | 50 | 80 |
| 200 | 169 | 132 | 100 | 66 | 132 |
| 300 | 235 | 169 | 119 | 73 | 169 |
| 500 | 341 | 218 | 142 | 81 | 217 |
| 1000 | 517 | 278 | 165 | 88 | 278 |
| 2000 | 697 | 323 | 179 | 92 | 322 |
| 5000 | 880 | 357 | 189 | 95 | 357 |
| 10000 | 965 | 370 | 193 | 96 | 370 |
| 100000 | 1056 | 383 | 196 | 96 | 383 |

The two formulas are the same at a 5 % margin. They differ by one in some rows because Krejcie and Morgan round to the nearest number and Cochran is rounded up here.

## Python

```bash
pip install survey-sample-size
```

```python
from sample_size import cochran, invitations, allocate, coverage

cochran(1000)                                       # 278
invitations(278, response_rate=0.4)                 # 695
allocate(278, {"BSc": 620, "MSc": 290, "PhD": 90})  # {'BSc': 172, 'MSc': 81, 'PhD': 25}
coverage(278, population=1000, yes=500)             # 0.943
```

`for_mean(sd, margin)` is for an average instead of a share. `margin_of_error(n, population)` works backwards from the answers you have.

```bash
python sample_size.py   # writes table.csv
python -m unittest
```

## MATLAB

```matlab
cd matlab
[n, info] = surveySampleSize(1000)   % n = 278, info.coverage = 0.943
surveySampleSizeExample
runTests
```

## Is "95 %" really 95 %?

`coverage` counts every possible sample exactly. With 278 answers out of 1000 and a true share of 50 %, the result lands within 5 points in 94.3 % of random samples. The formula uses a smooth curve, but people come in whole numbers, so the exact value moves a little around 95 %.

## What the formula cannot do

- It holds for a **random** sample. If mostly one kind of person answers, more answers do not remove the bias, and `invitations` does not either.
- It is for one share or one mean. Comparing groups, regression and structural equation models need a power analysis.
- p = 0.5 is the safe choice when you do not know the share.

## References

- W. G. Cochran, *Sampling Techniques*, 3rd ed., Wiley, 1977.
- R. V. Krejcie and D. W. Morgan, "Determining sample size for research activities", *Educational and Psychological Measurement* 30, 607-610, 1970.

<div dir="rtl">

## راهنمای فارسی

این ابزار می‌گوید برای پرسشنامه پایان‌نامه چند پاسخ لازم دارید. جدول بالا برای بیشتر کارها کافی است.

۱. تعداد کل افراد جامعه را پیدا کنید و ردیف نزدیک به آن را در جدول ببینید. خطای ۵ درصد انتخاب رایج است.

۲. چون همه جواب نمی‌دهند، تعداد دعوت را بیشتر بگیرید. اگر از هر ده نفر چهار نفر جواب بدهد، برای ۲۷۸ پاسخ باید ۶۹۵ نفر را دعوت کنید.

۳. اگر جامعه چند گروه دارد، نمونه را به نسبت اندازه گروه‌ها تقسیم کنید. تابع `allocate` همین کار را می‌کند.

۴. در متن پایان‌نامه این چهار عدد را بنویسید: اندازه جامعه، خطا، سطح اطمینان و مقدار p. نام فرمول و منبع آن را هم بیاورید.

فرمول فقط برای نمونه تصادفی درست است. اگر پرسشنامه را فقط در یک گروه تلگرامی بگذارید، زیاد کردن پاسخ‌ها خطای انتخاب را از بین نمی‌برد.

اگر نمی‌خواهید کد اجرا کنید، [ماشین حساب حجم نمونه](https://sharifpr.ir/محاسبه-حجم-نمونه/) همین محاسبه را در مرورگر انجام می‌دهد. این مجموعه را تیم شریف پروژه ساخته و استفاده از آن آزاد است (مجوز MIT).

</div>
