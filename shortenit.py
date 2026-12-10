import random
import string
url_map={}
def shorten(long_url):
    code="".join(random.choices(string.ascii_letters,k=6))
    url_map[code]=long_url  
    return code            
def expand(code):
    return url_map.get(code,"Not Found")
while True:
    long_link=input("Paste a long urlllll:")
    if  long_link=="exit":
        break