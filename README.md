# FPL20: Pandas Filtering and Sorting

Reads `n` student records (`name marks attendance`) into a Pandas DataFrame. A student is eligible if marks >= 60 and attendance >= 75. Eligible students are sorted by marks (descending), then name (alphabetical), and printed with the total count. If nobody qualifies, it prints `No Eligible Students`.

Run: `python student_filter.py`

## Sample 1 (eligible students)

Input:
```
5
Aman 85 90
Riya 72 80
Karan 55 85
Neha 91 70
Sahil 60 75
```

Output:
```
 Name Marks Attendance
 Aman    85         90
 Riya    72         80
Sahil    60         75
Total Eligible: 3
```

## Sample 2 (no eligible students)

Input:
```
4
Rohit 45 90
Meera 70 60
Dev 59 80
Isha 80 74
```

Output:
```
No Eligible Students
```

## Sample 3 (tied marks)

Input:
```
6
Zoya 80 85
Aarav 80 90
Mohit 80 75
Tina 75 95
Veer 75 80
Lata 62 50
```

Output:
```
 Name Marks Attendance
Aarav    80         90
Mohit    80         75
 Zoya    80         85
 Tina    75         95
 Veer    75         80
Total Eligible: 5
```
