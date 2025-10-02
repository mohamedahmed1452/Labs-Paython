import json
# Product Data Transformer (lambda, map, filter, zip)
#    - Ask user for a list of product names (comma-separated).
#    - Ask user for a list of product prices (comma-separated).
#    - Process them by:
#         - Pairing product with price.
#         - Filtering out items where price <= 0.
#         - Transforming each pair into a dictionary {"product": name, "price": price, "discounted": price * 0.9}.
#    - Save the final result as JSON into "products.json".
#    - Print a preview of the first 5 results.
def product_data_transformer():    
    try:
        productNames = list(input("Enter Product Names (comma separated): ").split(","))
        productPrices = list(map(int, input("Enter Product Prices (comma separated): ").split(",")))
        paired = zip(productNames, productPrices)
        filtered_products = filter(lambda x: x[1] > 0, paired)
        product_list = list(map(lambda x: {"product": x[0].strip(), "price": x[1], "discounted": round(x[1] * 0.9, 2)}, filtered_products))
        with open("task4/products.json", "w") as file:
            json.dump(product_list, file, indent=4)
            print("Products added")
        print("First 5 products:", product_list[:5])
    except ValueError:
        print("Invalid input.")
if __name__ == "__main__":
    product_data_transformer()