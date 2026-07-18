class RomanConverter:
    def __init__(self, number):
        self.number = number

    def to_roman(self):
        values = [1000, 900, 500, 400, 100, 90, 50, 40,
                  10, 9, 5, 4, 1]
        symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL",
                   "X", "IX", "V", "IV", "I"]

        num = self.number
        roman = ""

        for i in range(len(values)):
            while num >= values[i]:
                roman += symbols[i]
                num -= values[i]

        return roman


# Main Program
number = int(input("Enter an integer (1-3999): "))

if 1 <= number <= 3999:
    obj = RomanConverter(number)
    print("Roman Numeral:", obj.to_roman())
else:
    print("Please enter a number between 1 and 3999.")