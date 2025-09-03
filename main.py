from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests
from bs4 import BeautifulSoup

chrome_options=webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

class Forms:
    def __init__(self,new:"Soup"):
        self.you=new
        self.driver=webdriver.Chrome(options=chrome_options)
        self.driver.get("https://docs.google.com/forms/d/e/1FAIpQLSdKPTipRqYGnoJ6VxfaqNHdzIbv15RmX9DVJ-xZzM88KCTTtg/viewform")

    def fill_form(self,name,price,link):
        prop = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input'))
        )
        prop.click()
        prop.send_keys(name)

        prices = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input'))
        )
        prices.click()
        prices.send_keys(price)

        links = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input'))
        )
        links.click()
        links.send_keys(link)

        submit = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//span[contains(text(),"Submit")]'))
        )
        submit.click()

    def other_response(self):

        response=WebDriverWait(self.driver,10).until(EC.presence_of_element_located((By.XPATH,'//a[contains(text(),"Submit another response")]')))
        response.click()

    def finale(self):
        self.you.find()
        self.you.props()
        self.you.link()
        for i in range(len(self.you.li)):
            self.fill_form(self.you.po[i],self.you.naam[i],self.you.li[i])
            self.other_response()

class Soup:
    def __init__(self):
        self.response=requests.get(url="https://appbrewery.github.io/Zillow-Clone/")
        contents=self.response.text
        self.soup=BeautifulSoup(contents,"html.parser")
        self.po=[]
        self.naam=[]
        self.li=[]
    def find(self):
        price_tag=self.soup.find_all(name="span",class_= "PropertyCardWrapper__StyledPriceLine")
        for i in price_tag:
            temp=(i.getText().replace("+","").strip().strip("/mo").split()[0].split(","))
            try:
                self.naam.append(temp[0]+temp[1])
            except IndexError:
                self.naam.append(temp[0])

    def props(self):
        proposed=self.soup.find_all(name="address",attrs={"data-test":"property-card-addr"})
        for i in proposed:
            self.po.append(i.getText().strip())

    def link(self):
        linke=self.soup.find_all(name="a",class_="property-card-link")
        for g in linke:
            self.li.append(g.get("href"))



scraper=Soup()
final=Forms(scraper)
final.finale()





