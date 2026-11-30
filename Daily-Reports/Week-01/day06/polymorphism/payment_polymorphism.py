
class Payment:

    def pay(self, amount):
        print("Payment amount:", amount)


class UPI(Payment):

    def pay(self, amount):
        print("Paid", amount, "using UPI")


class Card(Payment):

    def pay(self, amount):
        print("Paid", amount, "using Card")


class Cash(Payment):

    def pay(self, amount):
        print("Paid", amount, "using Cash")


payments = [UPI(), Card(), Cash()]

for payment in payments:
    payment.pay(1000)
