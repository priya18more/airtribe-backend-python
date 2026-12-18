import json
import os
import sys
import pandas as pd
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()


def execute_function(func):
    def wrapper(*args, **kwargs):
        print(f"Executing {func.__name__}...")
        result = func(*args, **kwargs)
        print(f"Finished executing {func.__name__}.")
        print("--------------------------------")
        return result
    return wrapper


class Product:

    def __init__(self):
        self.PRODUCT_FILE = "products.json"
        self.EXPORT_FILE = "products.xlsx"
        self.CHANGED_EXPORT_FILE = "changed_products.xlsx"
        self._client = None

    def load_products(self):
        with open(self.PRODUCT_FILE, "r", encoding="utf-8") as products_file:
            data = json.load(products_file)
        return data["products"]

    def product_with_high_ratings(self):
        products = self.load_products()
        high_ratings_products = []
        for product in products:
            if product["rating"] >= 4:
                high_ratings_products.append(product)
        return high_ratings_products

    @execute_function
    def print_product_with_high_ratings(self):
        products = self.product_with_high_ratings()
        print(f"Highest ratings product:\n")
        for product in products:            
            print(f"{product['title']} - {product['rating']}")

    def product_with_low_ratings(self):
        products = self.load_products()
        low_ratings_products = []
        for product in products:
            if product["rating"] < 4:
                low_ratings_products.append(product)
        return low_ratings_products

    @execute_function
    def print_product_with_low_ratings(self):
        products = self.product_with_low_ratings()
        print(f"Lower ratings product:\n")
        for product in products:            
            print(f"{product['title']} - {product['rating']}")

    def product_most_expensive(self):
        products = self.load_products()
        most_expensive_product = max(products, key=lambda x: x["price"])
        return most_expensive_product

    @execute_function
    def print_product_most_expensive(self):
        print(f"Most expensive product:")
        product = self.product_most_expensive()        
        print(f"{product['title']} - {product['price']}")

    def product_cheapest(self):
        products = self.load_products()
        cheapest_product = min(products, key=lambda x: x["price"])
        return cheapest_product

    @execute_function
    def print_product_cheapest(self):
        print(f"Cheapest product:")
        product = self.product_cheapest()        
        print(f"{product['title']} - {product['price']}")

    def product_out_of_stock(self):
        products = self.load_products()
        out_of_stock_products = []
        for product in products:
            if product["stock"] == 0:
                out_of_stock_products.append(product)
        return out_of_stock_products

    @execute_function
    def print_product_out_of_stock(self):
        print(f"Out of stock product:\n")
        products = self.product_out_of_stock()
        for product in products:
            print(f"{product['title']} - {product['stock']}")

    def product_low_in_stock(self):
        products = self.load_products()
        low_in_stock_products = []
        for product in products:
            if product["stock"] < 10:
                low_in_stock_products.append(product)
        return low_in_stock_products

    @execute_function
    def print_product_low_in_stock(self):
        print(f"Low in stock product:\n")
        products = self.product_low_in_stock()
        for product in products:
            print(f"{product['title']} - {product['stock']}")

    def product_list_unique_categories_quantity(self):
        products = self.load_products()
        unique_categories_quantity = {}
        for product in products:
            category = product["category"]
            if category not in unique_categories_quantity:
                unique_categories_quantity[category] = 1
            else:
                unique_categories_quantity[category] += 1
        return unique_categories_quantity

    @execute_function
    def print_product_list_unique_categories_quantity(self):
        print("Unique categories and product counts:\n")
        unique_categories_quantity = self.product_list_unique_categories_quantity()
        for category, quantity in unique_categories_quantity.items():
            print(f"{category} - {quantity}")

    def product_group_by_rating_range(self):
        products = self.load_products()
        rating_range_products = {
            "Highest ratings": [],
            "High ratings": [],
            "Medium ratings": [],
            "Low ratings": [],
            "Lowest ratings": [],
        }
        for product in products:
            rating = product["rating"]
            if rating > 4.5 and rating <= 5:
                rating_range_products["Highest ratings"].append(product)
            elif rating > 4 and rating <= 4.5:
                rating_range_products["High ratings"].append(product)
            elif rating > 3 and rating <= 4:
                rating_range_products["Medium ratings"].append(product)
            elif rating > 2 and rating <= 3:
                rating_range_products["Low ratings"].append(product)
            else:
                rating_range_products["Lowest ratings"].append(product)
        return rating_range_products

    @execute_function
    def print_product_group_by_rating_range(self):
        print("Product group by rating range:\n")
        rating_range_products = self.product_group_by_rating_range()
        for rating_range, products in rating_range_products.items():
            print(f"{rating_range}:")
            for product in products:
                print(f"{product['title']} - {product['rating']}")
            print()

    @execute_function
    def product_find_average_price(self):
        products = self.load_products()
        product_price = {}
        for product in products:
            category = product["category"]
            price = product["price"]
            if category not in product_price:
               product_price[category] = [price]
            else:
                product_price[category].append(price)

        print(f"Products average price by category:\n")
        for category, price in product_price.items():
            average_price = sum(price) / len(price)
            print(f"{category}: {average_price}")

    @execute_function
    def product_find_average_rating(self):
        products = self.load_products()
        product_ratings = {}
        for product in products:
            category = product["category"]
            rating = product["rating"]
            if category not in product_ratings:
                product_ratings[category] = [rating]
            else:
                product_ratings[category].append(rating)
        print(f"Products average rating by category:\n")
        for category, rating in product_ratings.items():
            average_rating = sum(rating) / len(rating)
            print(f"{category}: {average_rating}")

    
    def product_group_by_brands(self):
        products = self.load_products()
        brand_products = {}
        for product in products:
            brand = product.get("brand", "Unknown")
            if brand not in brand_products:
                brand_products[brand] = [product["title"]]
            else:
                brand_products[brand].append(product["title"])
        return brand_products

    @execute_function
    def print_product_group_by_brands(self):
        print("Product group by brands:\n")
        brand_products = self.product_group_by_brands()
        for brand, titles in brand_products.items():
            print(f"{brand}:")
            for title in titles:
                print(f"  - {title}")
            print()

    @execute_function
    def product_with_most_reviews(self):
        products = self.load_products()
        most_reviews_product = max(products, key=lambda x: len(x["reviews"]))
        review_count = len(most_reviews_product["reviews"])
        print(f"Product with most reviews: \n {most_reviews_product['title']} - {review_count}")
 

    @execute_function
    def product_with_low_to_high_price(self):
        products = self.load_products()
        products_sorted = sorted(products, key=lambda x: x["price"])
        print(f"Product with low to high price: \n")
        for product in products_sorted:
            print(f"{product['title']} - ${product['price']}")

    @execute_function
    def print_total_products_stocks(self):
        products = self.load_products()
        print(f"Total products: {len(products)}")
        total_stocks = sum(product["stock"] for product in products)
        print(f"Total stocks: {total_stocks}")

    @execute_function
    def product_between_price(self, min_price, max_price):
        products = self.load_products()
        products_between_price = []
        for product in products:
            if product["price"] >= min_price and product["price"] <= max_price:
                products_between_price.append(product)
        print(f"Products between price: ${min_price} - ${max_price}: \n")
        for product in products_between_price:
            print(f"{product['title']} - ${product['price']}")
        print()

    @execute_function
    def find_product_contains_title_or_description(self, title, description):
        products = self.load_products()
        products_contains_title_or_description = []
        for product in products:
            if title in product["title"] or description in product["description"]:
                products_contains_title_or_description.append(product)
        print(f"Products contains title or description: {title} or {description}: \n")
        for product in products_contains_title_or_description:
            print(f"{product['title']} - {product['description']}")
        print()

    @execute_function
    def find_top_five_product_with_highest_discount(self):
        products = self.load_products()
        products_with_highest_discount = sorted(products, key=lambda x: x["discountPercentage"], reverse=True)
        print(f"Top five product with highest discount: \n")
        for product in products_with_highest_discount[:5]:
            print(f"{product['title']} - {product['discountPercentage']}%")
        print()

    @execute_function
    def find_product_with_min_order_quantity(self, min_order_quantity):
        products = self.load_products()
        products_with_min_order_quantity = [
            p for p in products if p["minimumOrderQuantity"] >= min_order_quantity
        ]
        print(f"Products with min order quantity: {min_order_quantity}: \n")
        for p in products_with_min_order_quantity:
            print(f"{p['title']} - {p['minimumOrderQuantity']}")
        print()

    @execute_function
    def find_unique_tags(self):
        products = self.load_products()
        tags = {}
        for product in products:
            for tag in product["tags"]:
                if tag not in tags:
                    tags[tag] = 1
                else:
                    tags[tag] += 1

        unique_tags = []
        for tag, count in tags.items():
            if count == 1:
                unique_tags.append(tag)
        print(f"Unique tags: \n ")
        for tag in unique_tags:
            print(f"{tag}")
        print()
        return unique_tags

    @execute_function
    def count_product_with_unique_tags(self):
        unique_tags = self.find_unique_tags()
        products = self.load_products()
        products_with_unique_tags = {}
        for product in products:
            for tag in product["tags"]:
                if tag in unique_tags:
                    if tag not in products_with_unique_tags:
                        products_with_unique_tags[tag] = [product["title"]]
                    else:
                        products_with_unique_tags[tag].append(product["title"])
        print("Products with unique tags:\n")
        for tag, titles in products_with_unique_tags.items():
            print(f"{tag} - {titles} - {len(titles)}")
        print()

    @execute_function
    def product_group_by_warranty(self):
        products = self.load_products()
        warranty_products = {}
        for product in products:
            warranty = product["warrantyInformation"]
            if warranty not in warranty_products:
                warranty_products[warranty] = [product["title"]]
            else:
                warranty_products[warranty].append(product["title"])
        print(f"Product group by warranty: \n ")
        for warranty, titles in warranty_products.items():
            print(f"{warranty}: {titles} - {len(titles)}")
        print()
        return warranty_products

    @execute_function
    def product_group_by_shippingInfo_count(self):
        products = self.load_products()
        shipping_info_products = {}
        for product in products:
            shipping_info = product["shippingInformation"]
            if shipping_info not in shipping_info_products:
                shipping_info_products[shipping_info] = [product["title"]]
            else:
                shipping_info_products[shipping_info].append(product["title"])
        print(f"Product group by shipping information: \n ")
        for shipping_info, titles in shipping_info_products.items():
            print(f"{shipping_info}: {titles} - {len(titles)}")
        print()

    @execute_function
    def product_group_by_returnPolicy_count(self):
        products = self.load_products()
        return_policy_products = {}
        for product in products:
            return_policy = product["returnPolicy"]
            if return_policy not in return_policy_products:
                return_policy_products[return_policy] = [product["title"]]
            else:
                return_policy_products[return_policy].append(product["title"])
        print(f"Product group by return policy: \n ")
        for return_policy, titles in return_policy_products.items():
            print(f"{return_policy}: {titles} - {len(titles)}")
        print()
    
    @execute_function
    def product_avg_review_rating_compare_product_rating(self):
        products = self.load_products()
        mismatched_products = []
        for product in products:
            reviews = product["reviews"]
            if not reviews:
                continue
            avg_review_rating = sum(review["rating"] for review in reviews) / len(reviews)
            overall_rating = product["rating"]
            difference = abs(avg_review_rating - overall_rating)
            if difference > 1:
                mismatched_products.append({
                    "title": product["title"],
                    "overall_rating": overall_rating,
                    "avg_review_rating": round(avg_review_rating, 2),
                    "difference": round(difference, 2),
                })

        print("Products where avg review rating differs from overall rating by more than 1:\n")
        for product in mismatched_products:
            print(
                f"{product['title']} - overall: {product['overall_rating']} - "
                f"avg reviews: {product['avg_review_rating']} - diff: {product['difference']}"
            )
        print(f"\nTotal: {len(mismatched_products)}")
        print()

    @execute_function
    def find_product_review_by_same_reviewer(self):
        products = self.load_products()
        products_by_same_reviewer = {}
        for product in products:
            reviews = product['reviews']
            for review in reviews:
                if review['reviewerName'] not in products_by_same_reviewer:
                    products_by_same_reviewer[review['reviewerName']] = [product['title']]
                else:
                    products_by_same_reviewer[review['reviewerName']].append(product['title'])
        print(f"Products by same reviewer: \n ")
        for reviewer, titles in products_by_same_reviewer.items():
            print(f"{reviewer}: {titles} - {len(titles)}")
        print()

    @execute_function
    def find_product_reviewd_on_same_month(self):
        products = self.load_products()
        products_reviewd_on_same_month = {}
        for product in products:
            reviews = product['reviews']
            for review in reviews:
                month = review['date'].split('-')[1]
                if month not in products_reviewd_on_same_month:
                    products_reviewd_on_same_month[month] = [product['title']]
                else:
                    products_reviewd_on_same_month[month].append(product['title'])
        print(f"Products reviewd on same month: \n ")
        for month, titles in products_reviewd_on_same_month.items():
            print(f"{month}: {titles} - {len(titles)}")
        print()


if __name__ == "__main__":
    product = Product()
    product.print_product_with_high_ratings()
    product.print_product_with_low_ratings()
    product.print_product_most_expensive()
    product.print_product_cheapest()
    product.print_product_out_of_stock()
    product.print_product_low_in_stock()
    product.print_product_list_unique_categories_quantity()
    product.print_product_group_by_rating_range()
    product.product_find_average_price()
    product.product_find_average_rating()
    product.print_product_group_by_brands()
    product.product_with_most_reviews()
    product.product_with_low_to_high_price()
    product.print_total_products_stocks()
    product.product_between_price(50, 200)
    product.find_product_contains_title_or_description("Apple", "Fruit")
    product.find_top_five_product_with_highest_discount()
    product.find_product_with_min_order_quantity(10)
    product.find_unique_tags()
    product.count_product_with_unique_tags()
    product.product_group_by_warranty()
    product.product_group_by_shippingInfo_count()
    product.product_group_by_returnPolicy_count()
    product.product_avg_review_rating_compare_product_rating()
    product.find_product_review_by_same_reviewer()
    product.find_product_reviewd_on_same_month()