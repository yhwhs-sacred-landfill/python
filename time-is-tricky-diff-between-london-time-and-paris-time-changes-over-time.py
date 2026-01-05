#!/usr/bin/env python3

import pytz
import datetime

diffs = {}

#zone1 = pytz.timezone('America/New_York')
#zone2 = pytz.timezone('Europe/Paris')

#zone1 = pytz.timezone('Europe/Paris')
#zone2 = pytz.timezone('Europe/Berlin')

#zone1 = pytz.timezone('Europe/London')
#zone2 = pytz.timezone('Europe/Paris')

zone1 = pytz.timezone('Europe/London')
zone2 = pytz.timezone('Europe/Paris')


for year in range(1800, 2022):
    dt = datetime.datetime(year, 1, 1, 12, 0, 0)
    td = pd.Timedelta((zone2.normalize(zone1.localize(dt)) - zone2.localize(dt)))
    diffs[year] = td
    print(year, td)

