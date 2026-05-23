from bs4 import BeautifulSoup
html_doc = """
<html>
<head><title>Тестова сторінка</title></head>
<body>
    <p>Перший абзац тексту.</p>
    <p>Другий абзац.</p>
    <h2>Заголовок H2</h2>
    <a href="https://example.com">Перше посилання</a>
</body>
</html>
"""
soup = BeautifulSoup(html_doc, 'html.parser')
# 1
title_tag = soup.title
print("1. Тег title:", title_tag)
# 2
all_p_tags = soup.find_all('p')
print("2. Всі теги <p>:", all_p_tags)
# 3
p_tags_count = len(all_p_tags)
print("3. Кількість тегів <p>:", p_tags_count)
# 4
first_p_text = soup.find('p').get_text()
print("4. Текст першого тегу <p>:", first_p_text)
# 5
first_h2_text_length = len(soup.find('h2').get_text())
print("5. Довжина тексту першого тегу <h2>:", first_h2_text_length)
# 6
first_a_text = soup.find('a').get_text()
print("6. Текст першого тегу <a>:", first_a_text)
# 7
first_a_href = soup.find('a').get('href')
print("7. Href першого тегу <a>:", first_a_href)
print("-" * 50)


import requests
import re

url = "https://python.org/"
response = requests.get(url)
soup_web = BeautifulSoup(response.text, 'html.parser')
# 8
urls_in_li = [a.get('href') for li in soup_web.find_all('li') for a in li.find_all('a', href=True)]
print("8. Кількість знайдених URL у тегах <li>:", len(urls_in_li)) # Виводимо кількість, щоб не засмічувати консоль
# 9
first_four_h2 = soup_web.find_all('h2')[:4]
print("9. Перші чотири теги h2:")
for h2 in first_four_h2: print(" -", h2.text.strip())
# 10
first_ten_a = soup_web.find_all('a')[:10]
print("10. Перші 10 тегів <a> знайдено (виведено лише href):", [a.get('href') for a in first_ten_a])
# 11
headers_list = soup_web.find_all(['h1', 'h2', 'h3'])
print(f"11. Знайдено заголовків (h1, h2, h3): {len(headers_list)}")
# 12
all_text = soup_web.get_text(separator=' ', strip=True)
print(f"12. Довжина всього витягнутого тексту: {len(all_text)} символів")
# 13
all_tag_names = set([tag.name for tag in soup_web.find_all(True)])
print("13. Унікальні імена тегів на сторінці:", all_tag_names)
# 14
html_children = [tag.name for tag in soup_web.html.find_all(recursive=False) if tag.name]
print("14. Теги, вкладені в <html>:", html_children)
# 15
body_descendants_count = len(list(soup_web.body.descendants))
print("15. Кількість нащадків тегу <body>:", body_descendants_count)
# 16
title_node = soup_web.title
print("16. Тег title:", title_node)
print("    Текст title:", title_node.text)
print("    Батько title:", title_node.parent.name) # Виводимо ім'я батька, щоб не друкувати весь <head>
# 17
all_li_tags = soup_web.find_all('li')
print(f"17. Знайдено тегів <li>: {len(all_li_tags)}")
# 18
elements_with_string = soup_web.find_all(string=re.compile("Python"))
print(f"18. Кількість елементів, що містять рядок 'Python': {len(elements_with_string)}")
# 19
elements_with_id = soup_web.find(id="about")
print("19. Елемент з id='about' знайдено:", elements_with_id is not None)
print("-" * 50)

html_manipulation = """
<html><body>
    <div id="container" class="wrapper">
        <p class="text-class" data-custom="value1">Текст 1</p>
        <p class="text-class">Текст 2</p>
        <a href="https://test.com">Посилання</a>
    </div>
</body></html>
"""
soup_mod = BeautifulSoup(html_manipulation, 'html.parser')
# 20
tag_by_attr = soup_mod.find(attrs={"data-custom": "value1"})
print("20. За атрибутом data-custom:", tag_by_attr)
# 21
nested_tags = soup_mod.find('div').find_all('p')
print("21. Вкладені теги <p> у <div>:", nested_tags)
# 22
tags_by_class = soup_mod.find_all(class_="text-class")
print("22. Теги з класом 'text-class':", len(tags_by_class))
# 23
p_to_change = soup_mod.find('p')
p_to_change.string = "Змінений текст"
print("23. Змінено вміст тегу:", p_to_change)
# 24
p_to_append = soup_mod.find_all('p')[1]
p_to_append.append(" + Доданий вміст")
print("24. Після додавання:", p_to_append)
# 25
a_tag = soup_mod.find('a')
a_tag.insert(0, "Нове ") # Вставляємо на позицію 0 (перед існуючим текстом)
print("25. Після insert:", a_tag)
# 26
new_tag_before = soup_mod.new_tag("h1")
new_tag_before.string = "Заголовок перед div"
soup_mod.find('div').insert_before(new_tag_before)
# 27
new_tag_after = soup_mod.new_tag("hr")
soup_mod.find('div').insert_after(new_tag_after)
print("26 та 27. Вставка before/after виконана.")
# 28
tag_to_clear = soup_mod.find('a')
tag_to_clear.clear()
print("28. Вміст тегу видалено (clear):", tag_to_clear)
# 29
extracted_tag = soup_mod.find('h1').extract()
print("29. Вилучено тег:", extracted_tag)
# 30
soup_mod.find('hr').decompose()
print("30. Тег <hr> повністю знищено (decompose).")
# 31
tag_to_replace = soup_mod.find('p')
replacement_tag = soup_mod.new_tag("span")
replacement_tag.string = "Замінено на span"
tag_to_replace.replace_with(replacement_tag)
print("31. Тег замінено (replace_with):", replacement_tag)
# 32
span_to_wrap = soup_mod.find('span')
wrapper = soup_mod.new_tag("section")
span_to_wrap.wrap(wrapper)
print("32. Елемент обгорнуто (wrap):", span_to_wrap.parent)
# 33
section_tag = soup_mod.find('section')
section_tag.unwrap()
print("33. Обгортку знято (unwrap), залишився:", soup_mod.find('span'))