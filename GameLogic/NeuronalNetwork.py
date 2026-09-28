import numpy as np

class NeuronalNetwork:
    def __init__(self): #initializes 3 different weight matrix between -3 and 3
        self.weight1 = np.random.randn(13, 9)
        self.weight2 = np.random.randn(9, 5)
        self.weight3 = np.random.randn(5, 1)

    def forward(self, input):
        layer1 = input@self.weight1
        res1 = np.maximum(0, layer1)

        layer2 = res1@self.weight2
        res2 = np.maximum(0, layer2)

        layer3 = res2@self.weight3
        res3 = np.tanh(layer3)
        return res3

