#!/usr/bin/env python3

class SingleEventLoopPolicy(asyncio.events.BaseDefaultEventLoopPolicy):
    def __init__(self):
        self.loop = asyncio.get_event_loop()
    def get_event_loop(self):
        return self.loop
    def new_event_loop(self):
        return self.loop
    def set_event_loop(self, loop):
        return self.loop

policy = SingleEventLoopPolicy()
asyncio.set_event_loop_policy(policy)
loop = asyncio.get_event_loop()
assert loop is policy.loop
