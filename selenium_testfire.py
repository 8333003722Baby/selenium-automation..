from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Launch Chrome
driver = webdriver.Chrome()

# 1. Open the TestFire site
driver.get("https://demo.testfire.net")
driver.maximize_window()
driver.save_screenshot("homepage.png")   # 📸 Screenshot
time.sleep(2)

# 2. Click on "Sign In"
signin_link = driver.find_element(By.LINK_TEXT, "Sign In")
signin_link.click()
driver.save_screenshot("login_page.png")   # 📸 Screenshot
time.sleep(2)

# 3. Enter login details
username = driver.find_element(By.NAME, "uid")
password = driver.find_element(By.NAME, "passw")
username.send_keys("jsmith")
password.send_keys("Demo1234")
password.send_keys(Keys.RETURN)
time.sleep(2)
driver.save_screenshot("after_login.png")   # 📸 Screenshot

# 4. Navigate to "View Account Summary"
account_summary = driver.find_element(By.LINK_TEXT, "View Account Summary")
account_summary.click()
driver.save_screenshot("account_summary.png")   # 📸 Screenshot
time.sleep(2)

# 5. Navigate to "Transfer Funds"
transfer_funds = driver.find_element(By.LINK_TEXT, "Transfer Funds")
transfer_funds.click()
driver.save_screenshot("transfer_funds.png")   # 📸 Screenshot
time.sleep(2)

# 6. Navigate to "View Recent Transactions"
recent_txn = driver.find_element(By.LINK_TEXT, "View Recent Transactions")
recent_txn.click()
driver.save_screenshot("recent_transactions.png")   # 📸 Screenshot
time.sleep(2)

# 7. Navigate to "Log Out"
logout = driver.find_element(By.LINK_TEXT, "Sign Off")
logout.click()
driver.save_screenshot("logout.png")   # 📸 Screenshot
time.sleep(2)

# Close the browser
driver.quit()