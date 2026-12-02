import re
from collections import Counter
from pathlib import Path

all_skills = {"sql", "git", "docker", "django", "fastapi", "flask", "html", "css", 
"javascript", "python", "java", "c++", "c#", "api", "go",
"golang", "react", "typescript", "llm", "rag","postgresql", "mysql"}

file_path = Path(__file__).parent / "vimogu.txt"

try:
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read().lower()
    words = [w for w in re.findall(r"[а-яіїєґa-z'+#]+", text, ) if w in all_skills]
except FileNotFoundError:
    print('файл не знайдено :<')
    exit()

word_counts = Counter(words)
top_10 = word_counts.most_common(10)

for word, count in top_10:
    print(f"{word}: {count}")
