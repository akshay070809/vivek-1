# Sum digits of a two-digit number
n = input("Enter a two-digit number: ").strip()
if n.startswith('-'):
    n = n[1:]
if not n.isdigit() or len(n) != 2:
    print("Error: please enter exactly two digits (e.g. 34).")
else:
    total = sum(int(d) for d in n)
    print("Sum of digits:", total)
