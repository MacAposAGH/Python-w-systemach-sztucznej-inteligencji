import math
import sys

epsilon = sys.float_info.epsilon
print(epsilon == math.pow(2, -52))
print(1 + epsilon > 1.0, 1 + epsilon/2 > 1.0, )