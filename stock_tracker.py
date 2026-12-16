# My Stock Portfolio - Indian Stocks
stocks = {"RELIANCE": 2900, "TCS": 4100, "INFY": 1500, "TATA": 950}

print("Nee Stock Portfolio ki Welcome!")
print("Stocks rates:", stocks)
total = 0

while True:
    name = input("Em stock konnav? (aipothe 'done'): ").upper()
    if name == "DONE":
        break
    if name in stocks:
        qty = int(input(f"{name} enni shares unnai? "))
        value = stocks[name] * qty
        total += value
        print(f"{name} value: {value}")
    else:
        print("Aa stock naa list lo ledu!")

print(f"Total nee dabbu: Rs.{total}")
print("Nuvvu rich ayipoyav!")
