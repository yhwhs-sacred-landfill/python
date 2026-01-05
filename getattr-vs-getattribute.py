#!/usr/bin/python3.6

# http://stackoverflow.com/questions/3278077/difference-between-getattr-vs-getattribute

# A key difference between __getattr__ and __getattribute__ 
# is that __getattr__ is only invoked if the attribute wasn't
# found the usual ways. It's good for implementing a fallback
# for missing attributes, and is probably the one of two you want.

# __getattribute__ is invoked before looking at the actual
# attributes on the object, and so can be tricky to implement
# correctly. You can end up in infinite recursions very easily.

# You almost certainly want __getattr__.


