#!/usr/bin/python3

# generalized-unpacking, syntax: expand iterators
a, *b, c = range(10)    # 0, [1, 2, 3, 4, 5, 6, 7, 8], 9
d = [*range(10)]        # this expands iterators and generators

# generalized-unpacking, syntax: unwrap singletons
listy = [4]             # if we expect a list to have one element
x = listy[0]            # this feels a bit clunky, and works even if len(mylist) > 1
[y] = listy             # but this is effectively a combined getitem and assert

# generalized-unpacking, syntax, set: empty set literal
{*()}

# underscores-in-numbers: surprised face emoji is now a valid number
0_0
0_0.
.0_0

# timestring: python library for parsing various forms of informal date strings
import timestring
timestring.Date('two years from now').month                 # two years from now, as integer
timestring.Date('monday, aug 15th 2015 at 8:40 pm').year    # year as integer
timestring.Date('monday, aug 15th 2015 at 8:40 pm').date    # datetime object
timestring.Date('2018-05-23').date                          # datetime object
timestring.Range('next week')                               # range object
timestring.Range('next week').start.date                    # start date of next week
timestring.Range('next week').end.date                      # end date of next week

# memory: get real memory footprint of an arbitrary python object
import pympler.asizeof
getsize = pympler.asizeof.asizeof

# pdb: scripting pdb
python -m pdb test.py <<< 'b 18;; c;; j 20;; !func = g;; c;;'

# lint, indent: how to auto-reindent a python program
pip3 install --user yapf
yapf file.py        # prints reformatted code to stdout
yapf -i file.py     # modifies the file in place

