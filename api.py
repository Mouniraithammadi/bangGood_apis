# cat_id=1001

# https://api.banggood.com/getAccessToken?app_id=&app_secret=
import requests
import urlFor as url
import json 
app_id = 'bg64fc71d89453b'
app_secret = 'e26de1e9c33b1cf4d48e6c7c0052c740'

def saveJson(path ,text):
    with open(path , "w") as f:
        f.write(text)
        f.close 
    return path
def get(url):
    response = requests.get(url)
    return response
def post(url):
    response = requests.post(url)
    return response

def get_token():
    url = 'https://api.banggood.com/getAccessToken?app_id=%s&app_secret=%s' % (app_id, app_secret)
    response = requests.get(url)
    access_token = response.json()['access_token']
    return access_token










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


print(get("https://api.banggood.com/index.php?com=document&article_id=14").text)