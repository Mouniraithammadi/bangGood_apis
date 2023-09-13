# cat_id=1001


# https://api.banggood.com/getAccessToken?app_id=&app_secret=
import requests


urlProductList = lambda token , cat_id: f"https://api.banggood.com/product/getProductList?access_token={token}&cat_id={cat_id }&page=1&lang=en"

urlProductInfo = lambda token , prod_id:f"https://api.banggood.com/product/getProductInfo?access_token={token}&product_id={prod_id}&currency=USD&lang=en"


import json 
app_id = 'bg64fc71d89453b'
app_secret = 'e26de1e9c33b1cf4d48e6c7c0052c740'



def get_access_token():
    url = 'https://api.banggood.com/getAccessToken?app_id=%s&app_secret=%s' % (app_id, app_secret)
    response = requests.get(url)
    access_token = response.json()['access_token']
    return access_token


def getCat







def getProductsId(cat_id):
    u = urlProductList(token=get_access_token() , cat_id = str(cat_id))
    print(u)
    r = requests.get(u)
    with open("response.json" , "w") as f:
        f.write(r.text)
    print(r.text)


def getProductInfo(prod_id):
    u = urlProductInfo(token=get_access_token() , prod_id = str(prod_id))
    print(u)
    r = requests.get(u)
    with open(f"product.json" , "w") as f:
        f.write(r.text)
    print(r.text)
