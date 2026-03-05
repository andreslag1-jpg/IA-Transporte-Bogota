from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time


def setup_selenium():

    options = Options()

    # options.add_argument("--headless")

    driver = webdriver.Chrome(options=options)

    return driver


def collect_data(driver, url):

    driver.get(url)

    time.sleep(8)

    tweets = driver.find_elements(By.CSS_SELECTOR, "article")

    data = [tweet.text for tweet in tweets]

    return data


if __name__ == "__main__":

    driver = setup_selenium()

    url = "https://twitter.com/search?q=transporte%20publico%20Bogota&src=typed_query"

    data = collect_data(driver, url)

    driver.quit()

    for tweet in data:
        print(tweet)