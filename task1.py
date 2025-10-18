book_profile = {
"title": "Основи програмування",
"author": "Іван Петренко",
"year": 2023,
"publisher_info": {
    "name": "Наукова думка",
    "city": "Київ"
}}
print(f"1. {book_profile["title"]}, {book_profile["author"]}"
      f"\n2. {book_profile["publisher_info"]["name"]}"
      f"\n3. Книга '{book_profile["title"]}' автора {book_profile["author"]} була видана у місті {book_profile["publisher_info"]["city"]}.")
try: print(f"4. {book_profile["year"]}")
except KeyError: print("4. Рік видання невідомий")

