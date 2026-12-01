from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.support.ui import WebDriverWait


def before_scenario(context, scenario):
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = "com.ourbus.commuter"
    options.no_reset = False  # limpa os dados do app: primeira abertura, sem login
    options.auto_grant_permissions = True

    context.driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    context.wait = WebDriverWait(context.driver, 10)


def after_scenario(context, scenario):
    context.driver.quit()