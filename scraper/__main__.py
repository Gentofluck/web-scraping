from scraper.settings import settings
from scrapy.crawler import CrawlerProcess
from scraper.spiders.spider import ArticleSpider

process = CrawlerProcess(settings=settings)
process.crawl(ArticleSpider)
process.start()
