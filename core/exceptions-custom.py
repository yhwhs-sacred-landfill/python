#!/usr/bin/python3

def oneover(x): return 1/x


class MyError(Exception):
    def __init__(self, value):
        self.value = value
    def __str__(self):
        return repr(self.value)


def main():
    try:
        inval  = int(input("Gimmie a number: "))
        if (inval == 0) or (inval == 69):
            raise MyError(inval)
        outval = oneover(inval)
        print(outval)
    except MyError as e:
        print("Yo! Value %s is too gay." % e.value)
    except ValueError:
        print("Yo bitch... That's not a fucking number.")
        main()
    else:
        # Executed iff try succeeds, but exceptions aren't caught
        print("Exiting successfully!")
    finally:
        # Executed whether or not there was an exception
        print("Finally entered")

main()
