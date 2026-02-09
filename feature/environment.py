from selenium import webdriver

from utilities.ConfigReader import read_configuration
from utilities.DriverFactory import init_driver


def before_scenario(context,scenario):
    browser=read_configuration('properties', 'browser')
    context.driver = init_driver(browser)
    context.driver.maximize_window()
    context.driver.get(read_configuration('properties','url'))