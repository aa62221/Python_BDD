import time

from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By

from feature.pages.AccountPage import AccountPage
from feature.pages.HomePage import HomePage
from feature.pages.LoginPage import LoginPage


@given(u'I am on the login page')
def step_impl(context):
    context.home=HomePage(context.driver)
    context.home.click_On_My_Account()
    context.home.click_On_Login()
    time.sleep(2)

@when(u'I enter credentials "{email}" and "{password}"')
def step_impl(context,email, password):
    context.login =LoginPage(context.driver)
    context.login.enter_email(email)
    context.login.enter_password(password)
    time.sleep(2)

@when(u'I click the login button')
def step_impl(context):
    context.login.click_login()
    time.sleep(2)


@then(u'I should be redirected to the dashboard')
def step_impl(context):
    context.act = AccountPage(context.driver)
    context.act.verify_edit_account_option_in_accounts_page()
    time.sleep(2)





