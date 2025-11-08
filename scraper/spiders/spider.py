import scrapy
import json

class ArticleSpider(scrapy.Spider):
	name = "habr"
	allowed_domains = ["habr.com"]
	
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.search_queries = self.load_queries()
		self.start_urls = self.build_start_urls()

	def load_queries(self):
		with open("output/queries.json", "r", encoding="utf-8") as f:
			data = json.load(f)
			
		return data["queries"]

	def build_start_urls(self):
		urls = []

		for query in self.search_queries:
			url = f"https://habr.com/ru/search/?q={query}"
			urls.append(url)

		return urls

	def parse(self, response):
		article_links = response.css("h2.tm-title a::attr(href)").getall()

		for link in article_links:
			yield response.follow(link, self.parse_article)

		next_page = response.css("a.tm-pagination__page[href*='page']::attr(href)").get()
		if next_page:
			yield response.follow(next_page, self.parse)

	def parse_article(self, response):
		print ("Parse url: "+ response.url)
		title = response.xpath("string(//h1)").get()
		author = response.css(".tm-article-presenter__header .tm-article-snippet__meta-container a.tm-user-info__username::text").get()
		article_text = response.css(".article-formatted-body ::text").getall()
		article_text = ' '.join(article_text)[:1000]

		yield {
			"url": response.url,
			"title": title.strip() if title else "",
			"author": author.strip() if author else "",
			"article_text": article_text
		}