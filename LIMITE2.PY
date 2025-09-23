x = 0.5
paso = 0.1
while x < 0.99:
    f = (x**2 - 1)/(x - 1)
    print("x:", round(x, 4), "f(x):", round(f, 4))
    x = x + paso
    paso = paso / 2