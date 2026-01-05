#!/usr/bin/env python3

import os
import re
import sys
import bs4
import glob
import json
import shutil
import random
import requests
import datetime
import multiprocessing as mp
from collections import defaultdict
from functools import lru_cache

from concurrent.futures import ThreadPoolExecutor, as_completed

# https://threadreaderapp.com/user/selfdeclaredref

selfdeclaredref = [
    'https://threadreaderapp.com/thread/1265801556634501120.html',
    'https://threadreaderapp.com/thread/1267956946457559043.html',
    'https://threadreaderapp.com/thread/1269122216224055297.html',
    'https://threadreaderapp.com/thread/1270116986677334021.html',
    'https://threadreaderapp.com/thread/1270639478638620672.html',
    'https://threadreaderapp.com/thread/1270857111229157376.html',
    'https://threadreaderapp.com/thread/1280642793686401024.html',
    'https://threadreaderapp.com/thread/1283230739039911937.html',
    'https://threadreaderapp.com/thread/1284385818010882048.html',
    'https://threadreaderapp.com/thread/1286147782160666624.html',
    'https://threadreaderapp.com/thread/1286945697397342208.html',
    'https://threadreaderapp.com/thread/1290344057781313536.html',
    'https://threadreaderapp.com/thread/1290404181334003713.html',
    'https://threadreaderapp.com/thread/1290525018078806016.html',
    'https://threadreaderapp.com/thread/1294711177906466816.html',
    'https://threadreaderapp.com/thread/1295081810574159873.html',
    'https://threadreaderapp.com/thread/1295082405666131969.html',
    'https://threadreaderapp.com/thread/1295283766110425089.html',
    'https://threadreaderapp.com/thread/1298330977895424013.html',
    'https://threadreaderapp.com/thread/1299171470350807041.html',
    'https://threadreaderapp.com/thread/1299922433852440578.html',
    'https://threadreaderapp.com/thread/1305044847997452288.html',
]


# https://threadreaderapp.com/user/kittylists

kittylists = [
    'https://threadreaderapp.com/thread/1286183780915372033.html',
    'https://threadreaderapp.com/thread/1289078686025572357.html',
    'https://threadreaderapp.com/thread/1291230876378906625.html',
    'https://threadreaderapp.com/thread/1291963927492825089.html',
    'https://threadreaderapp.com/thread/1293750190646665217.html',
    'https://threadreaderapp.com/thread/1294737738403438592.html',
    'https://threadreaderapp.com/thread/1295209154777292801.html',
    'https://threadreaderapp.com/thread/1295438086038409218.html',
    'https://threadreaderapp.com/thread/1296628991445491712.html',
    'https://threadreaderapp.com/thread/1297250174004113408.html',
    'https://threadreaderapp.com/thread/1297720873789472768.html',
    'https://threadreaderapp.com/thread/1298063629749633024.html',
    'https://threadreaderapp.com/thread/1298120177528143874.html',
    'https://threadreaderapp.com/thread/1298428361270636544.html',
    'https://threadreaderapp.com/thread/1298433143905456128.html',
    'https://threadreaderapp.com/thread/1298481982473609216.html',
    'https://threadreaderapp.com/thread/1298781653855170560.html',
    'https://threadreaderapp.com/thread/1298836997994237953.html',
    'https://threadreaderapp.com/thread/1298851037877399552.html',
    'https://threadreaderapp.com/thread/1299173706611056640.html',
    'https://threadreaderapp.com/thread/1299199513962315776.html',
    'https://threadreaderapp.com/thread/1299475906612740096.html',
    'https://threadreaderapp.com/thread/1299517132309319680.html',
    'https://threadreaderapp.com/thread/1299527720599080961.html',
    'https://threadreaderapp.com/thread/1299544881610727424.html',
    'https://threadreaderapp.com/thread/1299563847171280898.html',
    'https://threadreaderapp.com/thread/1299631017850880002.html',
    'https://threadreaderapp.com/thread/1299875753950027776.html',
    'https://threadreaderapp.com/thread/1299902532920066048.html',
    'https://threadreaderapp.com/thread/1299935369568219137.html',
    'https://threadreaderapp.com/thread/1299944193435955201.html',
    'https://threadreaderapp.com/thread/1300262854038233088.html',
    'https://threadreaderapp.com/thread/1300299726340800513.html',
    'https://threadreaderapp.com/thread/1300921487117881344.html',
    'https://threadreaderapp.com/thread/1301007861032480769.html',
    'https://threadreaderapp.com/thread/1301254101561348097.html',
    'https://threadreaderapp.com/thread/1301312105409212417.html',
    'https://threadreaderapp.com/thread/1301325491090063360.html',
    'https://threadreaderapp.com/thread/1301329297584525312.html',
    'https://threadreaderapp.com/thread/1301664696756363266.html',
    'https://threadreaderapp.com/thread/1301707446960881666.html',
    'https://threadreaderapp.com/thread/1302081380071829504.html',
    'https://threadreaderapp.com/thread/1302111448995303425.html',
    'https://threadreaderapp.com/thread/1302422398738685952.html',
    'https://threadreaderapp.com/thread/1302438166205329408.html',
    'https://threadreaderapp.com/thread/1302462716662091776.html',
    'https://threadreaderapp.com/thread/1303434226038054912.html',
    'https://threadreaderapp.com/thread/1304595685925289984.html',
    'https://threadreaderapp.com/thread/1304607814975852544.html',
    'https://threadreaderapp.com/thread/1304901870528339969.html',
    'https://threadreaderapp.com/thread/1304939423805501440.html',
    'https://threadreaderapp.com/thread/1304957000212647938.html',
    'https://threadreaderapp.com/thread/1304984164043649025.html',
    'https://threadreaderapp.com/thread/1305051478537547782.html',
    'https://threadreaderapp.com/thread/1305334409021632518.html',
    'https://threadreaderapp.com/thread/1305410968092958720.html',
    'https://threadreaderapp.com/thread/1305618540611825665.html',
    'https://threadreaderapp.com/thread/1305732534907449351.html',
    'https://threadreaderapp.com/thread/1305737356222164993.html',
    'https://threadreaderapp.com/thread/1305998225422209025.html',
    'https://threadreaderapp.com/thread/1306031327406301184.html',
    'https://threadreaderapp.com/thread/1306046588125495296.html',
    'https://threadreaderapp.com/thread/1306121255699980291.html',
    'https://threadreaderapp.com/thread/1306200149765414913.html',
    'https://threadreaderapp.com/thread/1306484246240874501.html',
    'https://threadreaderapp.com/thread/1306790769836072963.html',
    'https://threadreaderapp.com/thread/1307106986312556544.html',
    'https://threadreaderapp.com/thread/1307140142394736640.html',
    'https://threadreaderapp.com/thread/1307166778905124864.html',
    'https://threadreaderapp.com/thread/1307422151897567232.html',
    'https://threadreaderapp.com/thread/1307513308916797441.html',
    'https://threadreaderapp.com/thread/1307526805285265409.html',
    'https://threadreaderapp.com/thread/1307542240030461953.html',
    'https://threadreaderapp.com/thread/1307875213418221568.html',
    'https://threadreaderapp.com/thread/1308570654816399360.html',
    'https://threadreaderapp.com/thread/1308580719728324608.html',
    'https://threadreaderapp.com/thread/1308619455778320385.html',
    'https://threadreaderapp.com/thread/1308858571225010177.html',
    'https://threadreaderapp.com/thread/1308945949192933376.html',
    'https://threadreaderapp.com/thread/1308956635222532097.html',
    'https://threadreaderapp.com/thread/1308969000710225920.html',
    'https://threadreaderapp.com/thread/1308978308088987650.html',
    'https://threadreaderapp.com/thread/1308990439047991296.html',
    'https://threadreaderapp.com/thread/1309012584994091013.html',
    'https://threadreaderapp.com/thread/1309272753308971008.html',
    'https://threadreaderapp.com/thread/1309336622014410752.html',
    'https://threadreaderapp.com/thread/1309341824381665280.html',
    'https://threadreaderapp.com/thread/1309352760337248256.html',
    'https://threadreaderapp.com/thread/1309629262983438337.html',
    'https://threadreaderapp.com/thread/1309659542091829248.html',
    'https://threadreaderapp.com/thread/1309665559869493248.html',
    'https://threadreaderapp.com/thread/1309690174910029829.html',
    'https://threadreaderapp.com/thread/1309712637207306240.html',
    'https://threadreaderapp.com/thread/1310004240509595650.html',
    'https://threadreaderapp.com/thread/1310044003094593536.html',
    'https://threadreaderapp.com/thread/1310068374722867201.html',
    'https://threadreaderapp.com/thread/1310293978953129985.html',
    'https://threadreaderapp.com/thread/1310796221150232576.html',
    'https://threadreaderapp.com/thread/1310823308741414912.html',
    'https://threadreaderapp.com/thread/1311493110019489792.html',
    'https://threadreaderapp.com/thread/1311546191289544706.html',
    'https://threadreaderapp.com/thread/1311884941836263427.html',
    'https://threadreaderapp.com/thread/1312247205873348609.html',
    'https://threadreaderapp.com/thread/1312599075280220161.html',
    'https://threadreaderapp.com/thread/1313353325757173761.html',
    'https://threadreaderapp.com/thread/1313708571444404225.html',
    'https://threadreaderapp.com/thread/1313951351341158401.html',
    'https://threadreaderapp.com/thread/1313997088066166786.html',
]

# must be a threadreaderapp url


def get_link_from_url(url):

    page = requests.get(url).content.decode()
    soup = bs4.BeautifulSoup(page, 'html.parser')


    count = soup.find('span', attrs={'class':'count'})
    threadinfo = soup.find('span', attrs={'class':'thread-info'})
    threadinfo.find()

    try:
        num_tweets = count.text.strip().split('\n')[0].strip(',')
    except:
        num_tweets = None

    videos = soup.find_all('video')
    num_videos = len(videos)

    try:
        titles = soup.find('div', attrs={'id': 'tweet_1'}).text.strip().split('\n')
        titles = [t for t in titles if t]
    except:
        print(f"Failed for {url}")
        return None

    link_components = [f"{num_videos} videos"]
    if num_tweets:
        link_components.append(num_tweets)

    link_text = ', '.join(link_components)

    if len(titles) > 0:
        title = titles[0]
        link_text = f"{link_text}: {title}"

    html = f"""<a href="{url}">{link_text}</a>"""

    print(f"Generated html: {html}")

    return html


def get_links_from_urls(urls):
    links = []
    executor = ThreadPoolExecutor(max_workers = 8*os.cpu_count())
    futures = [executor.submit(get_link_from_url, url) for url in urls]
    for future in as_completed(futures):
        result = future.result()
        if result:
            links.append(result)
    return links

links_viti  = get_links_from_urls(selfdeclaredref)
links_kitty = get_links_from_urls(kittylists)

html_viti  = '\n\t<br>'.join(links_viti)
html_kitty = '\n\t<br>'.join(links_kitty)

html = f"""
<html>
  <head>
  </head>

    <h3>selfdeclaredref</h3>
    <div id='viti'>
    {html_viti}
    </div>

    <h3>kittylists</h3>
    <div id='kitty'>
    {html_kitty}
    </div>

  <body>
  </body>
</html>
"""

with open('index.html', 'w') as fp:
    fp.write(html)

