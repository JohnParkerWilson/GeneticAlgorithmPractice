import random
import math

# Function to maximize
def f(x, y):
  return ((1-x)**2) * math.exp(-x**2-(y+1)**2) - (x - x**3 - y**3) * math.exp(-x**2-y**2)

# binary/decimal conversion helper functions
# Should keep to range of -2 to 2
# bitstring = x or y as bits
def binToDeci(bitstring, range = 2):
  max = range
  min = -range
  n = len(bitstring)
  b = int(bitstring, 2)
  intSize = (2 ** n) - 1
  asDeci = min + (b / intSize) * (max - min)
  return asDeci

# x = decimal value, bitLen = number of bits
def deciToBin(x, bitLen, range = 2):
  max = range
  min = -range
  intSize = (2 ** bitLen) - 1
  asBin = int((x - min) / (max - min) * intSize)
  return format(asBin, f'0{bitLen}b') # Compensate for bit
# binary/decimal conversion helper functions


# Genetic Operators
# Crossover
def crossoverOperator(parent1, parent2, crossRate):
  if random.random() < crossRate:
    # Get random cross point
    crosspoint = random.randint(1, len(parent1) - 1)
    child1 = parent1[:crosspoint] + parent2[crosspoint:]
    child2 = parent1[:crosspoint] + parent2[crosspoint:]
  else:
    child1 = parent1
    child2 = parent2
  return child1, child2

# Mutation
def mutationOperator(bitstring, mutRate):
  bits = list(bitstring)
  for i in range(len(bits)): # Iterate through bitstring
      if random.random() < mutRate:
          bits[i] = '1' if bits[i] == '0' else '0'
  return ''.join(bits)
# Genetic Operators

# Genetic Algorithm function
def GeneticAlgorithm(
  popSize = 8,
  generations = 200,
  crossRate = 0.7,
  mutRate = 0.01,
):
  # Each chromosome should be 16 bits, 8 bits per variable
  bitLen = 8  # Bits per variable
  chromLen = bitLen * 2 # x bits + y bits

  # Initialize population with random binary bitstrings
  population = [
      ''.join(random.choice("01") for _ in range(chromLen))
      for _ in range(popSize)
  ]

  # For set number of generations
  for gen in range(generations):

    # convert bits, evaluate fitness
    scores = [] # Scores as (f(x,y), (x,y))
    for chrom in population:
      # Binary conversion
      x_Bits = chrom[:bitLen]
      y_Bits = chrom[bitLen:]

      x = binToDeci(x_Bits)
      y = binToDeci(y_Bits)

      # Fitness evaulation
      fitness = f(x, y)
      scores.append((fitness, chrom))

    # Sort by highest fitness
    scores.sort(reverse=True, key=lambda p: p[0])

    # Get best scores for new population
    newPop = [scores[0][1]]

    # Get random parents
    def getParent():
      candidates = random.sample(scores, len(scores))
      return max(candidates, key=lambda p: p[0])[1]

    # Reproduce
    while len(newPop) < popSize:
      parent1 = getParent()
      parent2 = getParent()

      # Crossover
      child1, child2 = crossoverOperator(parent1, parent2, crossRate)

      # Mutation
      child1 = mutationOperator(child1, mutRate)
      child2 = mutationOperator(child2, mutRate)

      newPop.append(child1)
      if len(newPop) < popSize:
          newPop.append(child2)

    population = newPop

  # Return best result
  bestFit, bestChrom = scores[0]
  finalXbits = bestChrom[:bitLen]
  finalYbits = bestChrom[bitLen:]
  return bestFit, binToDeci(finalXbits), binToDeci(finalYbits)


# driver code
bestFit, bestX, bestY = GeneticAlgorithm()
print("Best Fit:")
print("f(x,y) =", bestFit)
print(" Where ")
print("x =", bestX)
print("y =", bestY)
