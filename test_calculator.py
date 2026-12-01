from appium import webdriver
from appium.options.common.base import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy


options = AppiumOptions()
options.load_capabilities({
	"platformName": "Android",
	"appium:automationName": "UiAutomator2",
})

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

el1 = driver.find_element(by=AppiumBy.ID, value="com.miui.calculator:id/btn_7_s")
el1.click()
el2 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value="multiplicação")
el2.click()
el3 = driver.find_element(by=AppiumBy.ID, value="com.miui.calculator:id/btn_8_s")
el3.click()
el4 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value="igual a")
el4.click()

driver.quit()