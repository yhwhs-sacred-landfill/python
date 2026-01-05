#!/usr/bin/env python3

__all__ = [
    'read_audio',
]

#############
### audio ###
#############

def read_audio(file_path, as_float=False):

    """
    Read an audio file into numpy data.
     * file_path: String path to a file
     * as_float: Cast data to float and normalize to [-1, 1]
     * returns (rate, data), where
        rate is an integer indicating samples/s
        data is an ndarray(n_samples, 2)[int16] if as_float = False
            otherwise ndarray(n_samples, 2)[float] in range [-1, 1]
    """

    import pydub
    import scipy
    import scipy.io.wavfile
    import tempfile

    path, ext = os.path.splitext(file_path)
    audio_file = pydub.AudioSegment.from_file(file_path)
    _, path = tempfile.mkstemp()
    audio_file.export(path, format="wav")
    rate, data = scipy.io.wavfile.read(path)
    os.remove(path)
    if as_float:
        data = data / (2 ** 15)

    return (rate, data)

