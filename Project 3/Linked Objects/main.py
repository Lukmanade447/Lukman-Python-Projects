# Step 1: A node that holds one term of the polynomial
class TermNode:
    def __init__(self, term_coefficient, term_exponent):
        self.coefficient = float(term_coefficient)  # e.g., 5.00 in 5.00x^5
        self.exponent = term_exponent               # e.g., 2 in 2.00x^3
        self.next = None                            # Pointer to the next term

    def __eq__(self, comparison_node):
        # Compare coefficient and exponent of two term nodes - Source: Chatgpt
        return (self.coefficient == comparison_node.coefficient and
                self.exponent == comparison_node.exponent)

    def __ne__(self, comparison_node):
        # Return the opposite of __eq__
        return not self.__eq__(comparison_node)

#Class for the full polynomial
class Polynomial:
    def __init__(self, initial_coefficient=None, initial_exponent=None):
        self.head = None  # Points to the first term in the list

        # Optionally add one initial term - Source: Chatgpt
        if initial_coefficient is not None and initial_exponent is not None:
            self.head = TermNode(initial_coefficient, initial_exponent)

    # Convert the polynomial to a string like "3.00x^2 + 2.00x"
    def __str__(self):
        term_strings = []
        current_term_node = self.head

        while current_term_node:
            formatted_coefficient = f"{current_term_node.coefficient:.2f}"
            exponent = current_term_node.exponent

            if exponent == 0:
                term_strings.append(f"{formatted_coefficient}")
            elif exponent == 1:
                term_strings.append(f"{formatted_coefficient}x")
            else:
                term_strings.append(f"{formatted_coefficient}x^{exponent}")

            current_term_node = current_term_node.next

        return " + ".join(term_strings) if term_strings else "0"

    # Add or merge a term into the polynomial in sorted order
    def _insert_term(self, new_coefficient, new_exponent):
        if new_coefficient == 0:
            return

        new_node = TermNode(new_coefficient, new_exponent)

        # List is empty or new term goes first - Source: Chatgpt
        if self.head is None or new_exponent > self.head.exponent:
            new_node.next = self.head
            self.head = new_node
            return

        previous_node = None
        current_node = self.head

        # Traverse to find insertion point
        while current_node and current_node.exponent > new_exponent:
            previous_node = current_node
            current_node = current_node.next

        # Combine with existing term - Source: Chatgpt
        if current_node and current_node.exponent == new_exponent:
            current_node.coefficient += new_coefficient
            if current_node.coefficient == 0:
                # Remove node if coefficient is now 0
                if previous_node:
                    previous_node.next = current_node.next
                else:
                    self.head = current_node.next
        else:
            # Insert new term
            new_node.next = current_node
            if previous_node:
                previous_node.next = new_node
            else:
                self.head = new_node

    # Add two polynomials (returns a new polynomial)
    def __add__(self, other_polynomial):
        result_polynomial = Polynomial()

        # Copy terms from self
        current_term_self = self.head
        while current_term_self:
            result_polynomial._insert_term(current_term_self.coefficient, current_term_self.exponent)
            current_term_self = current_term_self.next

        # Copy terms from the other polynomial - Source: Chatgpt
        current_term_other = other_polynomial.head
        while current_term_other:
            result_polynomial._insert_term(current_term_other.coefficient, current_term_other.exponent)
            current_term_other = current_term_other.next

        return result_polynomial

    # Multiply two polynomials (returns a new polynomial) - Source: Chatgpt
    def __mul__(self, other_polynomial):
        result_polynomial = Polynomial()

        current_term_self = self.head
        while current_term_self:
            current_term_other = other_polynomial.head
            while current_term_other:
                product_coefficient = current_term_self.coefficient * current_term_other.coefficient
                sum_exponent = current_term_self.exponent + current_term_other.exponent
                result_polynomial._insert_term(product_coefficient, sum_exponent)
                current_term_other = current_term_other.next
            current_term_self = current_term_self.next

        return result_polynomial

    # Differentiate the polynomial (returns a new polynomial)
    def differentiate(self):
        result_polynomial = Polynomial()

        current_term = self.head
        while current_term:
            if current_term.exponent != 0:
                derived_coefficient = current_term.coefficient * current_term.exponent
                reduced_exponent = current_term.exponent - 1
                result_polynomial._insert_term(derived_coefficient, reduced_exponent)
            current_term = current_term.next

        return result_polynomial

    # Integrate the polynomial (returns a new polynomial)
    def integrate(self):
        result_polynomial = Polynomial()

        current_term = self.head
        while current_term:
            increased_exponent = current_term.exponent + 1
            integrated_coefficient = current_term.coefficient / increased_exponent
            result_polynomial._insert_term(integrated_coefficient, increased_exponent)
            current_term = current_term.next

        return result_polynomial

    # Check if two polynomials are equal
    def __eq__(self, other_polynomial):
        current_node_self = self.head
        current_node_other = other_polynomial.head

        while current_node_self and current_node_other:
            if current_node_self != current_node_other:
                return False
            current_node_self = current_node_self.next
            current_node_other = current_node_other.next

        return current_node_self is None and current_node_other is None

    def __ne__(self, other_polynomial):
        return not self.__eq__(other_polynomial)


# === Example Tests ===
if __name__ == "__main__":
    poly_p = Polynomial(5, 5)     # Represents 5.00x^5
    poly_q = Polynomial(2, 3)     # Represents 2.00x^3

    poly_sum = poly_p + poly_q    # Expected: 5.00x^5 + 2.00x^3
    print("poly_sum:", poly_sum)

    poly_product = poly_p * poly_sum  # Expected: 25.00x^10 + 10.00x^8
    print("poly_product:", poly_product)

    poly_derivative = poly_product.differentiate()  # Expected: 250.00x^9 + 80.00x^7
    print("poly_derivative:", poly_derivative)

    poly_integral = poly_sum.integrate()  # Expected: 0.83x^6 + 0.50x^4
    print("poly_integral:", poly_integral)
