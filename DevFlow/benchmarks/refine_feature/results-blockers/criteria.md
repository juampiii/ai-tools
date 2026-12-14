# Criteria, fixed before running

Change under test: the checklist separates blocking gaps from minor ones. Only blocking gaps
keep a story from being ready; minor ones are written in the story as open questions.

Variants: `graphnew` (with the change), `graphold` (commit 19a9295) and `skill` (installed
skill). Six scenarios written after the change was designed (`holdout3` to `holdout8`), three
runs each. None of them was used to write the prompt.

Comparisons use the paired bootstrap of `verdict.py`.

The change is a success only if, for `graphnew` against `graphold`:

1. **Ready rate** is higher and the 95 % interval excludes zero.
2. **Coverage** does not drop: the mean is not more than 0.05 lower and the interval is not
   entirely below zero.
3. **Invented rules** do not grow: the mean is not more than 0.5 higher and the interval is
   not entirely above zero.
4. **Completeness** score of the judge: the interval is not entirely below zero.

`graphnew` against `skill` is reported, not part of the success criteria.
