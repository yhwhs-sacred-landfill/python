#!/usr/bin/python2

# After importing vlc.py from opensesame plugins
class vlcPlayer:
    pass

def create_player():
    path = '/home/jason/Desktop/atp-1.flv'
    self = vlcPlayer()
    self.vlcInstance = vlc.Instance(u"--no-video-title-show")
    self.player = self.vlcInstance.media_player_new()
    self.media  = self.vlcInstance.media_new(path)
    self.player.set_media(self.media)
    self.media.parse()
    self.player.video_set_scale(1.0)
    self.player.play()
    return self

self = create_player()

self.player.audio_toggle_mute()
self.player.audio_get_mute()
self.player.audio_set_mute(True)
