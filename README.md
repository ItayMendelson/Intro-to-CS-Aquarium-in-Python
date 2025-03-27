# Intro-to-CS-Aquarium-in-Python
A python Intro to CS course assignment in Ben Gurion's university to practice OOP programming

**Overview:**
In the project users are able to choose the dimensions (height and width of the aquarium) with minimum size constraints.
The aquarium simulates an aquarium environment where different types of aquatic animals can live, move, interact, and follow their life cycles using ASCII art to represent the animals and the aquarium itself.
There are 2 main types of animals: Fish and Crab where we have two specific fishes: Scalar and Molly, and two types of Crabs: Ocypode and Shrimp.

**Principles:**
This assignment was created to practice OOP programming in python, meaning an emphasis on inheritance, abstraction, modularity and polymorphism. In addition, there was an emphasis on exceptions handling.


**File Structure:**
1. **Animal.py**: Abstract base class for all animals  
2. **Fish.py**: Base class for all fish types  
3. **Crab.py**: Base class for all crab types  
4. **Scalar.py** & **Molly.py**: Fish implementations  
5. **Ocypode.py** & **Shrimp.py**: Crab implementations  
6. **Aquarium.py**: Main environment class managing the simulation  
7. **Exceptions.py**: Custom exception classes for error handling

   
**Aquarium Rules:**
1. Animals lose food every 10 steps
2. Animals age every 10 steps
3. Animals die if they reach age 120 or run out of food
4. Collisions between animals and boundaries are handled automatically

**Running the Aquarium:**

1. Clone this repository:
   
    (`git clone https://github.com/your-username/Intro-to-CS-Aquarium-in-Python.git cd Intro-to-CS-Aquarium-in-Python`)

3. Create a driver script (for example, main.py) with the following content:
   
```python
from Aquarium import Aquarium

# Create an aquarium of size 50x30
aquarium = Aquarium(50, 30)

# Add some animals
# Parameters: (name, age, x, y, directionH, directionV, animaltype)
aquarium.add_animal("Nemo", 5, 10, 10, 1, 0, "scalar")
aquarium.add_animal("Dory", 3, 30, 8, 0, 1, "molly")
aquarium.add_animal("Sebastian", 7, 20, 25, 1, None, "ocypode")
aquarium.add_animal("Pepe", 2, 38, 25, 0, None, "shrimp")

# Display initial state
print(aquarium)
print(repr(aquarium))

# Run simulation for 20 steps
aquarium.several_steps(20)

# Display final state
print(aquarium)
print(repr(aquarium))

# Feed all animals
aquarium.feed_all()
```
Run the script:
`python main.py`


**This project is created for educational purposes as part of the Intro to CS course at Ben Gurion University.**
