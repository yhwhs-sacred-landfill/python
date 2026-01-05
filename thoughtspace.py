#!/usr/bin/env python3

import tensorflow as tf

"""

Introduction
============

Two Clouds
==========

    In 1900, Lord Kelvin gave a lecture in which he identified two problems
    that physics would have to tackle during the 20th century:

    1. The question of the existence of ether, and
    2. The equipartition theorem.

    In the end, the physics of the day did not solve these problems.
    The solution of these problems radically changed our understanding of physics:
    the first giving rise to special relativity, the second to quantum mechanics.

    But any "radical change" in a field like physics can't be too radical.
    Any fundamental reframing of the field must somehow be consistent with a
    mountain of pre-existing empirical discoveries.

    The quantum gravity theorist Carlo Rovelli calls these "Radically Conservative Revolutions"


Mystery #1: The Missing Data Problem
------------------------------------

Why do so many machine learning models have a problem with "missing data"?

Even the best models solve the problem awkwardly, if at all.

Yet there appears to be no problem of "missing data" in everyday life.

Our brains never "dropna" everything we know about an acquaintance just because know more features about our best friend.

Yet we do this every day in machine learning.

TODO: Explain why a solution to this problem within most machine learning models appears to require something like combinatorially many "imputers." Say that in what follows, we will argue that zero such imputers are needed. The problem of missing data is not a problem with inference. It is a problem we inherited from a low-level misstep. That misstep occurred the moment we performed the first matmul.*

[Footnote 1: Just the first. Not the second. Also not the third, fourth, or Nth. More later.]


Mystery #2: Universal Transpilation
-----------------------------------

You can sign your name with your elbow, without ever being trained.

You can vibrate your inner ears and compile it back out through your hands.

You can close your eyes and ears, and not a single bit of knowledge that you learned
via those eyes and ears needs to be relearned from scratch, lest it fail, producing NaNs.

We rarely stop to comment on the stunning fact that it requires no "retraining"
of any neural "model" in order to speak about a topic that we've only ever read about, or
to write about an idea we've only ever heard via audio.

The brain is the most phenomenal transpiler imaginable, but we rarely even list "transpilation" as one of its capabilities. How on earth is the nervous system so good at this task?

The only force known to physics that can create nonrandom organization in biological systems is natural selection. Yet the brain is so terrifyingly competent at pairwise transpilation that it's almost unthinkable for this competence to be the result of a large set of naturally selected adaptations, one for each pair. When we see "intelligent design" in nature, we think "natural selection." But design this intelligent places a combinatorial burden on any simple invocation of adaptationist theory.

A different natually selected adaptation, one for each input/output pair of data formats, might be a parsimonious theory for another species. It is not parsimonious for a species who can learn all the strokes of a complex chinese character by hand, and with zero training trials, write the same character with their toe in the sand.*

[*Footnote (Literally): If hands and feet seem sufficently similar to one another that some kind of zero-shot transfer learning seems plausible, notice that the same skill is present in your nose. Sign your name in the air with your nose right now. If anyone asks what you're 
doing, you can honestly answer: "zero-shot transpilation of a parametric curve."]

Either the entire brain is simply a container for combinatorially many hard-coded transpilers for countless domain specific data representations, or it's got a trick up its sleeve.

Something this impressive must come for free, as a single adaptation, or as a side effect of something else.

Thought experiments like this can never tell us much about the subset of neural activity outside our conscious awareness. Much neural activity remains hidden to introspection.

But all the neural activity we call "conscious" appears to be format independent.

All such activity can be compiled on demand into pressure waves in air, marks on paper, sequences of keypresses, or even output formats which we know a priori have never
received even a single trial, such as the zero-shot learning of a mid-air nose signature.

This competence demands N transpilers for each input format, and N transpilers for each output format, where N is the number of distinct internal data representations.

By far the simplest hypothesis is N=1.

Individual machine learning models may claim to have something approximating a "single internal data format." But *across* machine learning models, the situation could not be more heterogeneous. This gives rise to a deep incompatability, both between different machine learning models, and even between different versions of the same model, when we add or remove a feature.

Not only do existing machine learning models "not possess" this property, there appears
to be no domain of human experience that even remotely resembles the need to retrain a
model from scratch when a feature is added or removed.

In what follows, we propose a low-level modification to deep learning practice that
aims to resolve this combinatorial mystery.

This low level modification is guaranteed to appear implausible in the extreme at first glance.

Despite its apparently extreme nature, the general design of most machine learning models need not change to accomodate it. GANs will still be GANs, transformers will still be transformers, LSTMS will still be LSTMs, etc.

However, one thing needs to change.

Hypothesis: Not all neural activity, but all neural activity to which we have
conscious access, from conscious sensory experiences to high level abstract thoughts,
resides in a single high dimensional space of mutually intelligible representations.

A point in this space will be called a "thought." 

"""

THOUGHT_DIM = 2**10


class Idea(Layer):

    def __init__(self, n):
        super().__init__()
        self.w = self.add_weight(name='w', shape=[n])
        self.b = self.add_weight(name='b', shape=[n])

    def call(self, x):
        return self.w*x + self.b

    def amount(self, y):
        W = tf.expand_dims(self.w, axis=-1)
        Y = tf.expand_dims(y-self.b, axis=-1)
        X = tf.linalg.lstsq(W, Y)
        x = tf.squeeze(X)
        return x


class IdeaLike(Idea):

    def __init__(self, idea):
        super().__init__()
        self.w = self.add_weight(idea.w.numpy(), name='w', shape=idea.shape)
        self.b = self.add_weight(idea.b.numpy(), name='b', shape=idea.shape)


class Ideas(Layer):

    def __init__(self, names):
        super().__init__()
        self._ideas = {name: Idea(THOUGHT_DIM) for name in names}

    def __getitem__(self, name):
        return self._ideas[name]

    def call(self, features):
        # TODO: make me be attention.
        return self.unify(self.thoughts(features))

    def thoughts(self, features):
        return {name: self._ideas[name](feature) for name, feature in features.items()}

    def unify(self, thoughts):
        # DO NOT CHANGE THIS TO SUM!
        return tf.reduce_mean(list(thoughts.values()), axis=0)

    def analogies(self, object, objects):
        thought = self.call(object)
        thoughts = {name: self.call(obj) for name, obj in objects.items()}
        distances = {name: tf.norm(thought - t) for name, t in thoughts.items()}
        return distances

    def analogy(self, object, objects, name=None):
        distances = self.analogies(object, objects)
        if name is not None:
            distances.pop(name)
        best, val = min(distances.items(), key=lambda pair: pair[1])
        return best

    def variables(self):
        ws = {f"{name}_w": idea.w for name, idea in self._ideas.items()}
        bs = {f"{name}_b": idea.b for name, idea in self._ideas.items()}
        return {**ws, **bs}


# Literally.
dictionary = {
    'dark':             dict(shade=1.00),
    'light':            dict(shade=0.00),
    'grey':             dict(shade=0.50),
    # infer: dark grey, light grey
    'red':              dict(shade=0.50, red=1.0),
    'pink':             dict(shade=0.25, red=1.0),
    'blue':             dict(shade=0.50, blue=1.0),
    'light blue':       dict(shade=0.25, blue=1.0),
    'dark blue':        dict(shade=0.75, blue=1.0),
    'green':            dict(shade=0.50, green=1.0),
    'light green':      dict(shade=0.25, green=1.0),
    'dark green':       dict(shade=0.75, green=1.0),
    # We hear words for different sensory combinations.
    # We'll use the additive color model "RGB" rather than the more
    # experientially intuitive model of red, yellow and blue.
    'purple':           dict(red=0.5, blue=0.5),
    'green':            dict(yellow=0.5, blue=0.5),
    'orange':           dict(yellow=0.5, red=0.5),
    # infer: 
    'environment':      dict(animate=0.0),
    'rock':             dict(animate=0.0, hard=1.0),
    'sand':             dict(animate=0.0, hard=0.3),
    'wood':             dict(animate=0.5, hard=0.8),
    'tree':             dict(animate=0.5, wood=0.9, height=1.0),
    'bush':             dict(animate=0.5, wood=0.5, height=0.5),
    'stick':            dict(animate=0.0, wood=1.0),
    'artifact':         dict(animate=0.0, purpose=1.0),
    'hammer':           dict(artifact=1.0, purpose=1.0, stick=0.6),
    'screwdriver':      dict(artifact=1.0, purpose=1.0, stick=0.8),
    'weapon':           dict(artifact=1.0, dangerous=1.0),
    'sword':            dict(artifact=1.0, weapon=1.0, dangerous=1.0),
    'gun':              dict(artifact=1.0, weapon=1.0, dangerous=2.0),
    'bomb':             dict(artifact=1.0, weapon=1.0, dangerous=3.0),
    'rock:2':           dict(artifact=0.0, weapon=0.7), # does it have a purpose now?
    'stick:2':          dict(artifact=0.0, weapon=0.6), # does it have a purpose now?
    'hammer':           dict(artifact=1.0, weapon=0.8),
    'animal':           dict(animate=1.0),
    'human':            dict(animate=1.0, conspecific=1.0),
    'beast':            dict(animate=1.0, conspecific=0.0),
    'real':             dict(exists=1.0),
    'unreal':           dict(exists=0.0),
    'real human':       dict(animate=1.0, conspecific=1.0, exists=1.0),
    'unreal human':     dict(animate=1.0, conspecific=1.0, exists=0.0),
    'real beast':       dict(animate=1.0, conspecific=0.0, exists=1.0),
    'unreal beast':     dict(animate=1.0, conspecific=0.0, exists=0.0),
    'horse':            dict(animate=1.0, conspecific=0.0, exists=1.0, horse=1.0),
    'unicorn':          dict(animate=1.0, conspecific=0.0, exists=0.0, horse=1.0),
    'donkey':           dict(animate=1.0, conspecific=0.0, exists=1.0, horse=0.8),
    'centaur':          dict(animate=1.0, conspecific=0.5, exists=0.0, horse=0.5),
    'living':           dict(animate=1.0, alive=1.0),
    'dead':             dict(animate=1.0, alive=0.0),
    'information':      dict(information=1.0),
    'misinformation':   dict(information=1.0, true=0.0),
    'knowledge':        dict(information=1.0, true=1.0),
    'truth':            dict(true=1.0),
    'common':           dict(common=1.0),
    'mainstream idea':  dict(information=1.0, common=0.8, known=1.0),
    'alternative idea': dict(information=1.0, common=0.2, known=0.0),
    'common sense':     dict(information=1.0, common=1.0, true=0.8),
    'common belief':    dict(information=1.0, common=1.0, true=0.2),
    'expertise':        dict(information=1.0, common=0.0, true=1.0),
    'skill':            dict(information=1.0, common=0.2, true=0.8),
    'famous':           dict(animate=1.0, known=1.0),
    'gossip':           dict(information=1.0, common=0.8, known=0.0),
    'fact':             dict(known=0.8, animate=0.0),
    'seabiscuit':       dict(famous=1.0, horse=1.0, alive=0.0, age=0.3),
    'mr ed':            dict(famous=1.0, horse=1.0, alive=0.0, age=0.5),
    'living human':     dict(conspecific=1.0, alive=1.0),
    'dead human':       dict(conspecific=1.0, alive=0.0),
    'undead human':     dict(conspecific=1.0, alive=1.0, animate=0.0),
    'undead human:2':   dict(conspecific=1.0, alive=0.0, animate=1.0),
    'ingroup':          dict(conspecific=1.0, family=0.5),
    'socrates':         dict(conspecific=1.0, animate=1.0, alive=0.0, murdered),
    'michael jordan':   dict(bipedal=1.0, animate=1.0, alive=1.0, athletic=1.0, height=0.8, shade=0.75),
    # 'michael jordan':   dict(bipedal=1.0, animate=1.0, alive=1.0, athletic=1.0, height=0.8, shade=0.75),
    'bugs bunny':       dict(bipedal=1.0, animate=0.5, athletic=0.7, height=0.5, shade=0.25),
    'air_bud':          dict(bipedal=0.0, animal=1.0, athletic=1.0, bipedal=0.0, height=0.2),
    'gary_coleman':     dict(bipedal=1.0, funny=0.8, charming=0.7, height=0.2, shade=0.7),
    'tyrion lannister': dict(bipedal=1.0, funny=0.7, charming=0.8, height=0.2, shade=0.3),
    'panther':          dict(bipedal=0., pinkness=0.15, height=.33, shade=1.00, curls=0.2),
    'young m. jackson': dict(bipedal=1., pinkness=0.10, height=.50, shade=0.90, curls=0.9),
    'older m. jackson': dict(bipedal=1., pinkness=0.90, height=.50, shade=0.10, curls=0.9),
}


def experience(obj, num_sensations=3):
    keys = random.choices(list(obj.keys()), k=num_sensations)
    return {k:obj[k] for k in keys}

s = set()
for k,v in objects.items():
    s |= set(v.keys())

ideas = Ideas(s)

optimizer = tf.keras.optimizers.Adam(lr)

while True:

    for k in [1,2,3,4,5]:

        for name, object in objects.items():

                with tf.GradientTape() as tape:

                    objective  = {k:v for k,v in object.items()}
                    #objective = object
                    subjective = experience(objective, num_sensations=k)

                    thought = ideas(subjective)
                    reality = ideas(objective)

                    # TODO: once the dict is attention, this should be:
                    # thought = ideas(features[keys])
                    # reality = ideas(features)[keys]

                    loss = tf.norm(reality - thought)**2
                    print(loss)
                    if loss == 0.0:
                        continue

                    vars = ideas.variables().values()
                    grads = tape.gradient(loss, vars)
                    grads_and_vars = zip(grads, vars)
                    optimizer.apply_gradients(grads_and_vars)

    # make them all unit vectors
    with tf.GradientTape() as tape:
        losses = []
        for o in objects.values():
            for k in [1]: # maybe just make the [1]s (pure experiences) unit vectors
                ok = experience(o,k)
                norm = tf.norm(ideas(ok))
                loss = (norm - 1)**2
                losses.append(loss)
        loss = tf.reduce_mean(losses)
        vars = ideas.variables().values()
        grads = tape.gradient(loss, vars)
        grads_and_vars = zip(grads, vars)
        optimizer.apply_gradients(grads_and_vars)

    # TODO: Add loss terms asserting that we can pull all the properties
    # out of the values via (feature -> thought -> amount) while preserving
    # the original feature value.

    if False:
        with tf.GradientTape() as tape:

            # train on constraints and knowledge of maxima
            ymj = objects[ymj_key := 'young m. jackson']

            # These are wrong. The getattr should be invertible.
            # But elon musk isn't "the abstract idea of 0.95 pinkness"
            diffs = [
                (ideas({'pinkness': 1.50}) - ideas(objects['unicorn']))**2,
                (ideas({'shade': 1.00}) - ideas(objects['panther']))**2,
                (ideas({'height': 0.70}) - ideas(objects['unicorn']))**2,
                (ideas({'height': 0.20}) - ideas(objects['peter_dinklage']))**2,
                (ideas({'shade': 0.10}) - ideas(objects['older m. jackson']))**2,
                (ideas({'pinkness': 0.95}) - ideas(objects['elon_musk']))**2,
                (ideas({**ymj, 'shade': 0.0}) - ideas(objects['older m. jackson']))**2,
            ]

            loss = tf.reduce_mean(diffs)
            vars = ideas.variables().values()
            grads = tape.gradient(loss, vars)
            grads_and_vars = zip(grads, vars)
            optimizer.apply_gradients(grads_and_vars)

            # pop quiz!

            # who's really pink?
            prototype_pink = ideas.analogy({'pinkness': 3.00}, objects)

            # who's really dark?
            prototype_dark = ideas.analogy({'shade': 2.00}, objects)

            # who's really short?
            prototype_short = ideas.analogy({'height': 0.0}, objects)

            # who's really tall?
            prototype_tall = ideas.analogy({'height': 1.50}, objects)

            # who's really white?
            prototype_white = ideas.analogy({'shade': 0.00}, objects)

            # who's like a young michael jackson but with a lighter shade?
            prototype_ymj_light = ideas.analogy({**ymj, 'shade': 0.0}, objects, name=ymj_key)

        requirements = [
            prototype_pink == 'unicorn',
            prototype_dark == 'panther',
            prototype_short == 'peter_dinklage',
            prototype_tall == 'unicorn',
            prototype_white == 'older m. jackson',
            prototype_ymj_light == 'older m. jackson',
        ]

        print(requirements)
        if all(requirements):
            break

if False:
    pinkness = ideas['pinkness']
    shade    = ideas['shade']
    bipedal  = ideas['bipedal']
    curls    = ideas['curls']
    height   = ideas['height']

    # These seem to make convergence worse
    #rouge    = ideas['rouge']
    #redness  = ideas['redness']

    thought = pinkness(10.0)
    pinkness.amount(thought)

    elon = ideas(objects['elon_musk'])
    pinkness.amount(elon)

    curls.amount(thought)
    shade.amount(thought)

