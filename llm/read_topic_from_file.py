def read_topic_from_file(filename="topic.txt"):
	with open(filename, "r", encoding="utf-8") as f:
		topic = f.read().strip()
	return topic