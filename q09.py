from math import gcd

class Fraction:

    def __init__(self, num: int, den: int = 1):
        if den == 0:
            raise ZeroDivisionError("Denominator cannot be zero")
        
        if den < 0:
            num = -num
            den = -den
        
        g=gcd(num,den)
        self.num=num//g
        self.den=den//g
    
    
    def __str__(self):
        return f"{self.num}/{self.den}" if self.den != 1 else str(self.num)

    
    def __add__(self, other):
        
        if self.den == other.den:
             return Fraction(self.num + other.num, self.den)
        elif other.den == 1:
            return Fraction(self.num + other.num * self.den, self.den)
        elif self.den == 1:
            return Fraction(self.num * other.den + other.num, other.den)
        else:
             return Fraction(self.num * other.den + other.num * self.den, self.den * other.den)


    def __sub__(self, other):
        neg_other = Fraction(-other.num, other.den)
        return self + neg_other


    def __mul__(self, other):
        return Fraction(self.num * other.num, self.den * other.den)
        

    def __truediv__(self, other):
        if other.num == 0:
           raise ZeroDivisionError("division by zero")
        inverse = Fraction(other.den, other.num)
        return self * inverse
    
a = Fraction(3, 4)
b = Fraction(1,2)
c = Fraction(5) 
print(a + b)  
print(a + c)
print(c/a)
print(b*c)
print(c-a) 
print(a-c) 



