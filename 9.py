import numpy as np
import random
class GeneticAlgorithm:
  def __init__(self, pop_size=50, chromosome_length=20, mutation_rate=0.01, crossover_rate=0.8,
generations=100):
    self.pop_size = pop_size
    self.chrom_length = chromosome_length
    self.mutation_rate = mutation_rate
    self.crossover_rate = crossover_rate
    self.generations = generations
    self.population = None
  def initialize_population(self):
    self.population = np.random.randint(0, 2, (self.pop_size, self.chrom_length))
  def fitness(self, individual):
    return np.sum(individual)
  def selection(self):
    fitness_scores = np.array([self.fitness(ind) for ind in self.population])
    probs = fitness_scores / fitness_scores.sum()
    parents_idx = np.random.choice(self.pop_size, size=self.pop_size, p=probs)
    return self.population[parents_idx]

  def crossover(self, parent1, parent2):
    if random.random() < self.crossover_rate:
       point = random.randint(1, self.chrom_length - 1)
       child1 = np.concatenate([parent1[:point], parent2[point:]])
       child2 = np.concatenate([parent2[:point], parent1[point:]])
       return child1, child2
    return parent1, parent2
  def mutation(self, individual):
    for i in range(self.chrom_length):
       if random.random() < self.mutation_rate:
         individual[i] = 1 - individual[i]
    return individual
  def evolve(self):
    self.initialize_population()
    best_fitness_history = []
    for gen in range(self.generations):
       parents = self.selection()
       offspring = []
       for i in range(0, self.pop_size, 2):
         p1 = parents[i]
         p2 = parents[(i + 1) % self.pop_size]
         c1, c2 = self.crossover(p1.copy(), p2.copy())
         offspring.append(self.mutation(c1))
         offspring.append(self.mutation(c2))
       self.population = np.array(offspring[:self.pop_size])
       best_fitness = max(self.fitness(ind) for ind in self.population)
       best_fitness_history.append(best_fitness)

       if gen % 20 == 0:
         print(f"Gen {gen}: Best fitness = {best_fitness}/{self.chrom_length}")
    best_solution = self.population[np.argmax([self.fitness(ind) for ind in self.population])]
    return best_solution, best_fitness_history

ga = GeneticAlgorithm()
best_solution, fitness_history = ga.evolve()
print(f"\nBest solution: {best_solution} (fitness: {ga.fitness(best_solution)})")