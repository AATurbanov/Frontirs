# Вариант 10
import numpy as np


def cosine_similarity(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    if a.ndim != 1 or a.shape != b.shape:
        raise ValueError("Нужны одномерные векторы одинаковой длины")
    
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        raise ValueError("Сходство с нулевым вектором не определено")
    
    return float(np.dot(a, b) / (norm_a * norm_b))

def vector_dists(a, b):
    a = np.array(a, dtype=float)
    b = np.array(b, dtype=float)

    cos_sim = round(cosine_similarity(a, b), 3)
    cos_dist = 1 - cos_sim
    euclid_dist = round(np.linalg.norm(a - b), 3)

    return {'cos_sim': cos_sim, 'cos_dist': cos_dist, 'euclid_dist': euclid_dist}

inp_vec = [[1, 0, 1], [2, 0, 2], [1, -1, 0]]
vectors = []

for i in range(len(inp_vec)):
    vector = {}
    vec = np.array(inp_vec[i], dtype=float)
    
    vector[f'Вектор {i+1}'] = inp_vec[i]
    vector['размерность'] = len(vec)
    vector['модуль'] = round(np.linalg.norm(vec), 3)

    vectors.append(vector)

    print(f'{vector}'.replace("'", '')[1:-1])

print()

vec12 = vector_dists(inp_vec[0], inp_vec[1])
print('Векторы 1 и 2:')
print(' Косинусное сходство:', vec12['cos_sim'])
print(' Косинусное расстояние:', vec12['cos_dist'])
print(' Евклидово расстояние:',vec12['euclid_dist'])

vec13 = vector_dists(inp_vec[0], inp_vec[2])
print('Векторы 1 и 3:')
print(' Косинусное сходство:', vec13['cos_sim'])
print(' Косинусное расстояние:', vec13['cos_dist'])
print(' Евклидово расстояние:',vec13['euclid_dist'])


