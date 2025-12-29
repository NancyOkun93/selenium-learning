from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev")
print("Loaded:", driver.title)

input("Press ENTER to close...")
driver.quit()