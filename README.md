# Banggood Product API

Python helpers for retrieving product IDs by category and requesting details for a single product.

| Function in [api.py](api.py) | Purpose |
| --- | --- |
| `get_token()` | Obtain an API access token |
| `getProductsId(cat_id)` | Request the products associated with a category |
| `getProductInfo(prod_id)` | Return the JSON response for one product |

Review [urlFor.py](urlFor.py) for URL construction and the authentication settings before using your own authorized API account. Install Requests in a Python environment and keep credentials out of tracked files.

Start with [product.json](product.json) and [response.json](response.json) to inspect the available fields without making a request. The Flask application in `main.py` serves a verification route. The product operations live in the Python helpers.

## Follow one product

1. Identify a category in [cat.json](cat.json).
2. Pass its ID to `getProductsId(cat_id)` and inspect the returned JSON for a product identifier.
3. Pass that product identifier to `getProductInfo(prod_id)` and compare the response with [product.json](product.json).

A category ID selects a listing. A product ID selects one item. If a detail lookup is empty, check which identifier you passed before retrying the request.

---

**Topics** · [python](https://github.com/topics/python) · [banggood](https://github.com/topics/banggood) · [rest-api](https://github.com/topics/rest-api) · [ecommerce](https://github.com/topics/ecommerce) · [requests](https://github.com/topics/requests)
