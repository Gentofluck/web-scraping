import json
import re
from llm import LLM
from read_topic_from_file import read_topic_from_file

class QueryGenerator:
	def __init__(self, llm):
		self.llm = llm
	
	def generate_queries(self, research_topic, num_queries=15):
		prompt = f"""
			Тема исследования: {research_topic}

			Сгенерируй {num_queries} точных поисковых запросов для поиска статей на Habr.com. 
			Запросы должны быть максимально релевантны теме исследования.

			ФОРМАТИРОВАНИЕ:
			- Каждый запрос на отдельной строке
			- Без номеров и точек
			- Без кавычек
			- Только поисковые запросы, без пояснений

			Пример:
			адаптация интерфейсов под поведение пользователей
			персонализация UX на основе анализа поведения
			методы адаптации цифровых интерфейсов

			Запросы:
		"""
	
		generated_text = self.llm.generate(prompt)
		queries = self._parse_ai_output(generated_text)
		
		return queries[:num_queries]

	def _parse_ai_output(self, text):
		lines = text.split("\n")
		queries = []

		for line in lines:
			line = line.strip()
			if not line:
				continue
			

			if (5 < len(line) < 100 and 
				not line.startswith('http') and
				any(char.isalpha() for char in line)):
				queries.append(line)

		return queries


def main():
	RESEARCH_TOPIC = read_topic_from_file()
	NUM_QUERIES = 20
	OUTPUT_FILE = "output/queries.json"

	llm = LLM()
	generator = QueryGenerator(llm)
	queries = generator.generate_queries(RESEARCH_TOPIC, NUM_QUERIES)

	output_data = {
		"research_topic": RESEARCH_TOPIC,
		"queries": queries
	}

	with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
		json.dump(output_data, f, ensure_ascii=False, indent=2)

	print(f"Сгенерировано {NUM_QUERIES} тем")

if __name__ == "__main__":
	main()