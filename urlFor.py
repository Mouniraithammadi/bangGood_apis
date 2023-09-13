 # https://api.banggood.com/index.php?com=document&article_id=300000016

 '''
 GetProductPrice API
 api : https://api.banggood.com/product/GetProductPrice?access_token= & product_id= & poa_id= & warehouse= & currency= & lang=

 access_token | String | Required | Active token , from GetAccessToken API

Product_id | String | Required | Identifier of product ,from GetCategoryList API

Poa_id  | String | Optional | Identifier of attributes valuet

warehouse | String | Required | The name of warehouse that store this product

currency | String | Required | Enter the currency you want to use.

lang | String | Optiona | It represents the langguage and We only offer English language.please enter “en”
'''
ProductPrice = lambda token , prod_id, warehouse, currency , lang="en": f"https://api.banggood.com/product/GetProductPrice?access_token={token}&product_id={prod_id}& warehouse={warehouse}&currency={currency}&lang={lang}"

''' 
response must be like :

Currency | String | The payment currency
Product price | Float | The product attribute values corresponding to the price of the product
Product_id | String | Identifier of product buyer bought
Poa_id | String | poa_id of product buyer bought
Warehouse | Array of String | Warehouse of product buyer bought
Code | Integer | Status code
Lang | String | Language
'''






''' 
GetCategoryList API : 

Access_token | String | Required | Active token, from GetAccessToken API
Page | String | Optional | There are 500 categories of information records per page.
Lang | String | Optional | It represents the language, and we only offer English language now. Please input "en".
'''


CategoryList = lambda token :f"https://api.banggood.com/category/getCategoryList?access_token={token}&page= & lang = en"


ProductList = lambda token , cat_id: f"https://api.banggood.com/product/getProductList?access_token={token}&cat_id={cat_id }&page=1&lang=en"

ProductInfo = lambda token , prod_id:f"https://api.banggood.com/product/getProductInfo?access_token={token}&product_id={prod_id}&currency=USD&lang=en"

