

# BEGIN
# SET x TO 0, y TO 20
x = 0
y = 20

# REPEAT
while True:
    # SUBTRACT 4 FROM y
    y = y - 4
    
    # ADD 2/y TO x
    x = x + (2 / y)
    
    # UNTIL y IS LESS THAN 6
    if y < 6:
        break

# DISPLAY x
print(f"The final value of x is: {x}")

# END
