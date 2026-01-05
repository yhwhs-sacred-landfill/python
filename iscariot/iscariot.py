#!/usr/bin/env python3

import os
import re
import sys
import bs4
import glob
import json
import shutil
import random
import requests
import datetime
import multiprocessing as mp
from collections import defaultdict
from functools import lru_cache

from concurrent.futures import ThreadPoolExecutor, as_completed

# https://threadreaderapp.com/user/selfdeclaredref

selfdeclaredref = [
    'https://threadreaderapp.com/thread/1265801556634501120.html',
    'https://threadreaderapp.com/thread/1267956946457559043.html',
    'https://threadreaderapp.com/thread/1269122216224055297.html',
    'https://threadreaderapp.com/thread/1270116986677334021.html',
    'https://threadreaderapp.com/thread/1270639478638620672.html',
    'https://threadreaderapp.com/thread/1270857111229157376.html',
    'https://threadreaderapp.com/thread/1280642793686401024.html',
    'https://threadreaderapp.com/thread/1283230739039911937.html',
    'https://threadreaderapp.com/thread/1284385818010882048.html',
    'https://threadreaderapp.com/thread/1286147782160666624.html',
    'https://threadreaderapp.com/thread/1286945697397342208.html',
    'https://threadreaderapp.com/thread/1290344057781313536.html',
    'https://threadreaderapp.com/thread/1290404181334003713.html',
    'https://threadreaderapp.com/thread/1290525018078806016.html',
    'https://threadreaderapp.com/thread/1294711177906466816.html',
    'https://threadreaderapp.com/thread/1295081810574159873.html',
    'https://threadreaderapp.com/thread/1295082405666131969.html',
    'https://threadreaderapp.com/thread/1295283766110425089.html',
    'https://threadreaderapp.com/thread/1298330977895424013.html',
    'https://threadreaderapp.com/thread/1299171470350807041.html',
    'https://threadreaderapp.com/thread/1299922433852440578.html',
    'https://threadreaderapp.com/thread/1305044847997452288.html',
]


# https://threadreaderapp.com/user/kittylists

kittylists = [
    'https://threadreaderapp.com/thread/1286183780915372033.html',
    'https://threadreaderapp.com/thread/1289078686025572357.html',
    'https://threadreaderapp.com/thread/1291230876378906625.html',
    'https://threadreaderapp.com/thread/1291963927492825089.html',
    'https://threadreaderapp.com/thread/1293750190646665217.html',
    'https://threadreaderapp.com/thread/1294737738403438592.html',
    'https://threadreaderapp.com/thread/1295209154777292801.html',
    'https://threadreaderapp.com/thread/1295438086038409218.html',
    'https://threadreaderapp.com/thread/1296628991445491712.html',
    'https://threadreaderapp.com/thread/1297250174004113408.html',
    'https://threadreaderapp.com/thread/1297720873789472768.html',
    'https://threadreaderapp.com/thread/1298063629749633024.html',
    'https://threadreaderapp.com/thread/1298120177528143874.html',
    'https://threadreaderapp.com/thread/1298428361270636544.html',
    'https://threadreaderapp.com/thread/1298433143905456128.html',
    'https://threadreaderapp.com/thread/1298481982473609216.html',
    'https://threadreaderapp.com/thread/1298781653855170560.html',
    'https://threadreaderapp.com/thread/1298836997994237953.html',
    'https://threadreaderapp.com/thread/1298851037877399552.html',
    'https://threadreaderapp.com/thread/1299173706611056640.html',
    'https://threadreaderapp.com/thread/1299199513962315776.html',
    'https://threadreaderapp.com/thread/1299475906612740096.html',
    'https://threadreaderapp.com/thread/1299517132309319680.html',
    'https://threadreaderapp.com/thread/1299527720599080961.html',
    'https://threadreaderapp.com/thread/1299544881610727424.html',
    'https://threadreaderapp.com/thread/1299563847171280898.html',
    'https://threadreaderapp.com/thread/1299631017850880002.html',
    'https://threadreaderapp.com/thread/1299875753950027776.html',
    'https://threadreaderapp.com/thread/1299902532920066048.html',
    'https://threadreaderapp.com/thread/1299935369568219137.html',
    'https://threadreaderapp.com/thread/1299944193435955201.html',
    'https://threadreaderapp.com/thread/1300262854038233088.html',
    'https://threadreaderapp.com/thread/1300299726340800513.html',
    'https://threadreaderapp.com/thread/1300921487117881344.html',
    'https://threadreaderapp.com/thread/1301007861032480769.html',
    'https://threadreaderapp.com/thread/1301254101561348097.html',
    'https://threadreaderapp.com/thread/1301312105409212417.html',
    'https://threadreaderapp.com/thread/1301325491090063360.html',
    'https://threadreaderapp.com/thread/1301329297584525312.html',
    'https://threadreaderapp.com/thread/1301664696756363266.html',
    'https://threadreaderapp.com/thread/1301707446960881666.html',
    'https://threadreaderapp.com/thread/1302081380071829504.html',
    'https://threadreaderapp.com/thread/1302111448995303425.html',
    'https://threadreaderapp.com/thread/1302422398738685952.html',
    'https://threadreaderapp.com/thread/1302438166205329408.html',
    'https://threadreaderapp.com/thread/1302462716662091776.html',
    'https://threadreaderapp.com/thread/1303434226038054912.html',
    'https://threadreaderapp.com/thread/1304595685925289984.html',
    'https://threadreaderapp.com/thread/1304607814975852544.html',
    'https://threadreaderapp.com/thread/1304901870528339969.html',
    'https://threadreaderapp.com/thread/1304939423805501440.html',
    'https://threadreaderapp.com/thread/1304957000212647938.html',
    'https://threadreaderapp.com/thread/1304984164043649025.html',
    'https://threadreaderapp.com/thread/1305051478537547782.html',
    'https://threadreaderapp.com/thread/1305334409021632518.html',
    'https://threadreaderapp.com/thread/1305410968092958720.html',
    'https://threadreaderapp.com/thread/1305618540611825665.html',
    'https://threadreaderapp.com/thread/1305732534907449351.html',
    'https://threadreaderapp.com/thread/1305737356222164993.html',
    'https://threadreaderapp.com/thread/1305998225422209025.html',
    'https://threadreaderapp.com/thread/1306031327406301184.html',
    'https://threadreaderapp.com/thread/1306046588125495296.html',
    'https://threadreaderapp.com/thread/1306121255699980291.html',
    'https://threadreaderapp.com/thread/1306200149765414913.html',
    'https://threadreaderapp.com/thread/1306484246240874501.html',
    'https://threadreaderapp.com/thread/1306790769836072963.html',
    'https://threadreaderapp.com/thread/1307106986312556544.html',
    'https://threadreaderapp.com/thread/1307140142394736640.html',
    'https://threadreaderapp.com/thread/1307166778905124864.html',
    'https://threadreaderapp.com/thread/1307422151897567232.html',
    'https://threadreaderapp.com/thread/1307513308916797441.html',
    'https://threadreaderapp.com/thread/1307526805285265409.html',
    'https://threadreaderapp.com/thread/1307542240030461953.html',
    'https://threadreaderapp.com/thread/1307875213418221568.html',
    'https://threadreaderapp.com/thread/1308570654816399360.html',
    'https://threadreaderapp.com/thread/1308580719728324608.html',
    'https://threadreaderapp.com/thread/1308619455778320385.html',
    'https://threadreaderapp.com/thread/1308858571225010177.html',
    'https://threadreaderapp.com/thread/1308945949192933376.html',
    'https://threadreaderapp.com/thread/1308956635222532097.html',
    'https://threadreaderapp.com/thread/1308969000710225920.html',
    'https://threadreaderapp.com/thread/1308978308088987650.html',
    'https://threadreaderapp.com/thread/1308990439047991296.html',
    'https://threadreaderapp.com/thread/1309012584994091013.html',
    'https://threadreaderapp.com/thread/1309272753308971008.html',
    'https://threadreaderapp.com/thread/1309336622014410752.html',
    'https://threadreaderapp.com/thread/1309341824381665280.html',
    'https://threadreaderapp.com/thread/1309352760337248256.html',
    'https://threadreaderapp.com/thread/1309629262983438337.html',
    'https://threadreaderapp.com/thread/1309659542091829248.html',
    'https://threadreaderapp.com/thread/1309665559869493248.html',
    'https://threadreaderapp.com/thread/1309690174910029829.html',
    'https://threadreaderapp.com/thread/1309712637207306240.html',
    'https://threadreaderapp.com/thread/1310004240509595650.html',
    'https://threadreaderapp.com/thread/1310044003094593536.html',
    'https://threadreaderapp.com/thread/1310068374722867201.html',
    'https://threadreaderapp.com/thread/1310293978953129985.html',
    'https://threadreaderapp.com/thread/1310796221150232576.html',
    'https://threadreaderapp.com/thread/1310823308741414912.html',
    'https://threadreaderapp.com/thread/1311493110019489792.html',
    'https://threadreaderapp.com/thread/1311546191289544706.html',
    'https://threadreaderapp.com/thread/1311884941836263427.html',
    'https://threadreaderapp.com/thread/1312247205873348609.html',
    'https://threadreaderapp.com/thread/1312599075280220161.html',
    'https://threadreaderapp.com/thread/1313353325757173761.html',
    'https://threadreaderapp.com/thread/1313708571444404225.html',
    'https://threadreaderapp.com/thread/1313951351341158401.html',
    'https://threadreaderapp.com/thread/1313997088066166786.html',
]


# must be a threadreaderapp url


def get_jobs_from(url):
    page = requests.get(url).content.decode()
    soup = bs4.BeautifulSoup(page, 'html.parser')

    videos = soup.find_all('video')
    jobs = []
    for video in videos:
        sources = video.find_all('source')
        links = [s.get('src') for s in sources if 'mp4' in str(s)]
        text = video.parent.parent.text.strip()
        text = re.sub("Sorry, your browser doesn't support embedded videos", "", text).strip()
        text = re.sub(" ", "-", text)
        text = re.sub('"', '', text)
        text = re.sub("'", '', text)
        text = re.sub("[(),`]", '', text)
        text = re.sub('\n', '-', text)
        text = re.sub('/', '-SLASH-', text)
        text = re.sub('[.]-', '-', text)
        #print(video)
        for link in links:
            dct = {'text': text, 'link': link}
            jobs.append(dct)

    print(f"Collected {len(jobs)} jobs from url {url}")
    return jobs


def url_to_finished_file_name(url):
    """ Create a unique name from each url so we can tell if we've downloaded it before. """
    name = url
    name = re.sub('https?://', '', name)
    name = re.sub('[./?=#]', '_', name)
    return name


def deduplicate_jobs(jobs):
    twimg_jobs = [job for job in jobs if 'video.twimg.com' in job['link']]
    other_jobs = [job for job in jobs if 'video.twimg.com' not in job['link']]

    resolutions = defaultdict(list)

    # regex mnemonics
    notslash = '[^/]+'
    numbers = '[0-9]+'
    url_prefix = 'https://video.twimg.com/ext_tw_video'
    regex = f'{url_prefix}/({numbers})/{notslash}/{notslash}/({numbers})x({numbers})/.*'
    matches = []
    for job in jobs:
        match = re.search(regex, job['link'])
        try:
            video_id, width, height = match.groups()
            finished_file = url_to_finished_file_name(job['link'])
            key = f"{video_id}-{job['text']}-{finished_file}"
            resolutions[key].append((int(width), int(height), job['text'], job['link']))
        except:
            print(f"Excluded:", job)

    choices = []
    for key, job_list in resolutions.items():
        job_list = sorted(set(job_list), key = lambda triple: (triple[0], triple[1]))
        if len(set(quad[2] for quad in job_list)) != 1:
            print(job_list)
        job_quad = job_list[-1]
        job = {'text': job_quad[2], 'link': job_quad[3]}
        choices.append(job)
    return choices + other_jobs


def is_finished(job):
    link = job['link']
    text = job['text']
    finished_file_basename = url_to_finished_file_name(link)
    finished_file = os.path.join(MEDIA_FINISHED_DIR, finished_file_basename)
    if os.path.exists(finished_file):
        return True
    else:
        return False


def download(job):

    link = job['link']
    text = job['text']
    finished_file_basename = url_to_finished_file_name(link)
    finished_file = os.path.join(MEDIA_FINISHED_DIR, finished_file_basename)

    if len(text) > 220:
        text = text[:220]

    raw_basename = os.path.basename(link).split('?')[0]
    basename = f"{text}@@@{raw_basename}"
    target_file = f"{MEDIA_ALL}/{basename}"

    video_bytes = requests.get(link).content

    with open(target_file, 'wb') as fp:
        fp.write(video_bytes)

    # get exif information
    exif_lines = os.popen(f"""exiftool "{target_file}";""").read().splitlines()
    exif_lines = [l for l in exif_lines if 'Create Date' in l]
    exif_lines = [re.sub(".*Create Date[ ]*:[ ]*(.*)", r"\1", l) for l in exif_lines]
    try:
        create_date = sorted(exif_lines)[0]
    except:
        print('Failed:', job)
        os.remove(target_file)
        #os.system(f"touch '{finished_file}'")
        return

    # add create date to filename and rename
    old_path = target_file
    dirname, old_basename = os.path.split(old_path)
    new_basename = f"{create_date}-{old_basename}"
    new_basename = re.sub(' ', '-', new_basename)
    new_basename = re.sub('@@@[^.]+', '', new_basename)
    new_basename = re.sub('-[.]', '.', new_basename)
    new_path = f"{dirname}/{new_basename}"
    shutil.move(old_path, new_path)

    print(f"Finished downloading {new_path}")

    ret = os.system(f"touch '{finished_file}'")
    if ret != 0:
        print('Failed:', job)

@lru_cache(maxsize=10_000)
def get_video_duration(video):
    lines = os.popen(f"exiftool '{video}'").read().splitlines()
    duration_lines = [line for line in lines if line.startswith('Duration')]
    duration_str = duration_lines[0]
    duration = duration_str.split(' ')[-1]
    if duration == 's':
        duration = duration_str.split(':')[1][:-1].strip()
    return duration


def mp_get_video_duration(video):
    try:
        duration = get_video_duration(video)
        print(f"Duration of {video} is {duration}")
        return (video, duration)
    except:
        print(f"Failed to get duration for video {video}")
        return None


def get_likely_duplicate_families(video_dir, duration_map=None):
    """
        Note: This still doesn't work very well. Need to add a step that looks
        at the exifdata to determine the video length.
    """
    prev_dir = os.getcwd()
    os.chdir(video_dir)
    videos = sorted(glob.glob(f"*.mp4"))

    # override with a precomputed dictionary if this info was passed.
    # allows us to use multiprocessing outside.
    if duration_map is not None:
        def _get_video_duration(video):
            try:
                return duration_map[video]
            except:
                return get_video_duration(video)
    else:
        _get_video_duration = get_video_duration

    window = 10
    N = len(videos)
    families = set()

    for n, video in enumerate(videos):
        split = split_date_and_name(video)
        if split is None:
            print(f"Failed to split video name: {video}")
            continue
        itime, iname = split
        ifile = video

        idura = _get_video_duration(video)

        neighbors = videos[max([0, n-window]) : min([N, n+window])]
        neighbors.remove(video)

        neighbors = [(neighbor, split_date_and_name(neighbor), _get_video_duration(neighbor))
                      for neighbor in neighbors]
        neighbors = [(a, *b, c) for a, b, c in neighbors if b is not None]

        siblings = [
            (ofile, otime, oname, odura) for ofile, otime, oname, odura in neighbors
            if oname == iname and
            odura == idura and
            len(oname) > 15 and
            (sorted([itime, otime])[1] - sorted([itime, otime])[0]).seconds < 10
        ]
        siblings = siblings + [(ifile,itime,iname,idura)]
        family = tuple(sorted(file for file,time,name,dura in siblings))
        if len(family) > 1:
            families.add(family)
        print(f"Video {video} has a family of length {len(family)}")
    families = list(families)

    os.chdir(prev_dir)

    return families


def play_random_family(families):
    prev_dir = os.getcwd()
    os.chdir(MEDIA_ALL)
    family = random.choice(families)
    videos_string = ' '.join(family)
    os.system(f"vlc {videos_string}")
    os.chdir(prev_dir)


def split_date_and_name(video):
    try:
        match = re.search("^([0-9]{4}:[0-9]{2}:[0-9]{2}-[0-9]{2}:[0-9]{2}:[0-9]{2})(.*)", video)
        dt, name = match.groups()
        dt = list(dt)
        dt[4] = '-'
        dt[7] = '-'
        dt[10] = 'T'
        dt = ''.join(dt)
        dt = datetime.datetime.fromisoformat(dt)
        return dt, name
    except Exception as e:
        print(f"Exception in split_date_and_name: {e}")
        return None


if __name__ == '__main__':

    MEDIA_ROOT = os.path.realpath('riots')
    MEDIA_ALL = f'{MEDIA_ROOT}/all'
    MEDIA_FINISHED_DIR = f"{MEDIA_ALL}/finished"
    os.makedirs(MEDIA_ALL, exist_ok=True)
    os.makedirs(MEDIA_FINISHED_DIR, exist_ok=True)

    jobs_cache = f'{MEDIA_ROOT}/jobs.json'

    if os.path.exists(jobs_cache):
        print(f"Found cached jobs list in {jobs_cache}. Loading.")
        jobs = json.load(open(jobs_cache))
    else:
        print(f"Did not find any cached jobs from previous runs. Starting from scratch.")
        jobs = []

    urls = selfdeclaredref + kittylists

    # A "job" is a single video on some threadreaderapp page.
    # Rip the set of all jobs out of the pages in parallel.
    executor = ThreadPoolExecutor(max_workers = 8*os.cpu_count())
    futures = [executor.submit(get_jobs_from, url) for url in urls]
    for future in as_completed(futures):
        jobs += future.result()

    # Remove redundant jobs by selecting the highest resolution
    # when the same video is present with multiple resolutions.
    jobs = deduplicate_jobs(jobs)
    json.dump(jobs, open(jobs_cache, 'w'))

    # Determine which jobs have not yet been finished by a previous run.
    # Note: We need to deduplicate BEFORE determining which jobs are not
    # yet finished, since redundant jobs (i.e., multiple jobs for the same
    # video in multiple resolutions) will not show up as "completed."
    unfinished_jobs = []
    for job in jobs:
        if is_finished(job):
            print(f"Already finished job: {job}")
        else:
            unfinished_jobs.append(job)

    with mp.Pool(mp.cpu_count()) as pool:
        pool.map(download, unfinished_jobs)

    duration_cache = f'{MEDIA_ROOT}/durations.json'
    if os.path.exists(duration_cache):
        duration_map = json.load(open(duration_cache))
    else:
        with mp.Pool(mp.cpu_count()) as pool:
            results = pool.map(mp_get_video_duration, sorted(glob.glob(f"{MEDIA_ALL}/*.mp4")))
            duration_map = dict([r for r in results if r is not None])
            json.dump(duration_map, open(duration_cache, 'w'))

    # determine likely duplicate families
    families_cache = f'{MEDIA_ROOT}/duplicate-families.json'
    if os.path.exists(families_cache):
        families = json.load(open(families_cache))
    else:
        families = get_likely_duplicate_families(MEDIA_ALL, duration_map=duration_map)
        json.dump(families, open(families_cache, 'w'))

    print(f"Dropping to shell so you can examine duplicate families if desired.")

    if False:
        MEDIA_REDUNDANT_DIR = f'{MEDIA_ROOT}/redundant'
        os.makedirs(MEDIA_REDUNDANT_DIR, exist_ok=True)
        for family in families:
            lores = family[:-1]
            hires = family[-1:]
            for video in lores:
                old_path = f"{MEDIA_ALL}/{video}"
                new_path = f"{MEDIA_REDUNDANT_DIR}/{video}"
                if not os.path.exists(old_path):
                    print(f"Old path does not exist: {old_path}")
                    continue
                shutil.move(old_path, new_path)
                print(f"Moved {old_path} to {new_path}")

