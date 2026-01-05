#!/usr/bin/python3

try:
    import xmltodict
except ImportError:
    __import__("os").system('sudo pip install xmltodict')
    import xmltodict

### Simple example, from a subset of openbox's menu.xml ###
xml = xmltodict.parse("""
<menu id="apps-accessories-menu" label="Accessories">
  <item label="Chromium">
    <action name="Execute">
      <command>chromium</command>
      <startupnotify>
        <enabled>yes</enabled>
      </startupnotify>
    </action>
  </item>
</menu>
"""
)
list(xml.keys())    # ['menu']
menu = xml['menu']
list(menu.keys())   # ['@id', '@label', 'item']
item = xml['menu']['item']
xml['menu']['item']['action']

### A bit fancier
import os
xml_file = "{0}/.config/openbox/menu.xml".format(os.getenv("HOME"))
xml = xmltodict.parse(open(xml_file, 'r').read())

xml['openbox_menu']['menu'][0]['item']['action']['command']

for node in xml['openbox_menu']['menu']:
    item = node['item']
    if isinstance(item, OrderedDict):
        action = item['action']
        if 'command' in action.keys():
            print(action['command'])
    elif isinstance(item, list):
        for subnode in item:
            action = subnode['action']
            if 'command' in action.keys():
                print("  " + action['command'])

