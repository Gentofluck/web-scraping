import re
import json
from llm import LLM
from read_topic_from_file import read_topic_from_file

class ArticleFilter:
	def __init__(self, llm):
		self.llm = llm
	
	def filter_articles(self, research_topic, articles, max_articles=5, batch_size=20):
		all_filtered_articles = []
		
		for i in range(0, len(articles), batch_size):
			batch = articles[i:i + batch_size]
			filtered_batch = self._process_batch(research_topic, batch, max_articles)
			all_filtered_articles.extend(filtered_batch)
			
		return all_filtered_articles
	
	def _process_batch(self, research_topic, articles, max_articles):
		articles_text = "\n".join([
			f"{i+1}. Тема: {article['title']}. Текст: {article.get('article_text', '')}"
			for i, article in enumerate(articles)
		])
		
		prompt = f"""
			Тема исследования: {research_topic}

			Список статей:
			{articles_text}

			Проанализируй, насколько каждая статья релевантна теме исследования. 

			Верни номера ТОЛЬКО тех статей, которые:
			1. Прямо связаны с темой исследования
			2. Содержат полезную информацию для раскрытия темы
			3. Не являются косвенно связанными или поверхностными

			Критерий строгой релевантности: статья должна содержать существенную информацию по теме исследования, а не просто упоминать ключевые слова.

			Верни только номера строго релевантных статей через запятую. Если таких нет - верни пустую строку. 
			Вероятно будет очень мало статей или не будет вовсе
		"""
		response = self.llm.generate(prompt)
		return self._parse_filtered_articles(response, articles, max_articles)
	
	def _parse_filtered_articles(self, response_text, articles, max_articles):
		numbers = re.findall(r'\d+', response_text)
		filtered_indices = [int(num) - 1 for num in numbers if num.isdigit() and 0 <= int(num) - 1 < len(articles)]
		
		filtered_articles = [articles[i] for i in filtered_indices if i < len(articles)]
		return filtered_articles[:max_articles]

def main():
	with open("output/data.json", "r", encoding="utf-8") as f:
		articles = json.load(f)
	
	research_topic = read_topic_from_file()
	
	llm = LLM()
	filter = ArticleFilter(llm)
	filtered_articles = filter.filter_articles(research_topic, articles, max_articles=10)
	
	with open("output/filtered_articles.json", "w", encoding="utf-8") as f:
		json.dump(filtered_articles, f, ensure_ascii=False, indent=2)
	
	print(f"Отфильтровано {len(filtered_articles)} статей из {len(articles)}")

if __name__ == "__main__":
	main()