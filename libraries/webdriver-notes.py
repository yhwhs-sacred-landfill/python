#!/usr/bin/env python2

from selenium import webdriver

url = 'https://www.evernote.com/Login.action?targetUrl=%2FHome.action'
un = 'letshaveanadventure'
pw = 'good_job_hackers!...and_fuck_evernote_for_not_supporting_linux'

browser = webdriver.Chrome()
browser.implicitly_wait(5)
browser.get(url)
browser.find_element_by_id('username').send_keys(un)
browser.find_element_by_name('password').send_keys(pw)
browser.find_element_by_id('login').click()
# browser.find_element_by_id('PseudoFlvPlayerProg').click()
# browser.find_element_by_class_name('super-emphasize').click() 

print browser.page_source
browser.close()
