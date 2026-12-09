"""Utility functions for the Recipe & Meal Planner."""

import json
import random
from copy import deepcopy
import math

def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if recipe["category"].lower() == category
    ]

def search_by_ingredient(recipes, search_term):
    """Return recipes containing the requested ingredient."""
    search_term = search_term.strip().lower()

    if not search_term:
        return []

    return [
        recipe
        for recipe in recipes
        if any(
            search_term in ingredient["name"].lower()
            for ingredient in recipe["ingredients"]
        )
    ]

def suggest_random_meal(recipes):
    """Return a randomly selected recipe."""
    if not recipes:
        return None

    return random.choice(recipes)



def scale_recipe_by_servings(recipe, desired_servings):
    """Return a copy of a recipe with ingredient quantities scaled."""

    if not isinstance(desired_servings, int) or isinstance(desired_servings, bool):
        raise ValueError("Desired servings must be a whole number.")

    if desired_servings <= 0:
        raise ValueError("Desired servings must be greater than zero.")

    original_servings = recipe.get("servings")

    if (
        not isinstance(original_servings, int)
        or isinstance(original_servings, bool)
        or original_servings <= 0
    ):
        raise ValueError("Original recipe servings must be a positive whole number.")

    if not isinstance(recipe.get("ingredients"), list):
        raise ValueError("Recipe ingredients must be a list.")

    scaled_recipe = deepcopy(recipe)
    scaling_factor = desired_servings / original_servings

    for ingredient in scaled_recipe["ingredients"]:
        quantity = ingredient.get("quantity")

        if (
            not isinstance(quantity, (int, float))
            or isinstance(quantity, bool)
            or not math.isfinite(quantity)
            or quantity < 0
        ):
            raise ValueError("Ingredient quantities must be valid nonnegative numbers.")

        ingredient["quantity"] = quantity * scaling_factor

    scaled_recipe["servings"] = desired_servings

    return scaled_recipe
