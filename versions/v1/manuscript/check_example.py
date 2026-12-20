from itertools import product


def verify(condition, message):
    if not condition:
        raise ValueError(message)


exponents = tuple(index for index in product(range(4), repeat=3) if sum(index) <= 3)
basis = (tuple((0, index) for index in exponents if sum(index) > 0)
         + tuple((1, index) for index in exponents))


def degree(label):
    kind, index = label
    return 4 - sum(index) if kind else sum(index)


def multiply(left, right):
    if left is None or right is None:
        return None
    left_kind, left_index = left
    right_kind, right_index = right
    if left_kind and right_kind:
        return None
    if not left_kind and not right_kind:
        index = tuple(a + b for a, b in zip(left_index, right_index))
        return (0, index) if sum(index) <= 3 else None
    if left_kind:
        left_index, right_index = right_index, left_index
    difference = tuple(b - a for a, b in zip(left_index, right_index))
    return (1, difference) if min(difference) >= 0 else None


zero = (1, (0, 0, 0))
degree_one = tuple(label for label in basis if degree(label) == 1)
square = {multiply(left, right) for left, right in product(degree_one, repeat=2)} - {None}
layers = tuple(sum(degree(label) == level for label in basis) for level in range(1, 5))
verify(layers == (13, 12, 13, 1) and len(basis) == 39, 'Unexpected dimensions')
verify(square == {label for label in basis if degree(label) == 2}, 'Incorrect square')

for left, right in product(basis, repeat=2):
    target = multiply(left, right)
    verify(target == multiply(right, left), 'Noncommutative product')
    if target is not None:
        verify(target in basis and degree(target) == degree(left) + degree(right),
               'Product outside its degree')
for left, middle, right in product(basis, repeat=3):
    verify(multiply(multiply(left, middle), right) == multiply(left, multiply(middle, right)),
           'Nonassociative product')

degree_three = {multiply(left, right) for left, right in product(degree_one, square)} - {None}
verify(degree_three == {label for label in basis if degree(label) == 3}, 'Incorrect cube')
for column in degree_three:
    products = {row: multiply(row, column) for row in degree_one}
    verify(set(products.values()) == {None, zero}, 'Unexpected top-degree pairing')
partners = [row for column in degree_three for row in degree_one if multiply(row, column) == zero]
verify(len(degree_three) == len(degree_one) and set(partners) == set(degree_one)
       and all(sum(multiply(row, column) == zero for row in degree_one) == 1
               for column in degree_three), 'Top-degree pairing is not a permutation matrix')

print('Parameters: m = 3, n = 2.')
print(f'Basis: {len(basis)} labels; positive-degree dimensions: {layers}.')
print(f'Commutativity and grading: {len(basis)**2} basis pairs; '
      f'associativity: {len(basis)**3} basis triples.')
print(f'Dimensions: V = {len(degree_one)}, V^2 = {len(square)}.')
print('The 13-by-13 pairing V x V^3 -> V^4 is a permutation matrix.')
print('Therefore Ann_V(V^2) = 0 and dim(V/Ann_V(V^2)) = 13 > 12 = dim(V^2).')
