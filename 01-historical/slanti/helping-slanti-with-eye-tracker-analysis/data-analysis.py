#!/usr/bin/python3

import re

def parse_aoi_info(dic, obj, i):
    obj.netdwell_t = float(dic['Net Dwell Time [ms]'][i])
    obj.dwell_t    = float(dic['Dwell Time [ms]'][i])
    obj.glance_t   = float(dic['Glance Duration [ms]'][i])
    obj.diver_t    = float(dic['Diversion Duration [ms]'][i])
    obj.firstfix_t = float(dic['First Fixation Duration [ms]'][i])
    obj.glance_n   = float(dic['Glances Count'][i])
    obj.fixation_n = float(dic['Fixation Count'][i])
    obj.fixation_t = float(dic['Fixation Time [ms]'][i])
    # obj.entry_t  = float(dic['Entry Time [ms]'][i])
    # obj.visible_p = float(dic['Visible Time [%]'][i])
    # obj.fixation_p = float(dic['Fixation Time [%]'][i])
    # obj.netdwell_p = float(dic['Net Dwell Time [%]'][i])
    ### The properties below this should be global properties of the AOI
    # obj.coverage_p = float(dic['AOI Coverage [%]'])
    # obj.size_px    = float(dic['AOI Size [px]'])


file = open("data.txt", "r")
contents = file.read()
lines = contents.split('\n')
headings = lines[0].split('\t')
data = [line.split("\t") for line in lines[1:] if line != '']

# Gives us the trials we care about (the bunn & frog ones)
trials = [trial for trial in data if re.search('bunn|frog', trial[3])]


# Defining a mutable bag that can tell us what attributes it has
class Introspective(object):
    def __repr__(self):
        mytype = re.findall('(?<=\.)[^.\']*', str(self.__class__))[0]
        attrs  = [attr for attr in self.__dir__() if attr[0:2] != '__']
        output =  "%s object with attributes: " % mytype
        for attr in sorted(attrs): output += (attr + ', ')
        return output[:-2] + '\n'

class Subject(Introspective):   pass
class Trial(Introspective):     pass
class AOI(Introspective):       pass

subjects = []
sns = sorted(set([t[1] for t in trials]))
for sn in sns:
    subject = Subject()
    subjects.append(subject)
    subject.trials = []
    subject.name = sn
    tns = sorted(set([t[0] for t in trials if t[1] == sn]))
    for tn in tns:
        trialraw = [t for t in trials if t[1] == sn and t[0] == tn]
        trialzip = list(zip(headings, *trialraw))
        trialdic = {k:v for k,*v in trialzip}
        trial = Trial()
        trial.name          = trialdic['Trial'][0]
        trial.stimulus      = trialdic['Stimulus'][0]
        trial.visibletime_t = float(trialdic['Visible Time [ms]'][0])
        trial.duration      = float(trialdic['End Time [ms]'][0])
        # Now define three AOI objects, and parse information into them
        trial.AOI_good      = AOI()
        trial.AOI_bad       = AOI()
        trial.AOI_ugly      = AOI()
        parse_aoi_info(trialdic, trial.AOI_bad,  0)
        parse_aoi_info(trialdic, trial.AOI_good, 1)
        parse_aoi_info(trialdic, trial.AOI_ugly, 2)
        subject.trials.append(trial)


