#!/usr/bin/python3

__all__ = (
    'Browser',
    'Google',
    'USER_AGENT',
)

import os
import re
import bs4
import shutil
import requests
import selenium.webdriver

USER_AGENT = (
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) '
    'AppleWebKit/537.36 (KHTML, like Gecko) '
    'Chrome/35.0.1916.47 Safari/537.36'
)


class Browser:

    def __init__(self, type='chrome', headless=True, user_agent=None):

        if user_agent is None:
            user_agent = USER_AGENT

        self.type = type
        self.Type = type.capitalize()
        self.module = getattr(selenium.webdriver, type)
        self.options = self.module.options.Options()

        if headless:
            self.options.add_argument("--headless")

        from system import get_screen_resolution

        resolution = 'x'.join(map(str, get_screen_resolution()))
        self.options.add_argument(f"--window-size={resolution}")
        self.options.add_argument(f'--user-agent={user_agent}')
        self.options.add_argument("--disable-dev-shm-usage")

        self.driver_path = shutil.which('chromedriver')

        browser_class = getattr(selenium.webdriver, self.Type)

        self.driver = browser_class(
            options = self.options,
            executable_path = self.driver_path,
        )


    def __getattr__(self, attr):
        return getattr(self.driver, attr)


    def __dir__(self):
        return super().__dir__() + self.driver.__dir__()


    def soup(self):
        page = self.driver.page_source
        soup = bs4.BeautifulSoup(page, 'html.parser')
        return soup


    def google(self, query):
        url = Google.query_to_url(query)
        self.get(url)

    def screenshot_search_results(self, query, output_dir='screenshots', timeout = 5):

        results = self.google(query)

        os.makedirs(output_dir, exist_ok = True)

        self.driver.set_page_load_timeout(timeout)

        for n, packet in enumerate(results):
            link = packet['link']
            title = packet['title']
            try:
                self.get(link)
            except:
                print(f"url failed: {link}")
                continue
            screenshot_path = os.path.join(output_dir, f'{n:05d}.png')
            self.driver.save_screenshot(screenshot_path)
            print(f"Saved screenshot of page '{title}'")


    def scroll(self, fraction = 0.5):
        javascript = f"""
            window.scrollTo(0, {fraction}*document.body.scrollHeight);
        """
        self.driver.execute_script(javascript)


class Google:

    @classmethod
    def query_to_url(cls, query):
        url_prefix = 'https://www.google.com/search?q='
        query_formatted = re.sub(' ', '+', query)
        url = f"{url_prefix}{query_formatted}"
        return url

    @classmethod
    def page(cls, query):
        url = cls.query_to_url(query)
        response = requests.get(url, headers={'User-Agent': USER_AGENT})
        return response.content.decode(encoding="ISO-8859-1")

    @classmethod
    def search(cls, query):

        def get_header(g):
            return g.find('div', attrs = {'class': 'r'})

        def get_link(h):
            try: return g.find('a').get('href')
            except: return None

        def get_title(h):
            try: return g.find('a').get('href')
            except: return None

        def get_title_and_link(g):

            h = get_header(g)

            try: link = h.find('a').get('href')
            except: link = None

            try: title = h.find('span').text
            except: title = None

            return {'title': title, 'link': link}

        soup = cls.soup(query)
        gs = soup.find_all('div', attrs = {'class': 'g'})
        search_results = [get_title_and_link(g) for g in gs]
        return search_results

    @classmethod
    def soup(cls, query):
        page = cls.page(query)
        soup = bs4.BeautifulSoup(page, 'html.parser')
        return soup

    @classmethod
    def num_results(cls, query):
        soup = cls.soup(query)
        soup.find_all('div', attrs = {'id': 'resultStats'})
        num_results_string = soup.find_all('div', id = 'resultStats')[0].text
        num_results_string = num_results_string.split(' ')[1].replace(',', '')
        return int(num_results_string)


def _examples_main():

    shiba_inu = google_num_results('shiba_inu')
    dog = google_num_results('dog')
    print(shiba_inu/dog)

    shiba_inu = google_num_results('shiba_inu site:cnn.com')
    dog = google_num_results('dog site:cnn.com')
    print(shiba_inu/dog)

    shiba_inu = google_num_results('shiba_inu site:dogsey.com')
    dog = google_num_results('dog site:dogsey.com')
    print(shiba_inu/dog)


def _examples_browser():

    browser = Browser(headless = True)

    results = browser.google("Chrono Trigger")

    browser.screenshot_search_results("Chrono Trigger")

    browser.driver.get("http://boards.4chan.org/b/")

    browser.scroll(0.5)

