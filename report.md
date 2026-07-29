# Project Report - Student Management System

## What I did

I built a student management system in Python. There are a few classes:

**Person**: the base class, has name, national ID and age. I used `super()` in Student to reuse this instead of rewriting everything. I also added a static method to check if a national ID is valid (10 digits), and made age a property so you can't set a negative age by mistake.

**Student**: inherits from Person. Keeps a dictionary of courses and grades for each student. I made `gpa` and `total_units` properties so they get calculated automatically instead of me having to update them by hand every time a grade changes. Student also overrides `__str__` from Person, so printing a Student looks different than printing a plain Person - this is polymorphism.

**Course**: just holds a course's name, code and units.

**SystemManager**: this is the "کلاس مدیریت سیستم آموزشی" from the assignment. It keeps track of all students and courses, lets you register grades, print transcripts, and calls the sorting/stats functions.

## Sorting algorithm

I implemented merge sort. It works by splitting the list in half over and over until you get down to single items (which are already sorted by themselves), then merging pairs back together in sorted order. I made it generic with a `key` function so I could reuse the same sort for GPA, units, or name, just by changing what `key` points to.

Time complexity: O(n log n) in all cases (best, average, worst), because it always splits in half regardless of the input order. This is better than something like bubble sort which is O(n²) in the worst case. The tradeoff is it uses O(n) extra space for the merging step.

## Statistics with NumPy

For the numeric analysis I used NumPy's `mean`, `max`, `min`, and `std` functions on the array of grades. For counting pass/fail I compared the whole array against the passing grade at once (`grades_array >= passing_grade`) which gives back an array of True/False, and then summed it up to get the count.

I made two functions: one that looks at every single grade across all students, and one that looks at each student's overall GPA - these give different numbers since GPA is already a weighted average.

## Running it

```
pip install -r requirements.txt
python project.py
```
