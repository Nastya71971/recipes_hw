import pytest

from recipes import Ingredient, Recipe, ShoppingList, DietaryRecipe
def test_ingredient_creation():
    ingredient = Ingredient("Мука", 500, "г")
    assert ingredient.name=="Мука"
    assert ingredient.quantity==500.0
    assert ingredient.unit=="г"
def test_ingredient_str():
    ingredient = Ingredient("Мука", 500, "г")
    assert str(ingredient)=="Мука: 500.0 г"
def test_ingredient_eq():
    ingredient1 = Ingredient("Мука", 500, "г")
    ingredient2 = Ingredient("Мука", 100, "г")
    ingredient3 = Ingredient("Сахар", 500, "г")
    ingredient4 = Ingredient("Мука", 500, "кг")
    assert ingredient1==ingredient2
    assert ingredient1!=ingredient3
    assert ingredient1!=ingredient4
def test_create_recipe():
    ingredient = Ingredient("Мука", 500, "г")
    recipe = Recipe("Пицца", [ingredient])
    assert recipe.title == "Пицца"
    assert recipe.ingredients == [ingredient]

def test_add_ingredient():
    recipe = Recipe("Пицца")
    ingredient = Ingredient("Мука", 500, "г")
    recipe.add_ingredient(ingredient)
    assert len(recipe.ingredients) == 1
    assert recipe.ingredients[0].name == "Мука"

def test_add_same_ingredient():
    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe.add_ingredient(Ingredient("Мука", 100, "г"))
    assert len(recipe.ingredients) == 1
    assert recipe.ingredients[0].quantity == 600.0

def test_scale_recipe():
    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    new_recipe = recipe.scale(2)
    assert new_recipe is not recipe
    assert new_recipe.ingredients[0].quantity == 1000.0
    assert recipe.ingredients[0].quantity == 500.0

def test_scale_bad_ratio():
    recipe = Recipe("Пицца")
    with pytest.raises(ValueError):
        recipe.scale(0)

def test_len_recipe():
    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe.add_ingredient(Ingredient("Вода", 200, "мл"))
    assert len(recipe) == 2

def test_add_recipe_to_shopping_list():
    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    shopping_list = ShoppingList()
    shopping_list.add_recipe(recipe, 2)
    result = shopping_list.get_list()
    assert len(result) == 1
    assert result[0].name == "Мука"
    assert result[0].quantity == 1000.0

def test_add_recipe_bad_portions():
    recipe = Recipe("Пицца")
    shopping_list = ShoppingList()
    with pytest.raises(ValueError):
        shopping_list.add_recipe(recipe, 0)

def test_remove_recipe():
    recipe1 = Recipe("Пицца")
    recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe2 = Recipe("Пирог")
    recipe2.add_ingredient(Ingredient("Сахар", 200, "г"))
    shopping_list = ShoppingList()
    shopping_list.add_recipe(recipe1, 1)
    shopping_list.add_recipe(recipe2, 1)
    shopping_list.remove_recipe("Пицца")
    result = shopping_list.get_list()
    assert len(result) == 1
    assert result[0].name == "Сахар"

def test_remove_recipe_no_error():
    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    shopping_list = ShoppingList()
    shopping_list.add_recipe(recipe, 1)
    shopping_list.remove_recipe("Суп")
    result = shopping_list.get_list()
    assert len(result) == 1
    assert result[0].name == "Мука"

def test_get_list_sum_and_sort():
    recipe1 = Recipe("Пицца")
    recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe1.add_ingredient(Ingredient("Вода", 200, "мл"))
    recipe2 = Recipe("Пирог")
    recipe2.add_ingredient(Ingredient("Мука", 100, "г"))
    recipe2.add_ingredient(Ingredient("Яблоко", 2, "шт"))
    shopping_list = ShoppingList()
    shopping_list.add_recipe(recipe1, 1)
    shopping_list.add_recipe(recipe2, 1)
    result = shopping_list.get_list()
    assert result[0].name == "Вода"
    assert result[1].name == "Мука"
    assert result[2].name == "Яблоко"
    assert result[1].quantity == 600.0

def test_add_shopping_lists():
    recipe1 = Recipe("Пицца")
    recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe2 = Recipe("Пирог")
    recipe2.add_ingredient(Ingredient("Мука", 100, "г"))
    shopping_list1 = ShoppingList()
    shopping_list2 = ShoppingList()
    shopping_list1.add_recipe(recipe1, 1)
    shopping_list2.add_recipe(recipe2, 1)
    shopping_list3 = shopping_list1+shopping_list2
    result = shopping_list3.get_list()
    result1 = shopping_list1.get_list()
    result2 = shopping_list2.get_list()
    assert result[0].quantity==600.0
    assert result1[0].quantity==500.0
    assert result2[0].quantity==100.0