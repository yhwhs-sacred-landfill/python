#!/usr/bin/python2

import expyriment

exp = expyriment.design.Experiment(name="First Experiment")
expyriment.control.initialize(exp)
expyriment.control.start(exp)
expyriment.control.end()
