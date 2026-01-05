from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options= chrome_options)
driver.get("https://secure-retreat-92358.herokuapp.com/")
name_tag = driver.find_element(By.NAME, value= "fName")
name_tag.send_keys("Yatharth")

lname_tag = driver.find_element(By.NAME, value= "lName")
lname_tag.send_keys("sood")

email_tag = driver.find_element(By.NAME, value= "email")
email_tag.send_keys("yathrth@gmail.com")

button = driver.find_element(By.CSS_SELECTOR, ".text-center button")
button.send_keys(Keys.ENTER)
