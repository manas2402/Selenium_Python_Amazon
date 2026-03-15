from bs4 import BeautifulSoup
import os
import pandas as pd

d = {'title' : [], 'price': [], 'link': []}

for file in os.listdir("data"):
    try:
        with open(f"data/{file}", encoding="utf-8") as f:
            html_doc = f.read()
        soup = BeautifulSoup(html_doc, 'html.parser')
        t = soup. find("h2")
        if t:
            title = t.get_text()

            l = t.find("a")
            link = "https://amazon.in/"+ l['href']
        else:
            title, link = None, None
        p = soup.find("span", attrs={"class": 'a-price-whole'})
        price = p.get_text(strip=True) if p else None
        d['title'].append(title)
        d['price'].append(price)
        d['link'].append(link)
        print(title,price)
    except Exception as e:
        print (e)

df= pd.DataFrame(data=d)
df.to_csv("data.csv", index=False)