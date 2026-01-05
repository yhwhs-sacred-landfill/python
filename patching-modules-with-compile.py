#!/usr/bin/env python3

import re
import inspect
import datetime

import quantconnect.api
file = quantconnect.api.__file__

bad_source = inspect.getsource(quantconnect.api)
good_source = re.sub("(request = requests.get)", r"import requests; \1", bad_source)
new_code_object = compile(good_source, file, 'exec')
exec(new_code_object, quantconnect.api.__dict__)

Api = quantconnect.api.Api

#####

api = Api(56840, '7a309448be1a2f89a894585f9d98c24a')

symbol = 'AAPL'

# set day to yesterday
day = datetime.date.today() + datetime.timedelta(-1)

api.download_data(symbol, 'equity', 'usa', 'minute', day, symbol)
