import json
import os
import sys

import pandas as pd
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()


class Recipes:
    def __init__(self):
        self.RECIPES_FILE = "recipes.json"
        self.EXPORT_FILE = "recipes.xlsx"
        self.CHANGED_EXPORT_FILE = "changed_recipes.xlsx"
        self._client = None

    def load_recipes(self):
        with open(self.RECIPES_FILE, "r", encoding="utf-8") as recipes_file:
            data = json.load(recipes_file)
        return data["recipes"] if isinstance(data, dict) else data

    def list_recipe_names(self, recipes):
        print("\n Recipies Names: \n")
        for r in recipes:
            print(f"{r['id']:>3}. {r['name']} ")

    def list_with_prep_time(self, recipes):
        print("\n Recipe Preparation Times: \n")
        recipes_with_prep_time = {}
        for r in recipes:
            recipes_with_prep_time[r["name"]] = r["prepTimeMinutes"]
        sorted_recipes = sorted(recipes_with_prep_time.items(), key=lambda x: x[1])

        for i, (name, prep_time) in enumerate(sorted_recipes, start=1):
            print(f"{i:>3}. {name}. {prep_time} minutes")

    def export_to_excel(self, recipes, filename=None):
        print("\n Recipe Export to Excel: \n")
        filename = filename or self.EXPORT_FILE
        rows = []
        for r in recipes:
            rows.append(
                {
                    "name": r.get("name"),
                    "prepTimeMinutes": r.get("prepTimeMinutes"),
                    "cookTimeMinutes": r.get("cookTimeMinutes"),
                    "ingredients": "\n".join(r.get("ingredients", [])),
                    "instructions": "\n".join(r.get("instructions", [])),
                }
            )
        df = pd.DataFrame(rows)
        df.to_excel(filename, index=False)
        print(f"Recipes exported to {filename}")

    def _get_azure_client(self):
        if self._client is not None:
            return self._client

        api_key = os.getenv("AZURE_OPENAI_API_KEY", "").strip()
        endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "").strip()
        api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview").strip()

        if not api_key or not endpoint:
            raise ValueError(
                "Missing Azure OpenAI settings. Set AZURE_OPENAI_API_KEY and "
                "AZURE_OPENAI_ENDPOINT in the .env file."
            )

        self._client = AzureOpenAI(
            api_key=api_key,
            azure_endpoint=endpoint,
            api_version=api_version,
        )
        return self._client

    def rewrite_instructions(self, recipe, change_request):
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "").strip()
        if not deployment:
            raise ValueError(
                "Missing AZURE_OPENAI_DEPLOYMENT in the .env file "
                "(this is your Azure model deployment name)."
            )

        client = self._get_azure_client()
        current_steps = "\n".join(
            f"{i}. {step}" for i, step in enumerate(recipe.get("instructions", []), start=1)
        )
        ingredients = ", ".join(recipe.get("ingredients", []))

        prompt = f"""You rewrite cooking recipe instructions.

Recipe name: {recipe.get('name')}
Ingredients: {ingredients}
Current instructions:
{current_steps}

Change request from the user:
{change_request}

Return ONLY a JSON array of strings. Each string is one clear instruction step.
Do not include numbering, markdown, or extra commentary."""

        response = client.chat.completions.create(
            model=deployment,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful cooking assistant. "
                        "Always respond with a valid JSON array of instruction strings."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
        )

        content = response.choices[0].message.content.strip()
        if content.startswith("```"):
            content = content.strip("`")
            if content.startswith("json"):
                content = content[4:].strip()

        new_steps = json.loads(content)
        if not isinstance(new_steps, list) or not all(isinstance(s, str) for s in new_steps):
            raise ValueError("Azure OpenAI did not return a JSON array of strings.")
        return new_steps

    def change_recipe_and_export(self, recipes):
        print("\n Recipe Change and Export: \n")
        self.list_recipe_names(recipes)

        raw_id = input("Enter recipe id to change: ").strip()
        try:
            recipe_id = int(raw_id)
        except ValueError:
            print("Invalid recipe id.")
            return

        recipe = next((r for r in recipes if r.get("id") == recipe_id), None)
        if recipe is None:
            print(f"No recipe found with id {recipe_id}.")
            return

        print(f"\nSelected: {recipe['name']}")
        print("Current instructions:")
        for i, step in enumerate(recipe.get("instructions", []), start=1):
            print(f"  {i}. {step}")

        change_request = input(
            "\nHow should the instructions be changed? "
            "(e.g. make healthier, simplify, air fryer version): "
        ).strip()
        if not change_request:
            print("No change request provided.")
            return

        try:
            print("\nRewriting instructions with Azure OpenAI...")
            new_instructions = self.rewrite_instructions(recipe, change_request)
        except Exception as exc:
            print(f"Failed to rewrite instructions: {exc}")
            return

        recipe["instructions"] = new_instructions
        print("\nUpdated instructions:")
        for i, step in enumerate(new_instructions, start=1):
            print(f"  {i}. {step}")

        self.export_to_excel([recipe], filename=self.CHANGED_EXPORT_FILE)


if __name__ == "__main__":
    MENU = """
    ===== Recipe Menu =====
    1. List recipe names
    2. List recipes with preparation time
    3. Export recipes to Excel
    4. Change recipe and export to excel
    5. Quit
    """

    try:
        recipes = Recipes()
        recipe_data = recipes.load_recipes()

    except FileNotFoundError:
        sys.exit("Couldn't find recipes.json")

    while True:
        print(MENU)
        choice = input("What would you like to do: (1-5):  ").strip()
        if choice == "5":
            print("GoodBye")
            break

        actions = {
            "1": recipes.list_recipe_names,
            "2": recipes.list_with_prep_time,
            "3": recipes.export_to_excel,
            "4": recipes.change_recipe_and_export,
        }

        action = actions.get(choice)

        if action:
            action(recipe_data)
        else:
            print("Invalid choice, please enter 1-5")
