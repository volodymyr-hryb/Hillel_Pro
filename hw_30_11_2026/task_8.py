from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass


class BasicPayment(Payment):
    def __init__(self, amount, description="Базовий платіж"):
        self.amount = amount
        self.description = description

    def get_amount(self):
        return self.amount

    def get_description(self):
        return self.description

    def process(self):
        print(f"Платіж у розмірі {self.amount} проведено.")


class PaymentDecorator(Payment):
    def __init__(self, payment: Payment):
        self.payment = payment

    def get_amount(self):
        return self.payment.get_amount()

    def get_description(self):
        return self.payment.get_description()

    def process(self):
        return self.payment.process()


class CommissionDecorator(PaymentDecorator):

    def get_amount(self):
        return super().get_amount() * 1.02

    def get_description(self):
        return f"{super().get_description()} + комісія 2%"


class TaxDecorator(PaymentDecorator):

    def get_amount(self):
        return super().get_amount() + (super().get_amount() / 20)

    def get_description(self):
        return f"{super().get_description()} + податок 5%"


class InsuranceDecorator(PaymentDecorator):

    def get_amount(self):
        return super().get_amount() + 20

    def get_description(self):
        return f"{super().get_description()} + вартість страхування 20 грн."


class LoggingDecorator(PaymentDecorator):

    def process(self):
        print("Початок обробки платежу...")
        super().process()
        print("Платіж оброблено.")


class NotificationDecorator(PaymentDecorator):

    def process(self):
        super().process()
        print(f"Повідомлення: платіж на суму {self.get_amount():.2f} грн успішно виконано.")


if __name__ == "__main__":
    print("=== ВАРІАНТ 1: Комісія -> Податок -> Страхування -> Логування -> Повідомлення ===")
    payment1 = BasicPayment(1000)
    payment1 = CommissionDecorator(payment1)
    payment1 = TaxDecorator(payment1)
    payment1 = InsuranceDecorator(payment1)
    payment1 = LoggingDecorator(payment1)
    payment1 = NotificationDecorator(payment1)

    print(f"Опис: {payment1.get_description()}")
    print(f"Кінцева сума: {payment1.get_amount():.2f} грн")
    payment1.process()

    print("\n=== ВАРІАНТ 2: Страхування -> Податок -> Комісія -> Логування -> Повідомлення ===")
    payment2 = BasicPayment(1000)
    payment2 = InsuranceDecorator(payment2)
    payment2 = TaxDecorator(payment2)
    payment2 = CommissionDecorator(payment2)
    payment2 = LoggingDecorator(payment2)
    payment2 = NotificationDecorator(payment2)

    print(f"Опис: {payment2.get_description()}")
    print(f"Кінцева сума: {payment2.get_amount():.2f} грн")
    payment2.process()