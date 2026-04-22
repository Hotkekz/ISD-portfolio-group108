# WEEK 5

# INHERITANCE AND POLYMORPHISM

## **I. Inheritance**

`Inheritance` in Python is like passing down traits from `parents` to `children`. In the same way that a child may look like their parent or behave like them, a class in Python can `"inherit"` things (like actions and properties) from another class.

Inheritance helps us avoid repeating code and makes it easier to organize and understand our programs.

Imagine a parent who knows how to `cook`, `drive`, and `speak English`. Now, their child is learning from them.

The child does not have to learn cooking from scratch—they inherit that knowledge.

The child can also learn extra things, like coding or playing guitar, that the parent doesn't know.

So the child has:

- Everything the parent had (cook, drive, speak English),

- Plus their own special skills (coding, guitar).

<br>

This is how inheritance works in Python:

The `Parent class` has general abilities.

The `Child class` takes those abilities and can add or change some.

In Python, every class automatically inherits from the `object` class, even if we don’t say it.

Inheritance is useful for a few reasons:

1. **Sharing knowledge (code reuse):**  
   Imagine a parent who knows how to `cook`, `drive`, and `speak English`. Their child does not have to learn these from scratch because they inherit this knowledge. This saves time and effort, just like reusing code instead of writing it again.

2. **Building a family tree (class hierarchy):**  
   Just like a family has parents and children, classes can be organized in a hierarchy. The parent has some skills, and the child has those plus their own new skills. For example:

   - Parent: `cook()`, `drive()`, `speak English()`
   - Child: inherits all those, plus can `do_homework()` and `play guitar()`


```python
           Parent
      /      |       \
 cook()   drive()  speak_english()
              |
            Child
         /        \
do_homework()     play_games()

```


3. **Changing how things work (method overriding):**  
   Sometimes, the child might do something differently. For example, the parent’s way of driving might be simple, but the child could have their own style. In programming, this means the child class can change or improve a method it inherits.


<br>


---

<br>

## **Exercise 1: Simple Inheritance**

Create a file name `lab_week5.py `

create a main class called `Vehicle`. It will contain all the common features and actions that every type of vehicle shares. This class will serve as the foundation for other specific vehicle types.

![Inheritance between vehicle and car](./images/diagram1.png)

`Python Example`

```python
class Vehicle:
    def __init__(self, colour, weight, max_speed):
        self.colour = colour
        self.weight = weight
        self.max_speed = max_speed

    def move(self, speed):
        print(f"The vehicle is moving at {speed} km/h")

```

<br>

From the code above, each vehicle has basic features like colour, weight, and max_speed. To keep things simple, we will use these three attributes and one method. 

Next, create a child `Cars`. This class inherits attributes from the Vehicle class. 

Syntax to inherit from a class:

```python
class NewClassName(ParentClassName):
```

Using the above syntax, proceed to define a `Car` class.

```python
class Car(Vehicle):

    def move(self, speed):
        print(f"The car is driving at {speed} km/h")
```

From the above snippet, the Car class inherits from the Vehicles class. So automatically tthe Car class gets all the Vehicle’s features. 

Also, the move method is overriden, which means the Car will now use its own version of move instead of the one from the Vehicle class.

Testing the snippet of code by creating 2 seperate objects, one for the Vehicle class and one for the Car class.

### Test Code

```python
generic_vehicle = Vehicle("red", 1000, 200)
generic_vehicle.move(100)
car = Car("blue", 1500, 250)
car.move(150)
```

Output:
```console
The vehicle is moving at 100 km/h
The car is driving at 150 km/h
```

<br>

To add a new attribute to the `Car `class — for example, the `form factor` like *Hatchback* or *SUV* — we can update the class by including an `__init__` method. This allows us to add the new `form\_factor` attribute to each car. To do this, we will replace the earlier code with a new version that includes this extra detail.

**UML Diagram**

![UML Diagram 2](./images/diagram2.png)

Updated **Car class** Code:

```python
class Car(Vehicle):

    def __init__(self, colour, weight, max_speed, form_factor):
        self.colour: colour
        self.weight = weight
        self.max_speed = max_speed
        self.form_factor = form_factor

    def move(self, colour, speed, form_factor):
        print(f"The {colour} {form_factor} car is driving at {speed} km/h")

```

Before we proceed to test the code, let's change the Car object to include the form_factor parameter.

**Test Code**

```python
car = Car("blue", 1500, 250, "SUV")
car.move("white", 150, "SUV")

```

Output: 

```console
The vehicle is moving at 100 km/h
The white SUV car is driving at 150 km/h

```

---

## **Exercise 2: Super() function**

When a child class like Car has to include many attributes from its parent class Vehicle, rewriting all of them can become messy.

To make this easier, we use the `super()` function. It lets us call the parent class’s `__init__` method from inside the child class. This way, all the parent’s attributes are set automatically, and we only need to add the extra ones in the child class.

So instead of repeating everything, we just use `super()` to keep the code clean and simple. Click [here](https://www.programiz.com/python-programming/methods/built-in/super) to learn more on `super()` function

Rewrite the Car class to be:

```python
class Car(Vehicle):
    def __init__(self, colour, weight, max_speed, form_factor):
    super().__init__(colour, weight, max_speed)
    self.form_factor = form_factor
```

Let's add more child classes - `ElectricCar` class and `PetrolCar` class so they inherit from `Car` class

**UML Diagram**

![Added Electric and Petrol class](./images/diagram3.1.png)

```python
class Electric(Car):
    def __init__(self, colour, weight, max_speed, form_factor, battery_capacity):
        super().__init__(colour, weight, max_speed, form_factor)
        self.battery_capacity = battery_capacity
    
    def move(self, speed):
        print(f"The electric car is driving at {speed} km/h")

class Petrol(Car):
    def __init__(self, colour, weight, max_speed, form_factor, fuel_capacity)
        super().__init__(colour, weight, max_speed, form_factor)
        self.fuel_capacity = fuel_capacity
    
    def move(self, speed):
        print("The petrol car is driving at {speed} km/h")

```

Just like in the `Car` class, we added an `__init__` method to both the `Electric` and `Petrol` classes. We also gave each of them their own `move` method. 


Create `objects` to `test` the new classes:

```python
electric_car = Electric("green", 1200, 200, "Hatchback", 100)
electric_car.move(100)

petrol_car = Petrol("red", 1500, 250, "SUV", 50)
petrol_car.move(150)

generic_vehicle = Vehicle("red", 1000, 200)
generic_vehicle.move(100)

```

Output:

```console
The electric car is driving at 100 km/h
The petrol car is driving at 150 km/h
The vehicle is moving at 100 km/h
```

We can see from the output that the move method shows different messages depending on which class is used. This is because each class has its own version of the move method.


### **Understanding Inheritance More Deeply**

To show the power of inheritance, let’s say we want to add a `maximum range` to both `Electric` and `Petrol` vehicles. We `could` add it `separately` in each class, but that would repeat code.

Instead, we should ask: `Who really needs this attribute?` It’s not just cars—`all vehicles` can have a maximum range. So, it makes sense to add it once in the `Vehicle` class. That way, all child classes will automatically have it.

**UML Diagram**

![Updated Vehicle class attribute](./images/diagram3.2.png)

**Updated `Vehicle` class**

```python
class Vehicle:

    def __init__(self, colour, weight, max_speed, max_range=None):
        self.colour = colour
        self.weight = weight
        self.max_speed = max_speed
        self.max_range = max_range 
```

To allow access to this max range attribute, we will do the following:

<br>

**Update `Car` class**

```python
class Car(Vehicle):

    def __init__(self, colour, weight, max_speed, form_factor, max_range=None):
        super().__init__(colour, weight, max_speed, max_range)
        self.form_factor = form_factor
```

<br>

**Update `Electric` class**

```python
class Electric(Car):
    def __init__(self, colour, weight, max_speed, form_factor, battery_capacity, max_range=None):
        super().__init__(colour, weight, max_speed, form_factor, max_range)
        self.battery_capacity = battery_capacity

```

<br>

**Update `Petrol` class**

```python
class Petrol(Car):
    def __init__(self, colour, weight, max_speed, form_factor, fuel_capacity, max_range=None):
        super().__init__(colour, weight, max_speed, form_factor, max_range)
        self.fuel_capacity = fuel_capacity
```

<br>

Output
```console
The electric car is driving at 100 km/h
The petrol car is driving at 150 km/h
```
<br>

---

<br>

**Task:**  Change the move method of the `electric` and `petrol` cars to include the maximum range of the
`vehicle`. 

For example, the move method of the `electric` car could print "The electric car is driving at 100
km/h and has a maximum range of 100 km".

Then modify the code that creates the electric and petrol car objects to include the `maximum range`
parameter. Run the code and see if your changes work as expected.

<br>

**UML Diagram**

![Diagram](./images/diagram3.3.png)

So we will update the classes to be:

```python
class Vehicle:

    def __init__(self, colour, weight, max_speed, max_range=None):
        self.colour = colour
        self.weight = weight
        self.max_speed = max_speed
        self.max_range = max_range

    def move(self, speed):
        print(f"The vehicle is moving at {speed} km/h")


class Car(Vehicle):

    def __init__(self, colour, weight, max_speed, form_factor, max_range=None):
        super().__init__(colour, weight, max_speed, max_range)
        self.form_factor = form_factor

    def move(self, speed):
        print(f"The car is driving at {speed} km/h")

class Electric(Car):

    def __init__(self, colour, weight, max_speed, form_factor, battery_capacity, max_range=None):
        super().__init__(colour, weight, max_speed, form_factor, max_range)
        self.battery_capacity = battery_capacity
    
    def move(self, speed, max_range):
        print(f"The electric car is driving at {speed} km/h and has a maximum range of {max_range} km\n")

class Petrol(Car):

    def __init__(self, colour, weight, max_speed, form_factor, fuel_capacity, max_range=None):
        super().__init__(colour, weight, max_speed, form_factor, max_range)
        self.fuel_capacity = fuel_capacity
    
    def move(self, speed, max_range):
        print(f"The petrol car is driving at {speed} km/h and has a maximum range of {max_range} km]\n")


```

<br>

**To test the classes create objects**

```python
electric_car = Electric("green", 1200, 200, "Hatchback", 100)
electric_car.move(100, 250)

petrol_car = Petrol("red", 1500, 250, "SUV", 50)
petrol_car.move(150, 250)

generic_vehicle = Vehicle("red", 1000, 200)
generic_vehicle.move(100)
```

<br>

**Output:**

```console
The electric car is driving at 100 km/h and has a maximum range of 250 km   

The petrol car is driving at 150 km/h and has a maximum range of 250 km   

The vehicle is moving at 100 km/h
```

<br>

## Exercise 3: **kwargs
Another way to add max_range and any future attributes to the Vehicle class is by using the `**kwargs` parameter. This lets us pass any number of keyword arguments to the `__init__` method, which are stored in a dictionary.

To make this work, we `add` `**kwargs` to the `child class’s` `__init__ method` and then pass it to `super()`. This allows the Vehicle class to receive and handle any extra attributes without changing the child classes every time we add something new.

If you want to know more about **kwargs, you can read here [https://www.digitalocean.com/community/tutorials/how-to-use-args-and-kwargs-in-python-3]

<br>

---

<br>


**Task**: Modify the `Electric` and `Petrol` classes to include **kwargs in the `__init__` method and
subsequently pass the keyword arguments to the Vehicle class via the `super()` function. Then run the
code with the objects that you have created previously and see whether everything still works as
expected.

<br>

**Modified Petrol classes**

```python
class Petrol(Car):
    def __init__(self, colour, weight, max_speed, form_factor, fuel_capacity, max_range=None, **kwargs):
        super().__init__(colour, weight, max_speed, form_factor, max_range, **kwargs)
        self.fuel_capacity = fuel_capacity

```

<br>

**Modified Electric class**

```python
class Electric(Car):
    def __init__(self, colour, weight, max_speed, form_factor, battery_capacity, max_range=None, **kwargs):
        super().__init__(colour, weight, max_speed, form_factor, max_range, **kwargs)
        self.battery_capacity = battery_capacity
    
```

To check if the updated class works correctly, we reuse the previously created objects. However, since max_range is now handled using **kwargs, we need to pass it as a keyword argument when creating the objects. This ensures the value is properly passed to the Vehicle class and used as expected.


```python
electric_car = Electric("green", 1200, 200, "Hatchback", 100, max_range=250)
electric_car.move(100)

petrol_car = Petrol("red", 1500, 250, "SUV", 50, max_range=250)
petrol_car.move(150)

generic_vehicle = Vehicle("red", 1000, 200)
generic_vehicle.move(100)
```

<br>

Output:

```console
The electric car is driving at 100 km/h and has a maximum range of 250 km

The petrol car is driving at 150 km/h and has a maximum range of 250 km     

The vehicle is moving at 100 km/h
```

<br>

**Additional example**
We can add a new attribute to the `Vehicle` class — the number of seats — by including a seats parameter in its `__init__` method. Thanks to `**kwargs`, we don't need to update any of the child classes. We can simply create a new object from `Car`, `Electric`, or `Petrol` and pass the seats value directly.

![diagram 3.4](./images/diagram3.4-.png)

<br>

**Updated `Vehicles` class**

```python
class Vehicle:
    def __init__(self, colour, weight, max_speed, max_range=None, seats=None):
        self.colour = colour
        self.weight = weight
        self.max_speed = max_speed
        self.max_range = max_range
        self.seats = seats
```

Test whether this works as expected by `creating` an object:

```python
generic_electric_car = Electric("red", 1000, 200, "SUV", 100, max_range=500, seats=5)
generic_electric_car.move(100)
print(generic_electric_car.seats)
```
<br>

Output:

```console
The electric car is driving at 100 km/h and has a maximum range of 500 km

5
```

---

**Task:** Change the code so that it now also includes the child class of `Vehicle`: `Plane` with its additional
child classes `Propeller` and `Jet`. Ensure that the move method of each class derived from `Plane` says
"`Fly`" instead of "`Drive`". Additionally, add a `wingspan` attribute to the `Plane` class, a `propeller_diameter` attribute to the `Propeller` class and an `engine_thrust` attribute to the `Jet` class. Ensure that you can `create` objects of each class and that the attribute`s are set correctly.


Updated Vehicle class diagram

![Updated Vehicle class diagram](./images/diagram5.png)

<br>

**Plane class**

```python
class Plane(Vehicle):
    def __init__(self, colour, weight, max_speed, wingspan, **kwargs):
        super().__init__(colour, weight, max_speed, **kwargs)
        self.wingspan = wingspan

    def move(self, speed):
        print(f"The plane is flying at {speed} km/h")

```

<br>

**Propeller class**

```python

class Propeller(Plane):
    def __init__(self, colour, weight, max_speed, wingspan, propeller_diameter, **kwargs):
        super().__init__(colour, weight, max_speed, wingspan, **kwargs)
        self.propeller_diameter = propeller_diameter

    def move(self, speed):
        print(f"The propeller plane is flying at {speed} km/h")

```

<br>

**Jet class**

```python
class Jet(Plane):
    def __init__(self, colour, weight, max_speed, wingspan, engine_thrust, **kwargs):
        super().__init__(colour, weight, max_speed, wingspan, **kwargs)
        self.engine_thrust = engine_thrust

    def move(self, speed):
        print(f"The jet is flying at {speed} km/h")

```

<br>

To test the new class, let's create new objects

```python
# Vehicle object
vehicle = Vehicle("red", 1000, 200, max_range=500, seats=5)
vehicle.move(100)

# Car object
car_vehicle = Car("red", 1000, 200, "SUV", max_range=500, seats=5)
car_vehicle.move(100)

# Electric car object
generic_electric_car = Electric("red", 1000, 200, "SUV", battery_capacity=100, max_range=500, seats=5)
generic_electric_car.move(100)

# Petrol car object
generic_petrol_car = Petrol("red", 1000, 200, "SUV", fuel_capacity=100, max_range=500, seats=5)
generic_petrol_car.move(100)

# Plane object
plane_vehicle = Plane("white", 3000, 400, wingspan=20, max_range=800, seats=2)
plane_vehicle.move(250)

# Propeller plane object
propeller_plane = Propeller("white", 3000, 400, wingspan=20, propeller_diameter=3.5, max_range=800, seats=2)
propeller_plane.move(250)

# Jet plane object
jet_plane = Jet("gray", 5000, 900, wingspan=35, engine_thrust=15000, max_range=1200, seats=4)
jet_plane.move(750)
```

<br>

**Output:**

```console
The vehicle is moving at 100 km/h
The car is driving at 100 km/h
The electric car is driving at 100 km/h and has a maximum range of 500 km     

The petrol car is driving at 100 km/h and has a maximum range of 500 km       

The plane is flying at 250 km/h
The propeller plane is flying at 250 km/h
The jet is flying at 750 km/h
```
---

<br>

## 3. Multiple Inheritance

Sometimes we come across something that does not fit neatly into just one category. For example, imagine a **car that can also fly**. It is not just a car, and it is not just a plane — it is both.

This is where `**multiple inheritance**` comes in.

`Multiple inheritance` means a class can inherit from `more than one parent class`. This allows it to combine features and behaviors from both.

![multiple inheritance Flying car](./images/diagram6.png)

<br>

To demonstrate `multiple inheritance`, create a new class called **`FlyingCar`**. It will inherit from both the **`Car`** class and the **`Plane`** class, so it can drive like a car and fly like a plane.

```python
class FlyingCar(Car, Plane):
    def __init__(self, colour, weight, max_speed, form_factor, wingspan, **kwargs):
        # we need to add the wingspan to the keyword arguments so that following the MRO, the Plane class gets all the keyword arguments it needs
        super().__init__(colour, weight, max_speed, form_factor=form_factor, wingspan=wingspan, **kwargs)

    def move(self, speed):
        print(f"The flying car is driving or flying at {speed} km/h")

```

This means `FlyingCar` `inherits` features from both the `Car` and `Plane` classes

In the `FlyingCar` class:

- `form_factor` (from the `Car` class) and `wingspan` (from the `Plane` class) was included.

- `**kwargs` was used so that any additional attributes (like `seats`, `max_range`) can still be passed in and handled by the `parent` classes.

- `move()` method was `overode` to print a unique message that fits a flying car.

<br>

Let's create an object and see how it works:

```python
generic_flying_car = FlyingCar("red", 1000, 200, "SUV", 30, seats=5)
generic_flying_car.move(100)


print(generic_flying_car.seats, generic_flying_car.wingspan, generic_flying_car.form_factor)

```

<br>

**Output**:

```console
The flying car is driving or flying at 100 km/h
5 30 SUV
```

<br>

**Note**: A `mixin` is a way to `add` `extra` functionality to a `class` without making it a `parent` class in a typical `inheritance` chain.

Mixins is not used in this tutorial, but it is good to know the concept exists.

Click the link to learn more, (https://stackoverflow.com/questions/533631/what-is-a-mixin-and-why-are-they-useful)

<br>

## 4. Polymorphism
`Polymorphism` is a concept in Object-Oriented Programming (OOP) that `allows` different `classes` to `use` the `same` method name, but each class can have its own version of how that method behaves.

You can think of it like this: different types of vehicles all have a `move() `method, but each one moves in its own unique way:

- A car drives.

- A plane flies.

- A flying car can drive and fly.

- Even an animal can move — but it walks or runs.

<br>

Even though the `method` name is the same (`move())`, each class handles it `differently`. This is called method `overriding`.

Method `overriding` means a child class `replaces` the version of a method it inherited from a parent class with its own version.


<br>

**Note:** Some languages allow you to define multiple methods with the same name in the same class, but with different parameters. This is called method overloading.

**Example Pseudo-code:**

```python
function add_numbers(number1, number2):
    return number1 + number2

function add_numbers(number1, number2, number3):
    return number1 + number2 + number3
```

But in Python, this is not supported. If you try to create two methods with the same name, Python will only keep the last one and ignore the rest.

<br>

### Polymorphism Without Inheritance
You do not need all the classes to share a common parent to use polymorphism.


```python
class Animal:
    # we omit the __init__ method for brevity
    def move(self, speed):
        print(f"The animal is moving at a speed of {speed}")
    
generic_animal = Animal()
generic_animal.move(20)

```

If all the classes (e.g. Vehicle, FlyingCar, Animal, Plane, Electric car, Petrol car) have a method named move(), `polymorphism` can be used to treat them the same way:

```python
for movable_object in [generic_vehicle, generic_electric_car, generic_flying_car, generic_animal]:
    movable_object.move(20)

```

Each object will use its own version of move(), even though you're calling the method in the same way. This is the real power of polymorphism — writing flexible and reusable code.


## Complete Code Putting Everything Together

Below is the full Python code that includes all the classes used in this example:

- Vehicle  
- Car  
- Electric  
- Petrol  
- Plane  
- Propeller  
- Jet  
- FlyingCar

This code shows how inheritance, method overriding, polymorphism, and multiple inheritance are used in Python.


```python
class Vehicle:
    def __init__(self, colour: str, weight: int, max_speed: int, max_range: int = None, seats: int = None):
        """
        This is the base class for all vehicles.
        
        Parameters:
        - colour: the colour of the vehicle
        - weight: the weight of the vehicle in kg
        - max_speed: the top speed in km/h
        - max_range: how far the vehicle can go without stopping.
        - seats: number of seats in the vehicle
        """
        self.colour = colour
        self.weight = weight
        self.max_speed = max_speed
        self.max_range = max_range
        self.seats = seats

    def move(self, speed: int) -> None:
        """Prints how fast the vehicle is moving."""
        print(f"The vehicle is moving at {speed} km/h")


class Car(Vehicle):
    def __init__(self, colour: str, weight: int, max_speed: int, form_factor: str, **kwargs):
        """
        A class for cars that inherits from Vehicle.

        Parameters:
        - form_factor: e.g. 'SUV', 'Hatchback'
        - kwargs: other keyword arguments passed to the Vehicle class
        """
        super().__init__(colour, weight, max_speed, **kwargs)
        self.form_factor = form_factor

    def move(self, speed: int) -> None:
        """Prints how fast the car is driving."""
        print(f"The car is driving at {speed} km/h")


class Electric(Car):
    def __init__(self, colour: str, weight: int, max_speed: int, form_factor: str, battery_capacity: int, max_range: int = None, **kwargs):
        """
        An electric car class that inherits from Car.

        Parameters:
        - battery_capacity: size of the battery
        - max_range:  maximum driving range
        - kwargs: other keyword arguments passed to parent class
        """
        super().__init__(colour, weight, max_speed, form_factor, max_range=max_range, **kwargs)
        self.battery_capacity = battery_capacity

    def move(self, speed: int) -> None:
        """Prints how fast the electric car is driving and its range."""
        print(f"The electric car is driving at {speed} km/h and has a maximum range of {self.max_range} km\n")


class Petrol(Car):
    def __init__(self, colour: str, weight: int, max_speed: int, form_factor: str, fuel_capacity: int, max_range: int = None, **kwargs):
        """
        A petrol car class that inherits from Car.

        Parameters:
        - fuel_capacity: size of the fuel tank
        - max_range: maximum driving range
        - kwargs: other keyword arguments passed to parent class
        """
        super().__init__(colour, weight, max_speed, form_factor, max_range=max_range, **kwargs)
        self.fuel_capacity = fuel_capacity

    def move(self, speed: int) -> None:
        """Prints how fast the petrol car is driving and its range."""
        print(f"The petrol car is driving at {speed} km/h and has a maximum range of {self.max_range} km\n")


class Plane(Vehicle):
    def __init__(self, colour: str, weight: int, max_speed: int, wingspan: float, **kwargs):
        """
        A class for planes that inherits from Vehicle.

        Parameters:
        - wingspan: the width of the wings
        - kwargs: other keyword arguments passed to parent class
        """
        super().__init__(colour, weight, max_speed, **kwargs)
        self.wingspan = wingspan

    def move(self, speed: int) -> None:
        """Prints how fast the plane is flying."""
        print(f"The plane is flying at {speed} km/h")


class Propeller(Plane):
    def __init__(self, colour: str, weight: int, max_speed: int, wingspan: float, propeller_diameter: float, **kwargs):
        """
        A propeller plane class that inherits from Plane.

        Parameters:
        - propeller_diameter: the size of the propeller
        - kwargs: other keyword arguments passed to parent class
        """
        super().__init__(colour, weight, max_speed, wingspan, **kwargs)
        self.propeller_diameter = propeller_diameter

    def move(self, speed: int) -> None:
        """Prints how fast the propeller plane is flying."""
        print(f"The propeller plane is flying at {speed} km/h")


class Jet(Plane):
    def __init__(self, colour: str, weight: int, max_speed: int, wingspan: float, engine_thrust: int, **kwargs):
        """
        A jet plane class that inherits from Plane.

        Parameters:
        - engine_thrust: the power of the jet engine
        - kwargs: other keyword arguments passed to parent class
        """
        super().__init__(colour, weight, max_speed, wingspan, **kwargs)
        self.engine_thrust = engine_thrust

    def move(self, speed: int) -> None:
        """Prints how fast the jet is flying."""
        print(f"The jet is flying at {speed} km/h")


class FlyingCar(Car, Plane):
    def __init__(self, colour: str, weight: int, max_speed: int, form_factor: str, wingspan: float, **kwargs):
        """
        A flying car that inherits from both Car and Plane.

        Parameters:
        - form_factor: e.g. 'SUV'
        - wingspan: width of the wings
        - kwargs: other keyword arguments passed to both parent classes
        """
        # Pass wingspan to Plane through kwargs
        super().__init__(colour, weight, max_speed, form_factor=form_factor, wingspan=wingspan, **kwargs)

    def move(self, speed: int) -> None:
        """Prints how fast the flying car is flying or driving."""
        print(f"The flying car is driving or flying at {speed} km/h")


# Create and test objects
# Vehicle object
vehicle = Vehicle("red", 1000, 200, max_range=500, seats=5)
vehicle.move(100)

# Car object
car_vehicle = Car("red", 1000, 200, "SUV", max_range=500, seats=5)
car_vehicle.move(100)

# Electric car object
generic_electric_car = Electric("red", 1000, 200, "SUV", battery_capacity=100, max_range=500, seats=5)
generic_electric_car.move(100)

# Petrol car object
generic_petrol_car = Petrol("red", 1000, 200, "SUV", fuel_capacity=100, max_range=500, seats=5)
generic_petrol_car.move(100)

# Plane object
plane_vehicle = Plane("white", 3000, 400, wingspan=20, max_range=800, seats=2)
plane_vehicle.move(250)

# Propeller plane object
propeller_plane = Propeller("white", 3000, 400, wingspan=20, propeller_diameter=3.5, max_range=800, seats=2)
propeller_plane.move(250)

# Jet plane object
jet_plane = Jet("gray", 5000, 900, wingspan=35, engine_thrust=15000, max_range=1200, seats=4)
jet_plane.move(750)

# generic_flying_car object
generic_flying_car = FlyingCar("red", 1000, 200, "SUV", 30, seats=5)
generic_flying_car.move(100)

print(generic_flying_car.seats, generic_flying_car.wingspan, generic_flying_car.form_factor)


```

<br>

Output

```console
The vehicle is moving at 100 km/h
The car is driving at 100 km/h
The electric car is driving at 100 km/h and has a maximum range of 500 km

The petrol car is driving at 100 km/h and has a maximum range of 500 km  

The plane is flying at 250 km/h
The propeller plane is flying at 250 km/h
The jet is flying at 750 km/h
The flying car is driving or flying at 100 km/h
5 30 SUV
```

<br>

## 6. ToDO

In real life, many tasks need to be done over and over again. For example:

- Doing laundry every week

- Cleaning your room every two weeks

- Paying a monthly bill

Instead of creating these tasks manually every time, we can improve the ToDo app by automatically handling repeating tasks.

We will create a new class called `RecurringTask`.

The class will:

- Inherit from the existing `Task class` (so it keeps all the basic task features).

- Add a new attribute called `interval`.

The `interval` tells us how often the task should repeat. It's a simple text value like:

- "weekly"

- "monthly"

- "every 2 weeks"

This helps us know when to add the task again automatically.

We are using inheritance to avoid writing the same code again. Since a recurring task is still a task (just with a repeating schedule), it makes sense for RecurringTask to reuse everything from the Task class and add only what's new.

![Added RecurringTask](./images/diagram7.png)

<br>

Add RecurringTask class to the tasks module

```python
# Import the datetime module to work with dates and times
import datetime

class Task:
    """Represents a task in a to-do list."""

    def __init__(self, title: str, due_date: datetime.datetime, description: str = "") -> None:
        """
        Creates a new task with a title, due date

        Args:
            title (str): What the task is about.
            due_date (datetime): When the task should be finished.
            description (str): A short explanation about the task (optional).

        """
        self.title = title  # the name or title of the task
        self.completed = False  # task is not done yet
        self.date_created = datetime.datetime.now()  # time the task was created
        self.due_date = due_date  # when the task is due
        self.date_completed = datetime.datetime(1900, 1, 1)  # default value meaning "not yet completed"
        self.description = description  # optional description of the task

    def __str__(self) -> str:
        """
        Returns a readable summary of the task.
        Shows if the task is completed, when it was created and due, and its description.
        """
        status = "Yes" if self.completed else "No"  # show 'Yes' if completed
        # Show completed date only if task has been marked as done
        completed_info = (
            f", Completed on: {self.date_completed.strftime('%Y-%m-%d %H:%M')}"
            if self.date_completed != datetime.datetime(1900, 1, 1) else ""
        )
        return (
            f"Task: {self.title} | Description: {self.description} | "
            f"Completed: {status}{completed_info} | "
            f"Created on: {self.date_created.strftime('%Y-%m-%d')} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')} "
        )

    def mark_completed(self) -> None:
        """
        Marks the task as completed.

        This also saves the exact date and time the task was marked as done.
        """
        self.completed = True
        self.date_completed = datetime.datetime.now()  # set the time it was completed
        print(f"Task '{self.title}' marked as completed on {self.date_completed.strftime('%Y-%m-%d %H:%M')}.")

    def change_title(self, new_title: str) -> None:
        """
        Updates the task's title.

        Args:
            new_title (str): The new title the user wants to use.
        """
        old = self.title
        self.title = new_title
        print(f"Changed title from '{old}' to '{new_title}'.")

    def change_description(self, new_description: str) -> None:
        """
        Updates the task's description.

        Args:
            new_description (str): The new description the user wants to use.
        """
        old = self.description
        self.description = new_description
        print(f"Changed description from '{old}' to '{new_description}'.")


class RecurringTask(Task):
    """Represents a recurring task in a to-do list.
    Args:
    Task (Task): The task to be repeated.
    """
    def __init__(self, title: str, due_date: datetime.datetime, interval: datetime.timedelta):
        """Creates a new recurring task.
        Args:
        title (str): Title of the task.
        date_due (datetime.datetime): Due date of the task.
        interval (datetime.timedelta): Interval between each repetition.
        """
        super().__init__(title, due_date)
        self.interval = interval
        self.completed_dates : list[datetime.datetime] = [] # list of datetime.datetime objects

    def _compute_next_due_date(self) -> datetime.datetime:
        """Computes the next due date of the task.
        Returns:
        datetime.datetime: The next due date of the task.
        """
        return self.due_date + self.interval
        
    def __str__(self) -> str:
        return f"{self.title} (Recurring) | Due: {self.due_date.strftime('%Y-%m-%d')} | Interval: {self.interval.days} days | Completed on: {[d.strftime('%Y-%m-%d') for d in self.completed_dates]}"

```

<br>

From the above, the new `RecurringTask` class `inherits` from the base Task class and includes:

**1. interval**: This is a `timedelta` object and it informs how often the task repeats (e.g. every 7 days).

**2. completed_dates** :This is a list that stores the dates when the recurring task was completed. and it gives also a `history` of completions.

**3. _compute_next_due_date() method**: This is a helper method that calculates the next due date by adding the interval to the current date. This keeps the task on schedule.

**4. Overridden __str__() method**: This method, helps identify recurring tasks when we print or view tasks. It displays extra details like the interval and completed dates.

<br>

**Note**: We apply polymorphism by overriding the __str__ method, so recurring tasks print differently from regular tasks.

To allow users to create recurring tasks from the main app:

- Go to your main() module in the `main.py` page.

- At the top, import the class:

<br>

```python
from tasks import Task, RecurringTask
```

<br>

---

<br>


**Task:**
Modify choice "1" in the main function to allow the user to add a recurring task. For this, you should:
- ask the user whether they want to add a recurring task or a normal task
- if they want to add a recurring task, ask them to input a timedelta object in days. You can do this by
asking them to input a number and use this: interval = datetime.timedelta(days=int(interval)) to
convert the number to a timedelta object.
- then create a RecurringTask object and add it to the task list
- change the conditional that if it is simply a normal task, create a Task object and add it to the task list
Then, to test whether everything works as expected, we are going to modify the "test" code that we added
to the main module last week in the "propagate_task_list" function.

<br>

**tasklist.py (Add add_task_object method to TaskList class):**

```python
def add_task_object(self, task: Task) -> None:
    """Adds an already created task object (either Task or RecurringTask) to the list."""
    self.tasks.append(task)
    print(f"Task '{task.title}' added successfully on {task.date_created.strftime('%Y-%m-%d %H:%M')}.")

```


<br>

main.py:  Modify listoptions(): if choice == "1":

```python
from tasks import Task, RecurringTask

if choice == "1":
    task_type = input("Do you want to add a normal task or recurring task? (normal/recurring): ").strip().lower()
    title = input("Enter a task title: ")
    desc = input("Task description: ")

    try:
        due_date_input = input("Due date (YYYY-MM-DD): ")
        due_date = datetime.strptime(due_date_input, "%Y-%m-%d")

        if task_type == "recurring":
            interval_days = int(input("Enter interval in days (e.g., 7 for weekly): "))
            interval = timedelta(days=interval_days)
            task = RecurringTask(title, due_date, interval)
            task_list.add_task_object(task)
        else:
            task_list.add_task(title, desc, due_date)
    except ValueError:
        print("Invalid input. Make sure your date is YYYY-MM-DD and interval is a number.")

```

<br>

**Note:** Don't forget to import `from tasks import RecurringTask` at the top of main.py

Test the class using test objects below

```python
# sample recurring task
    r_task = RecurringTask("Go to the gym", datetime.now(), timedelta(days=7))
    r_task.completed_dates.append(datetime.now() - timedelta(days=7))
    r_task.completed_dates.append(datetime.now() - timedelta(days=14))
    r_task.completed_dates.append(datetime.now() - timedelta(days=22))
    r_task.date_created = datetime.now() - timedelta(days=28)
    task_list.add_task_object(r_task)
```

<br>

The output will be:

```console
Enter your name: group 24
Welcome GROUP 24!
Task 'Go to the gym' added successfully on 2025-06-07 17:17.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9): 2
1. Go to the gym (Recurring) | Due: 2025-07-05 | Interval: 7 days | Completed 
on: ['2025-06-28', '2025-06-21', '2025-06-13']
Total Tasks:  1

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9):
```

---

<br>

**Task:** Override the `mark_completed` method in the RecurringTask class to also update the due date.
For this, you should:
- add the current date to the completed_dates list (that is created when one calls the `mark_completed` method of this recurring task)
- update the due_date attribute of the recurring task by calling the _compute_next_due_date method.

Then, test whether this works as expected by running the main.py file and marking a recurring task as
completed. You should see that the due date of the recurring task is updated.


![diagram7.1](./images/diagram7.1.png)

<br>

Update the `RecurringTask` class to:

```python
def mark_completed(self) -> None:
    """
    Marks the recurring task as completed by:
    - Adding the current date to the completed_dates list.
    - Updating the due_date to the next due date using the interval.
    
    Overrides the base Task.mark_completed method.
    """
    now = datetime.datetime.now()
    self.completed_dates.append(now)
    self.due_date = self._compute_next_due_date()
    self.completed = True
    self.date_completed = now
    print(f"Recurring Task '{self.title}' marked as completed on {now.strftime('%Y-%m-%d %H:%M')}.")
    print(f"Next due date is now {self.due_date.strftime('%Y-%m-%d')}.")

```

<br>

To test the changes, run `main.py`

The output will be:

```console
Enter your name: group 24
Welcome GROUP 24!
Task 'Go to the gym' added successfully on 2025-06-07 17:35.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9): 2
1. Go to the gym (Recurring) | Due: 2025-07-05 | Interval: 7 
days | Completed on: ['2025-06-28', '2025-06-21', '2025-06-13']
Total Tasks:  1

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9): 4
1. Go to the gym (Recurring) | Due: 2025-07-05 | Interval: 7 
days | Completed on: ['2025-06-28', '2025-06-21', '2025-06-13']
Total Tasks:  1
Enter task number to mark complete: 1
Recurring Task 'Go to the gym' marked as completed on 2025-07-05 17:35.
Next due date is now 2025-07-12.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9): 2
1. Go to the gym (Recurring) | Due: 2025-07-12 | Interval: 7 
days | Completed on: ['2025-06-28', '2025-06-21', '2025-06-13', '2025-07-05']
Total Tasks:  1

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9):

```

<br>

## **Exercise 4 - Encapsulation**

`Encapsulation`, in Object-Oriented Programming (OOP), is the practice of hiding the internal details of how something works and exposing only what is necessary through well-defined methods (also called i`nterfaces`). This keeps code organized, secure, and easy to maintain.

**The Problem**

In our current `main()` function (especially in choice 4 and 5), we are accessing tasks directly like this:

```python
task_list.tasks[ix].mark_completed()
```

<br>

This means we are reaching into the list of `tasks` inside `TaskList`, bypassing its control. This is not good practice in Object-Oriented Programming.

We are breaking `encapsulation` by reaching into the `tasks list` from `outside` the class.

---

<br>

**Task:** Add a method to the `TaskList` class that allows us to access the `tasks` in a more controlled way.
For this, you should:
- Modify the `TaskList` class to include a method called `get_task` that takes an index as a parameter
and returns the task at that index.
- Modify the main function to use this method instead of accessing the tasks directly.
Then, test whether everything still works as expected by running the main.py file. You should see that
everything still works as before

Add `get_task()` method to `TaskList` class
In `task_list.py`, add the method below to the TaskList class:


<br>

```python
def get_task(self, index: int) -> Task:
    """
    Returns the task at the given index if it's valid.

    Args:
        index (int): The index of the task to retrieve.

    Returns:
        Task: The task at the specified index.

    Raises:
        IndexError: If the index is out of range.
    """
    if 0 <= index < len(self.tasks):
        return self.tasks[index]
    else:
        raise IndexError("Task index is out of range.")

```

Add update the mark_complete method in the TaskList class to replace

```python
self.tasks[index].mark_completed()
```

to 

```python
def mark_completed(self) -> None:
    """
    Lets the user mark a task as done using controlled access.
    """
    self.view_tasks()
    try:
        index = int(input("Enter task number to mark complete: ")) - 1
        task = self.get_task(index)  # uses encapsulated method
        task.mark_completed()
    except (ValueError, IndexError):
        print("Invalid task number.")

```

Run the `main.py` file

The output will be:

```console
Enter your name: group 24
Welcome GROUP 24!
Task 'Go to the gym' added successfully on 2025-06-07 17:52.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9): 1
Do you want to add a normal task or recurring task? (normal/recurring): recurring
Enter a task title: Do Assignment
Task description: Weekly assignments
Due date (YYYY-MM-DD): 2025-07-25
Enter interval in days (e.g., 7 for weekly): 7
Task 'Do Assignment' added successfully on 2025-07-05 17:53.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9): 2
1. Go to the gym (Recurring) | Due: 2025-07-05 | Interval: 
7 days | Completed on: ['2025-06-28', '2025-06-21', '2025-06-13']
2. Do Assignment (Recurring) | Due: 2025-07-25 | Interval: 
7 days | Completed on: []
Total Tasks:  2

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9): 4
1. Go to the gym (Recurring) | Due: 2025-07-05 | Interval: 
7 days | Completed on: ['2025-06-28', '2025-06-21', '2025-06-13']
2. Do Assignment (Recurring) | Due: 2025-07-25 | Interval: 
7 days | Completed on: []
Total Tasks:  2
Enter task number to mark complete: 2
Recurring Task 'Do Assignment' marked as completed on 2025-07-05 17:53.
Next due date is now 2025-08-01.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9): 2
1. Go to the gym (Recurring) | Due: 2025-07-05 | Interval: 
7 days | Completed on: ['2025-06-28', '2025-06-21', '2025-06-13']
2. Do Assignment (Recurring) | Due: 2025-08-01 | Interval: 
7 days | Completed on: ['2025-07-05']
Total Tasks:  2

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9):
```
<br>

## **7. Portfolio Exercises**

### **Portfolio Exercise 3**
Modify the UML diagram to include the new functionality. You can use draw.io to do this (or any other
tool such as StarUML). You can find the draw.io UML diagram starting point on Aula (ToDo_UML.drawio).
You can import this into the web app at https://app.diagrams.net/ and modify it. You can then export it
as a PNG file and add it to your portfolio. (Use this guide as guidance on how to modify class diagrams:
https://www.drawio.com/blog/uml-class-diagrams )
At the minimum, you should add the following:
- A new class called User. This class should have the following attributes: name, email.
- A new class called Owner. This class should inherit from the User class.
- Modifications to the TaskList class to include an owner attribute. This attribute should be of type
Owner and you should select an appropriate UML relationship between the TaskList and Owner
classes.

<br>

Updated UML diagram with the `new User`, `Owner`, and `modified TaskList` classes:


![Updated UML diagram with the new User, Owner, and modified TaskList classes](./images/diagram8.png)



<br>

## **Portfolio Exercise 4**
Add the functionality to the Python code. For this, you should:
- Create a new module called `users`. This module should contain the `User` and `Owner` classes both with
an `__str__` method that represents their attributes and whether they are Owner or User.
- Modify the `TaskList` class to include an `owner` attribute. This attribute should be of type `Owner` and
should be set when constructing a new TaskList object within the __init__ method.
- modify the `main` function to store and create the default task list with an owner instance.

<br>

Create `users.py` module

```python
# users.py
class User:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email

    def __str__(self) -> str:
        return f"User(name={self.name}, email={self.email})"

class Owner(User):
    def __str__(self) -> str:
        return f"Owner(name={self.name}, email={self.email})"

```

<br>

Modify `TaskList` class to include `owner` attribute
In `task_list.py`:

```python
from users import Owner

class TaskList:
    def __init__(self, owner: Owner) -> None:
        """
        Creates a task list for a specific user.
        The owner's name is saved and the task list starts empty.
        """
        self.owner = owner
        self.tasks: list[Task] = []  

```

<br>

Modify `main.py` to create an `owner` instance and pass it to Task`List

```python
from users import Owner
from task_list import TaskList

def main() -> None:
    # Ask user info for owner
    owner_name = input("Enter your name: ").capitalize()
    owner_email = input("Enter your email: ")

    owner = Owner(owner_name, owner_email)
    print(f"\nWelcome {owner.name}! Your email is {owner.email}")

    # Create task list with owner instance
    task_list = TaskList(owner)

    # Populate the task list with some sample tasks
    task_list = propagate_task_list(task_list)  

    # Start an infinite loop to show the menu until user chooses to exit
    while True:
        # Display the menu options
        print(f"\n To-Do List Menu - {task_list.owner.name}")
        

```

<br>

The output will be: 

```console
Enter your name: group 24
Enter your email: group24@student.uws.ac.uk

Welcome Group 24! Your email is group24@student.uws.ac.uk  
Task 'Go to the gym' added successfully on 2025-06-07 18:29.

 To-Do List Menu - Group 24
1. Add Task
2. View Tasks
3. Remove Task
4. Mark Task As Completed
5. Change Task Title
6. Change Task Due Date
7. Change Task Description
8. View Overdue Tasks
9. Exit
Select your option (1-9):
```

---

<br>

## Conclusion

In Week 5, we focus was on learning about **inheritance** and **polymorphism** in Python. These are important parts of object-oriented programming that help make code easier to reuse and manage.

**Inheritance** means one class can take features from another class. For example, if a parent class has actions like `drive()` and `cook()`, a child class can use those same actions without writing them again. The child class can also have its own new actions. This helps save time and keeps the code neat.

**Polymorphism** means different classes can use the same method name but do different things. For example, both a regular task and a recurring task can use a method called `__str__()`, but each one shows its information in a different way. This makes the program more flexible.

In the exercises, different types of vehicles were used to show how inheritance works. Then, the to-do list program was updated to let users add recurring tasks. This showed how to use inheritance and polymorphism in a real project.

Learning these ideas will help build better programs that are easier to update, fix, and grow. They are also useful when working on bigger projects later in the course.

---


<br>

You can see the full `main.py` code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week5/ToDoAppWeek5/main.py)

You can see the full `task_list.py` code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week5/ToDoAppWeek5/task_list.py)

You can see the full `tasks.py` code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week5/ToDoAppWeek5/tasks.py)

You can see the full `users.py` code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week5/ToDoAppWeek5/users.py)

You can see the full documentation of the codes in `doc.py` code [here](https://github.com/Ijema/OOP/blob/main/OOP%20Assignment/Week5/ToDoAppWeek5/doc.py)
