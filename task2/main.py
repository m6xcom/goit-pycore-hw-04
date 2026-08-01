from pathlib import Path

def get_cats_info(path):
    cats_info = []
    try:
        file_path = Path(path)
        with open(file_path, encoding='utf-8') as file:
            for el in file.readlines():
                cat_obj = {}
                cat_obj["id"], cat_obj["name"], cat_obj["age"] = el.split(",") 
                cats_info.append(cat_obj)
            return cats_info
    except FileNotFoundError:
        print("Файлу за таким шляхом не знайдено")
        return None, None

cats_info = get_cats_info("task2/cats.txt")
if cats_info is not None:
    print(cats_info)
