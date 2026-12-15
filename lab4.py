# Вариант 10
import numpy as np
import json
import os
from dotenv import load_dotenv
from openai import OpenAI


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

    return cos_sim, cos_dist, euclid_dist

def embed(texts):
    response = client.embeddings.create(
        model=os.environ["EMBEDDING_MODEL"],
        input=texts,
        encoding_format="float"
    )
    items = sorted(response.data, key=lambda item: item.index)
    return [item.embedding for item in items]

inp_vec = [[0, 2, 2], [0, 4, 4], [-1, 2, 1]]

with open("task1_vectors.json", "w", encoding="utf-8") as f:
    json.dump([v for v in inp_vec], f, ensure_ascii=False, indent=2)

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

sim12, dist12, eucl12 = vector_dists(inp_vec[0], inp_vec[1])
print('Векторы 1 и 2:')
print(' Косинусное сходство:', sim12)
print(' Косинусное расстояние:', dist12)
print(' Евклидово расстояние:', eucl12)

sim13, dist13, eucl13  = vector_dists(inp_vec[0], inp_vec[2])
print('Векторы 1 и 3:')
print(' Косинусное сходство:', sim13)
print(' Косинусное расстояние:', dist13)
print(' Евклидово расстояние:', eucl13)


cos_winner = 2 if sim12 > sim13 else 3 if sim13 > sim12 else "оба"
eucl_winner = 2 if eucl12 < eucl13 else 3 if eucl13 < eucl12 else "оба"

if cos_winner == "оба":
    print("Ближе по косинусной мере: оба вектора (результаты совпадают)")
else:
    print(f"Ближе по косинусной мере: вектор {cos_winner}")

if eucl_winner == "оба":
    print("Ближе по евклидову расстоянию: оба вектора (результаты совпадают)")
else:
    print(f"Ближе по евклидову расстоянию: вектор {eucl_winner}")


'''
1. Сколько координат в каждом учебном векторе?
    3
2. Как связаны косинусное сходство и косинусное расстояние?
    расстояние = 1 - сходство
3. Совпали ли ближайшие векторы по двум мерам? Почему результаты могут различаться?
    По косинусу ближе вектор 2, по евклидову расстоянию ближе вектор 3
    Результаты различаются потому, что косинус измеряет только угол
    (направление) и не учитывает длину вектора. Евклидово расстояние учитывает
    и направление, и длину, поэтому ближайшим оказывается вектор 3.
'''

#Task 2

load_dotenv()
client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ["LLM_BASE_URL"],

)

phrases = [
    'Поезд прибывает утром',
    'Прибытие поезда ожидается утром',
    'Поезд отправляется утром'
]
vectors = embed(phrases)
vectors_np = [np.asarray(v, dtype=float) for v in vectors]

for i, (phrase, vec) in enumerate(zip(phrases, vectors_np), start=1):
    print(f"Фраза {i}: {phrase}")
    print(f"Размерность: {len(vec)}")
    print(f"Первые три координаты: {np.round(vec[:3], 3).tolist()}")
    print(f"Модуль вектора {i}: {np.linalg.norm(vec):.3f}")
    print()

records = [
    {"text": text, "embedding": vec.tolist()}
    for text, vec in zip(phrases, vectors_np)
]
with open("task2_vectors.json", "w", encoding="utf-8") as file:
    json.dump(records, file, ensure_ascii=False, indent=2)

#Task 3
print(f'Исходная фраза: {phrases[0]}')
cos_sims = {}
for i in range(1, len(phrases)):
    print(f'Фраза {i}: {phrases[i]}')
    cos_sim = cosine_similarity(vectors[0], vectors[i])
    cos_sims[phrases[i]] = cos_sim
    print(f'Косинусное сходство: {cos_sim:.3f}')
    print(f'Косинусное расстояние: {1 - cos_sim:.3f}\n')


print(f'Ближайшая фраза: {max(cos_sims)}')

#Task 4
request = 'Как узнать номер своего вагона в поезде?'
texts = ['Номер вагона указан в железнодорожном билете рядом с номером места. При посадке его также можно сверить с обозначением на вагоне и спросить проводника. На платформе номера могут располагаться в разном порядке в зависимости от состава. Проводник проверит билет перед посадкой.',
         'Вагонами в разговорной речи иногда называют большое количество чего-либо: например, вагон идей. Это выражение не подскажет номер пассажирского вагона в билете. Фраза подчёркивает, что предложений очень много. В деловом тексте вместо неё можно указать точное количество.',
         'В саду поливают молодые деревья. После полива сотрудники отмечают дату в журнале ухода. Особенно внимательно следят за саженцами в жаркие дни. Записи помогают распределить работу садовников на неделю.'
]

print(f'Запрос: {request}')
req_emb = embed(request)
texts_emb = embed(texts)

cos_sims = {}
for i in range(len(texts)):
    cos_sim = cosine_similarity(req_emb, texts_emb[i])
    cos_sims[texts[i]] = cos_sim

cos_sims = sorted(cos_sims)
for i in cos_sims:
    print((f'{i+1}. Сходство: {cos_sim} — {texts[i]}'))

