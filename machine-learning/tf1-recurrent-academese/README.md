# Teaching a neural network how to talk like an academic

The current frankenstein monster has been raised as a specialist
in the field of academia known as evolutionary psychology.

I happen to have studied with the founders of said field for
a few years, so I have some experience with it.

Here's an outline of how I trained the monster.

1. Obtain a pdf of David Buss's edited volume
   "The Handbook of Evolutionary Psychology."

2. Rip all the text out of the pdf, hacking around
   the page numbers and section headings so we get
   more or less just the contents of the chapters.

3. Train a recurrent neural network using a single
   character language model to generate text that's
   "like that," using cross entropy as our metric of
   how good we're doing, and changing the network's
   parameters on each round of training in the direction
   of decreasing cross entropy. Or, in short, teach the
   network to sound like an academic, specially like an
   evolutionary psychologist, by the standards of, like,
   information theory... and stuff.

Training a network like this is an example of what's often
called an embarrassingly parallel problem, so it's orders
of magnitude faster to train the network using a computing
device thing that was actually optimized for doing a bunch
of real simple operations (like addition and multiplication)
in parallel. At present, that means that you definitely
shouldn't train this on a CPU. We may be able to trick CPUs
into doing some nice parallelism using modern fancy things
like SMP and NUMA, but these CPU fuckers *really* weren't
designed with parallel computing in mind, and some pretty
awful black magic has to go on behind the scenes to make it
all work. For details, see `Documentation/memory-barriers.txt`
in the Linux kernel source tree. It's terrifying. Or, as the
Linux kernel developer Mel Gorman said back in late 2013:

  > If Documentation/memory-barriers.txt could not be used
    to frighten small children before, it certainly can now.

Exactly. In short, parallelism is tricky, especially on these
CPU things. Now, we may not know how the brain computes, but for
any model whose architecture is even kinda-sorta-vaguely-brain-like,
e.g., artificial neural networks like the one we use here, the
training process basically just involves a lot of independent
additions and multiplications (mostly in the form of matrix
multiplications) so in short, if you want to train your own
monster academic, you're definitely gonna want to train it
on a GPU.

That said, if you just want to run the current monster and
see what it does, all the required files are here.

So, on that note...


## Running the code

To generate the input text from the pdf of Buss's handbook, run:

`./prepare-pdf`

To train the model (only do this if you have tensorflow set up
to run on a GPU):

`./ep-char-rnn --mode training --modeldir model --corpus evpsych.txt`

To make the pre-trained model generate output (you can do this part
whether or not you have a GPU; just make sure you have python installed
along with the tensorflow package, and this should work)
 
`./ep-char-rnn --mode sampling --modeldir model`
