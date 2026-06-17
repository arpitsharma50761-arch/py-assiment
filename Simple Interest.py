def simple_interest(principal, rate=5, time=2):
    si = (principal * rate * time) / 100
    return si

# Positional arguments
print("SI =", simple_interest(1000))

# Keyword arguments
print("SI =", simple_interest(principal=2000, rate=10, time=3))