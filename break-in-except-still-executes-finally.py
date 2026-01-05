#!/usr/bin/python3

n = 0 
while True: 
    try: 
        if n == 7:
            raise Exception
    except: 
        print('exception')
        break 
    finally: 
        print(n) 
        n += 1 

