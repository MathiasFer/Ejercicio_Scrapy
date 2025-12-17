import scrapy
import pandas as pd

class WikiScraperSpider(scrapy.Spider):
    name = "wiki_scraper"
    allowed_domains = ["es.wikipedia.org"]
    start_urls = ["https://es.wikipedia.org/wiki/Dexter"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.data=[]


    def parse(self, response):
       tabla = response.css("table.wikitable.plainrowheaders")

       for filas in tabla.css("tr")[2:]:
           temporada = tabla.css("th a::text").get(default="").strip()
           columnas = filas.css("td")
           if len(columnas) >= 1:
               self.data.append({
                   "temporada": temporada,
                   "capitulos": columnas[1].css("::text").get(default="").strip(),
                   "Fecha-inicio": columnas[2].css("::text").get(default="").strip(),
                   "Fecha-fin": columnas[3].css("::text").get(default="").strip(),
               })

    def closed (self, reason):
        df = pd.DataFrame(self.data)
        df.to_excel("Data_Dexter.xlsx", index = False)
        