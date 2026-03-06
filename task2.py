def get_cats_info(path):
    try:
        cats = []
        with open(path, encoding='utf-8') as f:
            for line in f:
                cat_id, name, age = line.strip().split(',')
                cats.append({"id": cat_id, "name": name, "age": age})
        return cats
    except FileNotFoundError:
        return []   
cats_info = get_cats_info("cats_file.txt") 
print(cats_info)        