# test_classespractice.py
# Author: P
# Purpose: Unit test all classes in classespractice.py

import unittest
from classespractice import Greetings, Calculator, Dog, Introduce, BankAccount


class TestGreetings(unittest.TestCase):
    def test_hello(self):
        g = Greetings("Prashely")
        self.assertEqual(g.hello(), "Hello, Prashely!")


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add(self):
        self.assertEqual(self.calc.add(5, 5), 10)

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(3, 4), 12)

    def test_subtract(self):
        self.assertEqual(self.calc.subtract(10, 5), 5)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calc.divide(5, 0)


class TestDog(unittest.TestCase):
    def test_bark(self):
        dog = Dog("Sibi", 5)
        self.assertEqual(dog.bark(), "Woof! I'm Sibi!")

    def test_birthday(self):
        dog = Dog("Sibi", 5)
        msg = dog.birthday()
        self.assertEqual(dog.age, 6)
        self.assertIn("Happy Birthday", msg)


class TestIntroduce(unittest.TestCase):
    def test_introduce(self):
        p = Introduce("Prashely", 21, "Mokopane")
        self.assertIn("Prashely", p.introduce())
        self.assertIn("Mokopane", p.introduce())


class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.acc = BankAccount("Prashely", 500)

    def test_deposit(self):
        msg = self.acc.deposit(200)
        self.assertEqual(self.acc.balance, 700)
        self.assertIn("New balance: 700", msg)

    def test_withdraw_success(self):
        msg = self.acc.withdraw(100)
        self.assertEqual(self.acc.balance, 400)
        self.assertIn("You withdrew 100", msg)

    def test_withdraw_insufficient(self):
        msg = self.acc.withdraw(1000)
        self.assertEqual(msg, "Insufficient funds!")

    def test_show_balance(self):
        self.assertEqual(self.acc.show_balance(), "Prashely's balance: 500")


if __name__ == "__main__":
    unittest.main()
