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
    long_link=input("Paste a url or code or type exit")
    if  long_link=="exit":
        break
    if  long_link.startswith("http://") or long_link.startswith("https://"): 
        print("shorten"+shorten(long_link))
    else:
        print("expand"+expand(long_link))
    