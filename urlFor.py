 # https://api.banggood.com/index.php?com=document&article_id=300000016

 
ProductPrice = lambda token , prod_id, warehouse, currency , lang="en": f"https://api.banggood.com/product/GetProductPrice?access_token={token}&product_id={prod_id}& warehouse={warehouse}&currency={currency}&lang={lang}"
CategoryList = lambda token :f"https://api.banggood.com/category/getCategoryList?access_token={token}&page= & lang = en"
ProductList = lambda token , cat_id: f"https://api.banggood.com/product/getProductList?access_token={token}&cat_id={cat_id }&page=1&lang=en"
ProductInfo = lambda token , prod_id:f"https://api.banggood.com/product/getProductInfo?access_token={token}&product_id={prod_id}&currency=USD&lang=en"
Shipments = lambda token , prod_id , warehouse , country :f"https://api.banggood.com/product/getShipments?access_token={token}&product_id={prod_id}&warehouse={warehouse}&country={country}"
productStock = lambda token , prod_id : f"https://api.banggood.com/product/getStocks?access_token= {token}& product_id={prod_id}"
