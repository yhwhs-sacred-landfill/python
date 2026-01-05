MACHINE LEARNING: NEURAL NETWORK FUNDAMENTALS
=============================================

# Courses
* https://cs231n.github.io/convolutional-networks/

# Blog Posts
* http://neuralnetworksanddeeplearning.com
* https://adeshpande3.github.io/A-Beginner's-Guide-To-Understanding-Convolutional-Neural-Networks/
* https://adeshpande3.github.io/A-Beginner%27s-Guide-To-Understanding-Convolutional-Neural-Networks-Part-2/
* https://medium.com/technologymadeeasy/for-dummies-the-introduction-to-neural-networks-we-all-need-c50f6012d5eb#.oo6rjdfgd
* https://medium.com/technologymadeeasy/for-dummies-the-introduction-to-neural-networks-we-all-need-part-2-1218d5dc043
* https://medium.com/technologymadeeasy/the-best-explanation-of-convolutional-neural-networks-on-the-internet-fbb8b1ad5df8

# Principles
* https://beckernick.github.io/neural-network-scratch/
* How deep networks bend space: https://colah.github.io/posts/2014-03-NN-Manifolds-Topology/

# Convolutional Networks
* https://www.tensorflow.org/tutorials/deep_cnn

# Recurrent Networks
* https://karpathy.github.io/2015/05/21/rnn-effectiveness/
* https://colah.github.io/posts/2015-08-Understanding-LSTMs/
* https://www.tensorflow.org/tutorials/recurrent

How tensorflows lstm terminology differs from the literature
* https://stats.stackexchange.com/questions/241985/understanding-lstm-units-vs-cells

# Capsule Networks
* https://medium.com/ai³-theory-practice-business/understanding-hintons-capsule-networks-part-i-intuition-b4b559d1159b

# Backpropagation
* http://colah.github.io/posts/2015-08-Backprop/ [done]

# Ideas
Long term project: make a neural net to predict where the weights of an arbitrary other neural net will be after the next N backprops and use it to speed up the training process.

# Videos

* [Deep Visualization Toolbox: THIS IS FUCKING FANTASTIC](https://www.youtube.com/watch?v=AgkfIQ4IGaM)

* [What convolutional neural networks see](https://www.youtube.com/watch?v=Gu0MkmynWkw)

* [MariFlow - Self-Driving Mario Kart w/Recurrent Neural Network](https://www.youtube.com/watch?v=Ipi40cb_RsI)

* [MarI/O - Machine Learning for Video Games](https://www.youtube.com/watch?v=qv6UVOQ0F44)

* [Convolutional Networks](https://www.youtube.com/watch?v=jajksuQW4mc)

* [How Convolutional Neural Networks work](https://www.youtube.com/watch?v=FmpDIaiMIeA)

* [TensorFlow and Deep Learning without a PhD, Part 1 (Google Cloud Next '17)](https://www.youtube.com/watch?v=u4alGiomYP4)

* [TensorFlow Tutorial #02 Convolutional Neural Network](https://www.youtube.com/watch?v=HMcx-zY8JSg)

* [FizzBuzz in TensorFlow](https://www.youtube.com/watch?v=ac5eUPhwNn4)

* [FizzBuzz in TensorFlow](https://www.youtube.com/watch?v=BgBrYpihvLY)

# Quotes

> Moving Computation is Cheaper than Moving Data.
Extremely Good Summary of Distributed Computing. "A computation requested by an application is much more efficient if it is executed near the data it operates on. This is especially true when the size of the data set is huge. This minimizes network congestion and increases the overall throughput of the system. The assumption is that it is often better to migrate the computation closer to where the data is located rather than moving the data to where the application is running. HDFS provides interfaces for applications to move themselves closer to where the data is located."

# Tensorflow Fundamentals

## Links
* https://github.com/aymericdamien/TensorFlow-Examples

## Quotes

### Batch Normalization

  * source: https://bit.ly/2MK5bpa

    Why do we use batch normalization?

    We normalize the input layer by adjusting and scaling the activations.
    For example, when we have features from 0 to 1 and some from 1 to 1000,
    we should normalize them to speed up learning. If the input layer is 
    benefiting from it, why not do the same thing also for the values in the 
    hidden layers, that are changing all the time, and get 10 times or more 
    improvement in the training speed.


# Generative Adversarial Networks

    "The coolest idea in deep learning in the last 20 years."

    -Yann LeCun on GANs.

## Links
* https://wiseodd.github.io/techblog/2016/09/17/gan-tensorflow
* https://medium.com/ai-society/gans-from-scratch-1-a-deep-introduction-with-code-in-pytorch-and-tensorflow-cb03cdcdba0f

Generating Letters with GANs.
* Blog post: https://medium.com/ml-everything/generating-letters-using-generative-adversarial-networks-gans-161b0be3c229
* Notebook: https://github.com/breeko/gans-in-action/blob/master/ch3_gan_emnist.ipynb

## Repos
* https://github.com/diegoalejogm/gans
* https://github.com/wiseodd/generative-models
* https://github.com/carpedm20/DCGAN-tensorflow
* https://github.com/ckmarkoh/GAN-tensorflow

## Pointers
Page 190 of deep learning book: Where they mention the fact that it almost doesn't matter which activation function we use, as long as it's nonlinear.

# VQA: Visual Question Answering

## Repos
* `git clone https://github.com/DeepRNN/visual_question_answering`
* `git clone https://github.com/paarthneekhara/neural-vqa-tensorflow`
* `git clone https://github.com/JamesChuanggg/VQA-tensorflow`


# Code to Learn From

## Neural Network Stock Predictor
There's a 0% chance that this works. Fun Project: Figure out why.
* [Blog post](https://towardsdatascience.com/neural-networks-to-predict-the-market-c4861b649371)
* [Git repo](https://github.com/VivekPa/NeuralNetworkStocks)
* [Guy's page](https://medium.com/engineer-quant)
