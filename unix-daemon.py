#!/usr/bin/python3

import os
import re
import sys
import glob
import time
import signal
import logging
import argparse

import daemon
import daemon.pidfile

DAEMON_NAME = 'unix_daemon'

def ensure_exists(path):
    if not os.path.exists(path):
        os.makedirs(path, exist_ok = True)

def do_main_loop(config):

    logger = logging.getLogger(DAEMON_NAME)

    logger.setLevel(logging.INFO)
    fh = logging.FileHandler(config.log_file)
    fh.setLevel(logging.INFO)
    formatstr = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    formatter = logging.Formatter(formatstr)
    fh.setFormatter(formatter)

    logger.addHandler(fh)

    while True:

        logger.debug("this is a DEBUG message")

        logger.info("this is an INFO message")

        # logger.error("this is an ERROR message")

        time.sleep(5)


def parse_command_line(args):

    parser = argparse.ArgumentParser()

    parser.add_argument(
        '-p',
        '--pid-file',
        default = f'/var/run/{DAEMON_NAME}.pid',
        help = 'Location of daemon pid file.'
    )

    parser.add_argument(
        '-l',
        '--log-file',
        default = f'/var/log/{DAEMON_NAME}.log',
        help = 'Location of daemon log file.'
    )

    parser.add_argument(
        '-d',
        '--working-directory',
        default = f'/var/lib/{DAEMON_NAME}',
        help = 'Location of daemon working directory.'
    )

    parser.add_argument(
        '-k',
        '--kill',
        action = 'store_true',
        help = 'Kill daemon if currently running.'
    )

    parser.add_argument(
        '--is-active',
        action = 'store_true',
        help = 'Report whether daemon is running and exit.'
    )

    config = parser.parse_args(args)

    return config


def daemon_is_active(config):
    return os.path.exists(config.pid_file)


def get_daemon_pid(config):
    pid = int(open(config.pid_file).read().strip())
    return pid


def kill_self_if_running(config, sig = signal.SIGINT):

    """ Checks config.pid_file to see if we're already
        running, and kills the currently running instance
        of the daemon if one is found.
    """

    # can't kill ourselves unless we're already alive
    if not daemon_is_active(config):
        msg = "Kill requested but pidfile {0} does not exist."
        print(msg.format(config.pid_file))
        sys.exit(1)

    # if we are alive, kill ourselves
    pid = get_daemon_pid(config)
    print(f"Killing currently running instance {pid}")
    os.kill(pid, sig)
    sys.exit(0)


def die_if_already_running(config):

    """ Refuse to run if we're already running.
        Eventually would be nice to send the currently
        running daemon a message and add the requested
        work to its queue.
    """

    if os.path.exists(config.pid_file):
        print("Program {name} is already running.".format(
            name = os.path.basename(sys.argv[0]))
        )
        sys.exit(1)

def report_activity_and_die(config):
    """ The user just wants to know if we're running
        Report whether we're running, and die.
    """
    if daemon_is_active(config):
        print('active')
        sys.exit(0)
    else:
        print('inactive')
        sys.exit(1)

def main():

    config = parse_command_line(sys.argv[1:])

    ensure_exists(config.working_directory)

    if config.kill:
        kill_self_if_running(config)

    if config.is_active:
        report_activity_and_die(config)

    die_if_already_running(config)

    # prepare to run

    pidfile = daemon.pidfile.TimeoutPIDLockFile(config.pid_file)

    daemon_context = daemon.DaemonContext(
        working_directory = config.working_directory,
        umask = 0o777, # 0o002,
        pidfile = pidfile,
    )

    with daemon_context as context:

        do_main_loop(config)


if __name__ == "__main__":
    main()
