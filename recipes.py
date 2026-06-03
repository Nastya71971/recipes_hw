class Ingredient:
    def __init__(self, name, quantity, unit):
        self.name = name
        self.quantity = quantity
        self.unit = unit
    @property
    def quantity(self):
        return self._quantity
    @quantity.setter
    def quantity(self, value):
        if value<=0:
            raise ValueError("Количество должно быть положительным")
        self._quantity=float(value)
    def __str__(self):
        return self.name+": "+str(self.quantity)+" "+self.unit
    def __repr__(self):
        return "Ingredient('"+self.name+"', "+str(self.quantity)+", '"+self.unit+"')"
    def __eq__(self, other):
        return self.name == other.name and self.unit == other.unit   

class Recipe:
    def __init__(self, title, ingredients=None):
        self.title = title
        if ingredients is None:
            self.ingredients = []
        else:
            self.ingredients=ingredients
    def add_ingredient(self, ingredient):
        for current_ingredient in self.ingredients:
            if current_ingredient==ingredient:
                current_ingredient.quantity = current_ingredient.quantity+ingredient.quantity
                return
        self.ingredients.append(ingredient)

    @staticmethod
    def is_valid_ratio(ratio):
        return (type(ratio) == int or type(ratio) == float) and ratio>0
    def scale(self, ratio):
        if not Recipe.is_valid_ratio(ratio):
            raise ValueError("Коэффициент должен быть положительным")
        new_ingredients = []
        for ingredient in self.ingredients:
            new_ingredient = Ingredient(ingredient.name, ingredient.quantity*ratio, ingredient.unit)
            new_ingredients.append(new_ingredient)
        return Recipe(self.title, new_ingredients)
    def __len__(self):
        return len(self.ingredients)
    def __str__(self):
        result = self.title + "\n"
        for ingredient in self.ingredients:
            result = result+str(ingredient)+"\n"
        return result   
    
class ShoppingList:
    def __init__(self):
        self._items = []
    def add_recipe(self, recipe, portions):
        if portions<=0:
            raise ValueError("Количество порций должно быть положительным")
        scaled_recipe = recipe.scale(portions)
        for ingredient in scaled_recipe.ingredients:
            self._items.append((ingredient, recipe.title))

    def remove_recipe(self, title):
        new_items = []
        for item in self._items:
            ingredient=item[0]
            recipe_title=item[1]
            if recipe_title!=title:
                new_items.append((ingredient, recipe_title))

        self._items = new_items
    def get_list(self):
        result_dict = {}
        for item in self._items:
            ingredient = item[0]
            key = (ingredient.name, ingredient.unit)
            if key in result_dict:
                result_dict[key] = result_dict[key]+ingredient.quantity
            else:
                result_dict[key] = ingredient.quantity
        result = []
        for key in result_dict:
            name = key[0]
            unit = key[1]
            quantity = result_dict[key]
            result.append(Ingredient(name, quantity, unit))
        for i in range(len(result)):
            for j in range(i + 1, len(result)):
                if result[i].name > result[j].name:
                    temp = result[i]
                    result[i] = result[j]
                    result[j] = temp
        return result
    def __add__(self, other):
        new_list = ShoppingList()
        for item in self._items:
            new_list._items.append(item)
        for item in other._items:
            new_list._items.append(item)
        return new_list   
    
class DietaryRecipe(Recipe):
    def __init__(self, title, diet_type, ingredients=None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type
    def scale(self, ratio):
        scaled_recipe = super().scale(ratio)
        return DietaryRecipe(self.title, self.diet_type, scaled_recipe.ingredients)
    def __str__(self):
        return "["+self.diet_type+"] "+super().__str__()        