class Roman:
    def __init__(self):
        self.map = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),  (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]

    def to_roman(self, n):
        result = ""
        for value, symbol in self.map:
            while n >= value:
                result += symbol
                n -= value
        return result

r = Roman()
print(r.to_roman(67))    
print(r.to_roman(19))  
