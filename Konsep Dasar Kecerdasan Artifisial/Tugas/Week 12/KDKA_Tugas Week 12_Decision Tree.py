import math

def entropy(p, n):
    total = p + n
    if total == 0:
        return 0
    result = 0
    for count in [p, n]:
        if count > 0:
            prob = count / total
            result -= prob * math.log2(prob)
    return result

def information_gain(root_p, root_n, subsets):
    
    total = root_p + root_n
    H_root = entropy(root_p, root_n)
    
    remainder = 0
    for p_i, n_i in subsets:
        size_i = p_i + n_i
        remainder += (size_i / total) * entropy(p_i, n_i)
    
    gain = H_root - remainder
    return gain, H_root, remainder

#ini dari soal dilms
v = 3
root_p = 6       
root_n = 6       

subsets = [
    (0, 2),   
    (4, 0),   
    (2, 4),   
]

gain, H_root, remainder = information_gain(root_p, root_n, subsets)

print(f"root H({root_p},{root_n}) = {H_root:.4f}")
for i, (p, n) in enumerate(subsets):
    print(f"subset i={i+1}: H({p},{n}) = {entropy(p,n):.4f}")
print(f"sisa entropu = {remainder:.4f}")
print(f"Nilai = {gain:.4f}")