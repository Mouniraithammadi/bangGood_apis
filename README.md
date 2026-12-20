# Banggood Product API

Python helpers for retrieving product IDs by category and requesting details for a single product.

| Function in [api.py](api.py) | Purpose |
| --- | --- |
| `get_token()` | Obtain an API access token |
| `getProductsId(cat_id)` | Request the products associated with a category |
| `getProductInfo(prod_id)` | Return the JSON response for one product |

Review [urlFor.py](urlFor.py) for URL construction and the authentication settings before using your own authorized API account. Install Requests in a Python environment and keep credentials out of tracked files.

Start with [product.json](product.json) and [response.json](response.json) to inspect the available fields without making a request. The Flask application in `main.py` serves a verification route. The product operations live in the Python helpers.
