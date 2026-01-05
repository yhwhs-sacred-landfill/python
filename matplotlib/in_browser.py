#!/usr/bin/env python3

import io
import os
import time
import base64
import tempfile
import threading
import webbrowser

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

from matplotlib.figure import Figure
import seaborn as sns
sns.set()

def make_base64_image():

    # Generate the figure **without using pyplot**.
    fig = Figure()
    ax = fig.subplots()

    xs = np.linspace(0.0, 10.0, 100)
    ys = np.cos(2*xs) + np.sin(xs)

    ax.plot(xs, ys)
    ax.set_title("This is a plot.")

    # Save it to a temporary buffer.
    buf = io.BytesIO()
    fig.savefig(buf, format="png")

    # Embed the result in the html output.
    data = base64.b64encode(buf.getbuffer()).decode("ascii")
    return f"<img src='data:image/png;base64,{data}'/>"

img = make_base64_image()
html = """\
<head>
<style>
.image-container {
    text-align: center;
    background-color: #ddaaaa;
    padding: 50px;
}

.textyshadow {
    text-shadow: 3px 3px 2px #888888;
}

#fadein {
  opacity: 0;
  transition: 1s opacity;
  text-align: center;
  font-size: 24px;
  padding: 40px;
}

img {
    box-shadow: 0 4px 8px 0 rgba(0, 0, 0, 0.2), 0 6px 20px 0 rgba(0, 0, 0, 0.19);
}

img:hover {
  animation: shake 0.5s;
  animation-iteration-count: infinite;
}

@keyframes shake {
  0%  { transform: translate(1px, 1px) rotate(0deg); }
  10% { transform: translate(-1px, -2px) rotate(-1deg); }
  20% { transform: translate(-3px, 0px) rotate(1deg); }
  30% { transform: translate(3px, 2px) rotate(0deg); }
  40% { transform: translate(1px, -1px) rotate(1deg); }
  50% { transform: translate(-1px, 2px) rotate(-1deg); }
  60% { transform: translate(-3px, 1px) rotate(0deg); }
  70% { transform: translate(3px, 1px) rotate(-1deg); }
  80% { transform: translate(-1px, -1px) rotate(1deg); }
  90% { transform: translate(1px, 2px) rotate(0deg); }
  100% { transform: translate(1px, -2px) rotate(-1deg); }
}
</style>

<script>

function fadein() {
  document.getElementById('fadein').style.opacity = 1;
}

window.onload = function() {
  window.setTimeout(fadein, 3000);
}


</script>

</head>

<body>
    <div class='image-container'>
        <h1 class='textyshadow'>Hover over the image</h1>
        %%{img}
        <div class='textyshadow' id='fadein'>matplotlib</div>
    </div>
</body>

"""

html = html.replace('%%{img}', img)

fd, path = tempfile.mkstemp(suffix='.html')
with open(path, 'w') as fp:
    fp.write(html)

webbrowser.open(path)

def remove_tempfile_in_background_thread_cuz_whynot(path):
    time.sleep(2)
    print("But then something happened.")
    os.remove(path)

threading.Thread(target=remove_tempfile_in_background_thread_cuz_whynot, args=[path]).start()
print("All done.")

