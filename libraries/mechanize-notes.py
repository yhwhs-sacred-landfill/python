#!/usr/bin/env python2

import mechanize
import re

# Set-up the browser object
useragent = [('User-agent', 'Firefox')]
br = mechanize.Browser()        # New browser instance
br.set_handle_robots(False)     # Ignore robots.txt
br.set_handle_refresh(False)    # It can sometimes hang without this
br.addheaders = useragent       # Lie about ourselves


# SUBMITTING FORMS: MINIMAL EXAMPLE
br.open("http://www.google.com")            # Having lied, get google
for f in br.forms(): print f                # Print all forms
br.select_form('f')                         # Select a form
br.form['q'] = 'foo'                        # Enter data into the form
br.submit()  


# FORMS!!!
for form in br.forms():
    print "Form name:", form.name
    print form


br.select_form("f")             # Works when form has a name
br.form = list(br.forms())[0]   # Works when form is unnamed


# CONTROLS IN FORMS!!!
for control in br.form.controls:
    print control
    print "type=%s, name=%s value=%s" % \
        (control.type, control.name, br[control.name])

# Controls can be found by name
control = br.form.find_control("controlname")
print control.name
print control.type

# Having a select control tells you what values can be selected
if control.type == "select":
    for item in control.items:
    print " name=%s values=%s" % \
        (item.name, str([label.text  for label in item.get_labels()]))

# Because 'Select' type controls can have multiple selections, 
# they must be set with a list, even if it is one element.
print control.value
print control                           # Selected value is starred
control.value = ["ItemName"]            # Set the control's value
print control
br[control.name] = ["ItemName"]         # Equivalent way

# Text controls can be set as a string
if control.type == "text":
    control.value = "stuff here"
br["controlname"] = "stuff here"  # equivalent

# Controls can be set to readonly and disabled
control.readonly = False
control.disabled = True

# OR disable all of them like so
for control in br.form.controls:
    if control.type == "submit":
        control.disabled = True

# Follow the first link on a page matching a regex
resp = None
for link in br.links():
    siteMatch = re.compile('foofighters').search(link.url)
    if siteMatch:
        resp = br.follow_link(link)
        break
newurl = resp.geturl()
content = resp.get_data()

f = open('foo.html','w')
f.write(content)
f.close()

# Dealing with links
for link in br.links(): print link
links = list(br.links())
link_urls = [link.url for link in links]
link_text = [link.text for link in links]

# follow_link and click_link
request = br.click_link(link)
response = br.follow_link(link)
print response.geturl()


# Another way to follow the nth link on a page matching a regex
br.open("http://santabarbara.craigslist.org")
print br.title()
response = br.follow_link(text_regex="women.*women", nr=0)
print br.title()
response = br.follow_link(text_regex="women.*women", nr=0)
print br.title()

print response.geturl()     # The url we're now on
print response.get_data()   # Webpage
print response.info()       # Headers
print response.read()       # Body
print response.code         # Response Code

