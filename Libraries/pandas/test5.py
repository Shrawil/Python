import pandas as pd

students = pd.DataFrame({
    "sid":  [1, 2, 3, 4],
    "name": ["Aman", "Riya", "Karan", "Sneha"],
    "city": ["Kanpur", "Lucknow", "Delhi", "Lucknow"],
})

marks = pd.DataFrame({
    "sid":     [1, 1, 2, 2, 3, 5],
    "subject": ["Maths", "Python", "Maths", "Python", "Python", "Maths"],
    "score":   [78, 85, 92, 88, 64, 70],
})

# 1. Predict first. In a comment, write how many rows you expect from an inner merge of students and marks on sid. Then run it and check the shape. (Hint: count how many marks rows have a student that exists.)
# I expect only matching data to show up, 4 rows. Nevermind i was wrong Amar and Riya appeared twice
print("Question 1\n", students.merge(marks, on="sid")) 

# 2. Do a left merge with students on the left. Predict the row count first, then print the result. Which student has no marks, and what do you see in their subject and score?
print("Question 2\n", students.merge(marks, how="left", on="sid")) # Aman (2), Riya (2), 3 (1), 4 (1) Total 6
# What is sneha doing here

# 3. Print only the students with no marks. Hint: you used isna() to find missing values in Topic 3.
merged = students.merge(marks, on="sid", how="left")
print("Question 3\n", merged[merged["score"].isna()])

# 4. Now find the marks that belong to no student. Hint: think about which table has to be on the left, and what a left join would leave empty for those rows.
merged = students.merge(marks, on="sid", how="outer")
print("Question 4\n", merged[merged["name"].isna() & merged["score"].notna()])

# 5. Using the inner merge, print the average score per student name.
merge = students.merge(marks, on="sid", how="inner")
print("Question 5\n", merge.groupby("name")["score"].mean())

# 6. Using the same merged table, print the average score per city. This is a single line if you reuse your merge.
print("Question 6\n", merge.groupby("city")["score"].mean())

# 7. Bonus: predict the row count of an outer merge in a comment, then check it with .shape.
# 1(2) 2(2) 3(1) 4(1) 5(1) = 7 rows
merge = students.merge(marks, on="sid", how="outer")
print(merge.shape)