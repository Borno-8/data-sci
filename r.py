p = ("Pasta Arrabita", "Italian", 20, "Medium")
b = ("Vege Burrito", "Mexican", 45,"Hard")
a_r = (p, b)
print("Recipe 1 -", p)

print("Name -", p[0],"| Level:", p[-1])
print("Burrito time -", a_r[1][2])
print("Cuisine and minutes:", p[1:3])

print("Pasta card:")
for detail in p:
    print(" -", detail)

p_l = ["tomato", "garlic", "Olive oil", "Chilli", "Pasta", "Garlic"]
b_i = {"rice", "oregano", "garlic", "onion", "tomato", "spices"}
p_i = set (p_l)
print("Pasta items -", len(p_i), sorted(p_i))

e = input("Add one ingredient to the pasta - ")
p_i.add(e)
p_i.discard("chilli")
p_i.discard("basil")
print("Updated pasta items -", sorted(p_i))

e_i = p_i.union(b_i)
s = p_i.intersection(b_i)
o_p = p_i.difference(b_i)
n_s = p_i.symmetric_difference(b_i)
print("Every Item -", sorted(e_i))
print("Shared -", sorted(s))
print("Only pasta -", sorted(o_p))
print("Not hared -", sorted(n_s))

print("Is garlic in pasta?", "garlic" in p_i)
print("Empty braces make a:", type({}).__name__, "| set() make a:", type(set()).__name__)
print("Shared with an empty set -", p_i.intersection(set()))