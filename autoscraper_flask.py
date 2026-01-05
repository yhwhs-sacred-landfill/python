#!/usr/bin/env python3

import re
from autoscraper import AutoScraper
from flask import Flask, request


url = 'https://www.xvideos.com/c/Asian_Woman-32'

wanted_list = [
    '19 Year Old Korean Girl With PERFECT Big Tits Fucks To Get Into Calendar',
    'https://www.xvideos.com/video54820709/19_year_old_korean_girl_with_perfect_big_tits_fucks_to_get_into_calendar',
]

scraper = AutoScraper()
result = scraper.build(url=url, wanted_list=wanted_list)

# get results grouped per rule so we'll know which one to use
results = scraper.get_result_similar("https://www.xvideos.com/c/Asian_Woman-32/2", grouped=True)
aliases = {}
for k, v in results.items():
    if v and re.search('https', v[0]):
        # don't add duplicates
        if 'url' in aliases.values():
            continue
        aliases[k] = 'url'
    else:
        aliases[k] = 'title'

scraper.set_rule_aliases(aliases)


#####################################################

if False:
    # How to get a common prefix for all the learned scraper rules.

    def get_shared_prefix(rule1, rule2):
        rules = list(locals().values())
        max_rule_length = max([len(rule) for rule in rules])
        for n, (a, b) in enumerate(zip(rule1['content'], rule2['content'])):
            if str(a) == str(b):
                n += 1
            else:
                all = False
                break
        else:
            all = True
        prefix_len = n
        return {'shared':prefix_len, 'all':all}

    rules = [rule for rule in scraper.stack_list]
    prefixes = {}
    for i, j in itertools.product(range(len(rules)), range(len(rules))):
        prefixes[i,j] = get_shared_prefix(rules[i], rules[j])

    idx = min(v['shared'] for v in prefixes.values())

    # remove all but common prefix
    scraper.stack_list[0]['content'] = scraper.stack_list[0]['content'][:idx]
    scraper.stack_list = scraper.stack_list[:1]

    # Lol ok this doesn't work. Learn more.

#####################################################


scraper.save('thisscraper')

scraper = AutoScraper()
scraper.load('thisscraper')

app = Flask(__name__)



def do_query(query):
    url = f'https://www.xvideos.com/?k={query}'
    results = scraper.get_result_similar(url, group_by_alias=True)
    return aggregate_results(results)


def aggregate_results(results):
    final_results = []
    for i in range(len(list(results.values())[0])):
        final_results.append({alias: results[alias][i] for alias in results})
    return final_results

  
@app.route('/', methods=['GET'])
def search_api():
    query = request.args.get('q')
    return dict(result=do_query(query))
  
if __name__ == '__main__':
    app.run(port=8080, host='0.0.0.0')
