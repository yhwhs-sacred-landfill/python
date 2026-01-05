#!/usr/bin/python3.6

import os, sys, re

def list_options(type = 'all'):
    progname = os.path.basename(sys.argv[0])
    #progname = "./http"
    cmd = f"{progname} --help" \
          r" | grep -P '[-]., [-]{2}'" \
          r" | sed -r 's@.*([-].), ([-][-][a-z]+).*@\1 \2@g'"
    pipe = os.popen(cmd)
    opt_string = pipe.read()
    all_opts = opt_string.split()
    long_opts  = [opt for opt in all_opts if '--' in opt]
    short_opts = [opt for opt in all_opts if opt not in long_opts]
    if type == 'short':
        opts = short_opts
    elif type == 'long':
        opts = long_opts
    elif type == 'all':
        opts = all_opts
    else:
        raise Exception(f"Unrecognized option type: {type}")
    print(' '.join(opts))
    sys.exit(0)

class colors:
    names = ["black","red","green","yellow","blue",
             "purple","cyan","gray","unknown","white"]
    for (i,e) in enumerate(names):
        locals()[names[i]] = f"\033[01;3{i}m"
        locals()["light"+names[i]] = f"\033[00;3{i}m"
    end = "\033[00m"
    del i, e, names

def die(msg):
    _ = colors.end
    ERR = f"{colors.red}ERROR{_}"
    MSG = f"{colors.white}{msg}{_}"
    print(f"{ERR}: {MSG}")
    sys.exit(1)

def log(msg):
    _ = colors.end
    LOG = f"{colors.blue}[{colors.white}*{colors.blue}]{_}"
    MSG = f"{colors.white}{msg}{_}"
    print(f"{LOG} {MSG}")
    sys.exit(1)

def usage(msg = ""):
    # We can optionally pass in an explanation of what went wrong.
    log(msg) if msg else None
    progname = os.path.basename(sys.argv[0])
    usage_msg = f"""\
USAGE
    {progname} [OPTIONS]
OPTIONS
    -h, --help              Show this help
    -H, --host HOST         Specify the host to send request to
    -u, --uri URI           Destination URI
    -p, --params PARAMS     Parameters for GET / POST
    -t, --type TYPE         Specify GET or POST (default: POST)
    """.strip()
    print(usage_msg)
    sys.exit(1)

def do_get_post(config):
    CONTENT_LENGTH = len(config.params)
    URI = config.uri
    TYPE = config.type
    POST_PARAMETERS = config.params
    HOST = config.host
    REQUEST = f"""
POST {URI} HTTP/1.1
Host: {HOST}
User-Agent: 肏你媽/1.0
Accept: */*
X-XSRFToken: WhatsThePointOfThisTokenSystemExactly?
Cookie: _xsrf=WhatsThePointOfThisTokenSystemExactly?
Content-Length: {CONTENT_LENGTH}
Content-Type: application/x-www-form-urlencoded

{POST_PARAMETERS}
""".strip('\n')
    REQUEST = re.sub('\n', '\r\n', REQUEST)

# Main code

def parse_command_line():
    config = dict(
        uri     = "/",
        type    = "POST",
        params  = "",
    )

    # Tab completion
    if len(sys.argv) == 2 and re.findall('--list-.*', sys.argv[1]):
        opt_type = sys.argv[1].split('-')[-1]
        list_options(type = opt_type)

    args = enumerate(sys.argv[1:])
    for (i, arg) in args:

        if arg in ['-h', '--help']:
            usage()

        elif arg in ['-u', '--uri']:
            try: 
                config["uri"] = next(args)[1]
            except:
                print("What uri are you trying to give me?")
                sys.exit(1)

        elif arg in ['-p', '--params']:
            try: 
                config["params"] = next(args)[1]
            except:
                print("What parameters are you trying to give me?")
                sys.exit(1)

        else:
            die(f"Unknown Option: {arg}")

    return config

config = parse_command_line()

print(config)
# usage()

#import subprocess
#p = subprocess.run(config.cmd.split(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
#pid = os.spawnlp(os.P_NOWAIT, *config.cmd.split())
