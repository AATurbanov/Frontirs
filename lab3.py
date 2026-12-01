import os
from dotenv import load_dotenv
from openai import OpenAI
import json
from pathlib import Path
import time

load_dotenv('Frontirs/.env')

api_key = os.environ["LLM_API_KEY"]
base_url = os.environ["LLM_BASE_URL"]
model_name = os.environ["LLM_MODEL"]

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)
'''
1. Зачем в этой работе нужен .env?
    В .env безопасно хранятся настройки и секретные данные

2. Чем LLM_BASE_URL отличается от LLM_MODEL?
    LLM_BASE_URL это адрес сервера
    LLM_MODEL это имя модели

3. Почему API-ключ нельзя прикладывать к сдаче?
    Если посторонний человек получит ключ, он сможет отправлять запросы от
    вашего имени или исчерпать выделенные вам ограничения.
'''

instructions = "Отвечай по-русски ровно одним коротким предложением"
user_input = "Что такое функция в Python?"

response = client.responses.create(
    model=model_name,
    instructions=instructions,
    input=user_input
)

answer = response.output_text

output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

response_path = output_dir / "first_answer.txt"

with open(response_path, "w", encoding="utf-8") as file:
    file.write(answer)


'''
1. Что задаёт параметр instructions?
    Общие правила для ответа модели

2. Что передаёт параметр input?
    Вопрос или данные для обработки

3. Какой метод отправляет запрос?
    client.responses.create()

4. В каком поле находится готовый текст?
    response.output_text
'''
output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

response_path = output_dir / "timing_report.json"

questions = ['Какие цифры есть в двоичной системе?', 'Как записать число два в двоичной системе?', 'Зачем компьютеру двоичная система?']

times = []
responses = []

for question in questions:

    started_at = time.perf_counter()
    response = client.responses.create(
        model=model_name,
        instructions="Отвечай кратко по-русски.",
        input=question,
    )
    elapsed_seconds = time.perf_counter() - started_at

    times.append(elapsed_seconds)

    saved_response = {
        "text": response.output_text,
        "time": elapsed_seconds,
    }
    responses.append(saved_response)

average_seconds = sum(times) / len(times)

responses.append({'average_seconds' : average_seconds})

with open(response_path, "w", encoding="utf-8") as file:
    
    json.dump(
        responses,
        file,
        ensure_ascii=False,
        indent=2,
    )

print(response.id)
print(response.status)

if response.usage is None:
    print("Сервер не вернул сведения о токенах")

else:
    print("Входные токены:", response.usage.input_tokens)
    print("Выходные токены:", response.usage.output_tokens)
    print("Всего токенов:", response.usage.total_tokens)

'''
1. Какой участок программы измеряет perf_counter() в вашем решении?
    Время вызова client.responses.create()

2. Какие три времени вы получили и как вычислили среднее?
    1) 0.7656477020000239
    2) 0.8391052329998274
    3) 17.03082612000071
    average_seconds = sum(times) / len(times)

3. Где находятся входные, выходные и общие токены?
    response.usage

4. Что означает статус вашего ответа?

'''

