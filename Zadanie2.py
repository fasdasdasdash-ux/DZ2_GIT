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


def get_shop_list_by_dishes(dishes, person_count):
    cook_book = parse_recipes('recipes.txt')
    shop_list = {}
    
    for dish_name in dishes:
        if dish_name in cook_book:
            ingredients = cook_book[dish_name]
            for ingredient in ingredients:
                ingredient_name = ingredient['ingredient_name']
                quantity = ingredient['quantity'] * person_count
                measure = ingredient['measure']
                
                if ingredient_name in shop_list:
                    shop_list[ingredient_name]['quantity'] = shop_list[ingredient_name]['quantity'] + quantity
                else:
                    shop_list[ingredient_name] = {'measure': measure, 'quantity': quantity}
    
    return shop_list


file_path = 'recipes.txt'
cook_book = parse_recipes(file_path)

print('Словарь cook_book:')
for dish in cook_book:
    print(dish + ':')
    ingredients = cook_book[dish]
    for ingredient in ingredients:
        print('  ' + str(ingredient))
    print()

print('=' * 50)
print('Список покупок для блюд "Запеченный картофель" и "Омлет" на 2 персоны:')
print()

result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)

for ingredient_name in result:
    info = result[ingredient_name]
    print(ingredient_name + ': ' + str(info))