# Automation script to search a product and add it to cart in AdNabuTestStore

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Launch browser
browser = webdriver.Chrome()
browser.maximize_window()

wait = WebDriverWait(browser, 10)

# Open the AdNabu test store
browser.get("https://adnabu-store-assignment1.myshopify.com")

# Enter store password
password_field = wait.until(
    EC.presence_of_element_located((By.NAME, "password"))
)
password_field.send_keys("AdNabuQA")
password_field.send_keys(Keys.ENTER)

# Click on search icon
search_icon = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "summary.header__icon"))
)
search_icon.click()

# Enter product name in search field
search_field = wait.until(
    EC.presence_of_element_located((By.NAME, "q"))
)
search_field.send_keys("Snowboard")
search_field.send_keys(Keys.ENTER)

# Select the first product from results
first_product = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "a.full-unstyled-link"))
)
first_product.click()

# Click Add to Cart button
cart_button = wait.until(
    EC.element_to_be_clickable((By.NAME, "add"))
)
cart_button.click()

print("Product successfully added to cart")

# Close browser
browser.quit()
