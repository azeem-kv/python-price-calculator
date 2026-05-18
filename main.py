def calculate_total(price, quantity, flatDiscount=0):
    total = price * quantity
    total -= flatDiscount
    return total


def main():
    price = 100
    quantity = 2

    total = calculate_total(price, quantity, flatDiscount=10)
    print(f"Total amount: {total}")


main()