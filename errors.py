# Arrow pattern with two for loops

# Upper half of the arrow
for i in range(1, 6):   # 1 to 5
    print("*" * i)

# Lower half of the arrow
for i in range(4, 0, -1):   # 4 down to 1
    print("*" * i)
   # Arrow pattern with two for loops

# Upper half of the arrow
for i in range(1, 6):   # 1 to 5
    print("*" * i)

# Lower half of the arrow
for i in range(4, 0, -1):   # 4 down to 1
    print("*" * i) 
    *
**
***
****
*****
****
***
**
*
# Arrow pattern with one for loop (challenge)

rows = 9  # FIX: NameError — 'rows' must be defined before it's used in range()

midpoint = rows // 2  # OK: derived from rows

for i in range(rows):  # FIX: SyntaxError — missing colon at the end of the for statement
    if i <= midpoint:  # FIX: SyntaxError — missing colon at the end of the if statement
        print("*" * (i + 1))  # FIX: IndentationError — this line must be indented under the if block
    else:  # FIX: SyntaxError — missing colon after 'else'
        print("*" * (rows - i))  # FIX: IndentationError — this line must be indented under the else block
