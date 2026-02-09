import time

from behave import *
from behave.exception import StepNotImplementedError
from selenium import webdriver
from selenium.webdriver.common.by import By
from feature.pages.SearchPage import SearchPage


@given(u'I got navigated to Home Page')
def step_impl(context):
    context.search= SearchPage(context.driver)
    assert context.search.verify_header() == "Qafox.com"

@when(u'I enter "{product}" into the search box field')
def step_impl(context, product):
    context.search.search_product(product)

@when(u'I click n Search button')
def step_impl(context):
    context.search.click_search()
    time.sleep(2)

@then(u'Valid product should get displayed in Search results')
def step_impl(context):
    try:
        product = context.search.validate_search_result()
        assert product.is_displayed()
        print("Valid product is displayed in the result")
    except Exception as e:
        print(e)
        msg = context.search.validate_no_product_msg()
        assert "There is no product that matches the search criteria." == msg
        print("There is no product that matches the search criteria")


