#Part 1
class Progression:

    def __init__(self, start=0):
        self._current = start

    def _advance(self):
        self._current += 1

    def __next__(self):
        if self._current is None:
            raise StopIteration()
        else:
            answer = self._current
            self._advance()
            return answer

    def __iter__(self):
        return self

    def print_progression(self, n):
        print(' '.join(str(next(self)) for value in range(n)))


class ArithmeticProgression(Progression):

    def __init__(self, increment=1, start=0):
        super().__init__(start)
        self._increment = increment

    def _advance(self):
        self._current += self._increment

class GeometricProgression(Progression):

    def __init__(self, base=2, start=1):
        super().__init__(start)
        self._base = base

    def _advance(self):
        self._current *= self._base

class FibonacciProgression(Progression):

    def __init__(self, first=0, second=1):
        super().__init__(first)
        self._prev = second - first

    def _advance(self):
        temp = self._prev
        self._prev = self._current
        self._current = temp + self._prev

#Part 2
# Arithmetic Progression
arithmetic = ArithmeticProgression(increment=2, start=3)
print("Arithmetic Progression:")
arithmetic.print_progression(10)


class GeometricProgression(Progression):

    def __init__(self, base=2, start=1):
        super().__init__(start)
        self._base = base

    def _advance(self):
        self._current *= self._base

#Script to verify Geometric Progression
r = float(input("Enter the common ratio (r) for the Geometric Progression: "))
if -1 < r < 1 and r != 0:
        geometric = GeometricProgression(base=r, start=1)
        #create a function that sum each geometric progression answer
        def get_sum(self):
            return self._sum  # Return the current sum of terms

        def add_to_sum(self):
            self._sum += self._current  # Add the current term to the sum

        def cummulate_geometric_terms(self):
            self._current < start / (1 - r)


            # Run until we get very close to the target sum
            #while abs(target_sum + n) < 0.00001:
               # break
else:
    print("Invalid ratio. Make sure ratio is between -1 < r < 1 and r != 0.")
geometric.print_progression(10)



#Part 3
import matplotlib.pyplot as plt
from collections import Counter


def fibonacci_sequence():
    fibonacci_progression = FibonacciProgression(first=0, second=1)

    #Code reference from Chatgpt
    fibonacci_numbers = [next(fibonacci_progression) for _ in range(500)]

    first_digits = [str(num)[0] for num in fibonacci_numbers if num != 0]



plt.bar(digits, counts)
plt.xlabel("First Digit")
plt.ylabel("Count")
plt.show()
fibonacci_sequence()