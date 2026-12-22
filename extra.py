#19. Calculate simple interest.
#20. Calculate compound interest.

def simple_intrest(a,ip,t):
    ia = (a*ip*t)/100
    print(f"By the end of {t} year with (simple) intrest of {ip}%, Total Amount = {ia+a}")

def compound_intrest(a,ip,t):
    ia = a * (1 + ip/100) ** t - a
    print(f"By the end of {t} year with (compound) intrest of {ip}%, Total Amount = {ia+a}")

print("--- INTEREST CALCULATER ---")
a = int(input("Enter starting amount/principle amount:"))
ip = int(input("Enter Intrest percentage:"))
t = int(input("Enter total time/term (in years):"))

print()
print("1) Simple Intrest")
print("2) Compound Intrest")
c = int(input("Enter your choice (1/2):"))

if c == 1:
    simple_intrest(a,ip,t)
elif c == 2:
    compound_intrest(a,ip,t)
else:
    print("Invalis Input")