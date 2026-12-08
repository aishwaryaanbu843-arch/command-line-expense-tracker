# Design notes

## Structure

- [ ] Small functions with one job each; main() only reads arguments and prints.
- [ ] No input() calls inside the functions you test.
- [ ] Use a constant for the file name and the list of categories.

## Bad input

- [ ] Empty, text, zero and negative amounts give a clear message, not a traceback.
- [ ] Dates in the wrong format are explained ("use YYYY-MM-DD").
- [ ] A missing file means "no expenses yet".

## Extras (optional)

- [ ] Edit or delete an expense by line number.
- [ ] Export a month to a new CSV.
- [ ] A budget per category with a warning.
