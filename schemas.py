from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    target_calories: Optional[float]=None
    activity_level: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    target_calories: Optional[float]=None
    activity_level: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    source: Optional[str]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    source: Optional[str]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    unit: Optional[str]=None
    consumed_at: Optional[Any]=None


class ReadLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    unit: Optional[str]=None
    consumed_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date: Optional[datetime.date]=None
    plan_name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date: Optional[datetime.date]=None
    plan_name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_min: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_min: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True


class PlannedMeals(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    meal_type: Optional[str]=None
    planned_date: Optional[datetime.date]=None
    quantity: Optional[float]=None


class ReadPlannedMeals(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    meal_type: Optional[str]=None
    planned_date: Optional[datetime.date]=None
    quantity: Optional[float]=None
    class Config:
        from_attributes = True




class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date: Optional[Any]=None
    plan_name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    start_date: Optional[Any]=None
    plan_name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlannedMeals(BaseModel):
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    meal_type: Optional[str]=None
    planned_date: Optional[Any]=None
    quantity: Optional[Any]=None

    class Config:
        from_attributes = True



class PutPlannedMealsId(BaseModel):
    id: Optional[int]=None
    meal_plan_id: Optional[int]=None
    recipe_id: Optional[int]=None
    meal_type: Optional[str]=None
    planned_date: Optional[Any]=None
    quantity: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_min: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    title: Optional[str]=None
    instructions: Optional[str]=None
    prep_time_min: Optional[int]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    target_calories: Optional[Any]=None
    activity_level: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    target_calories: Optional[Any]=None
    activity_level: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None
    consumed_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None
    consumed_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    source: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipeIngredients(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    source: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlannedMealsIdQueryParams(BaseModel):
    """Query parameter validation for get_planned_meals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlannedMealsIdQueryParams(BaseModel):
    """Query parameter validation for delete_planned_meals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
