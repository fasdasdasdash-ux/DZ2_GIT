def parse_recipes(file_path):
    cook_book = {}
    
    file = open(file_path, 'r', encoding='utf-8')
    lines = []
    for line in file:
        line = line.strip()
        lines.append(line)
    file.close()
    
    i = 0
    while i < len(lines):
        if lines[i] == '':
            i = i + 1
            continue
        
        dish_name = lines[i]
        i = i + 1
        
        if i >= len(lines):
            break
        
        ingredients_count = int(lines[i])
        i = i + 1
        
        ingredients = []
        count = 0
        while count < ingredients_count:
            if i >= len(lines) or lines[i] == '':
                break
            
            parts = lines[i].split('|')
            ingredient_name = parts[0].strip()
            quantity = parts[1].strip()
            measure = parts[2].strip()
            
            if quantity.isdigit():
                quantity = int(quantity)
            else:
                quantity = float(quantity)
            
            ingredient = {
                'ingredient_name': ingredient_name,
                'quantity': quantity,
                'measure': measure
            }
            ingredients.append(ingredient)
            
            i = i + 1
            count = count + 1
        
        if ingredients:
            cook_book[dish_name] = ingredients
    
    return cook_book


file_path = 'recipes.txt'
cook_book = parse_recipes(file_path)

for dish in cook_book:
    print(dish + ':')
    ingredients = cook_book[dish]
    for ingredient in ingredients:
        print('  ' + str(ingredient))
    print()