---

## Project 1: Personal Reading Tracker (Warm-up)
**Goal:** Rebuild your "write a lot of code" stamina.

### What to build
A CLI app to track books, reading sessions, and stats. No external database—just JSON files.

### Core Classes
```python
class Book:
    def __init__(self, title, author, total_pages, genre): ...

class ReadingSession:
    def __init__(self, book_id, start_page, end_page, date): ...

class Library:
    def add_book(self, book): ...
    def start_session(self, book_id, pages_read): ...
    def get_stats(self, book_id): ...  # pages/day, % complete, genre breakdown
    def save(self): ...  # JSON
    def load(self): ...
```

### Why this works
- Pure CRUD, but **lots** of it.
- You must handle `datetime`, file I/O, and data relationships.
- Forces you to think: *"Where does this data live? Who owns it?"*

**Constraint:** Build the menu system yourself (input loops). No `click` or `argparse` unless you want to add them later.

---

## Project 2: Vending Machine Simulator
**Goal:** Master state machines and defensive OOP.

### What to build
A terminal vending machine with slots, money handling, and an admin panel.

### Core Classes
```python
class Product:
    name, price_cents, quantity

class Slot:
    slot_code ("A1"), product, capacity

class CashBox:
    # Tracks inserted money, calculates change
    # CRITICAL: Store everything in cents (integers). Never float for money.

class VendingMachine:
    states: IDLE, ACCEPTING_MONEY, DISPENSING, RETURNING_CHANGE
    
    def insert_coin(self, cents): ...
    def select_product(self, slot_code): ...
    def press_cancel(self): ...
    def admin_restock(self, password): ...
    def admin_sales_report(self): ...
```

### Features
- Insert coins → select product → get product + change
- If exact change unavailable: reject purchase, return money
- Admin mode with password protection
- Persistent transaction log (CSV)

### Why this works
- The logic is 100% obvious (`if balance >= price: dispense()`).
- But the **state management** gets messy quickly if you don't structure it.
- You'll naturally want an enum for states, validation methods, and clean separation.

---

## Project 3: Text Adventure Game Engine
**Goal:** Heavy OOP, relationships, and state persistence.

### What to build
A reusable engine (not just one game). Think Zork-lite.

### Core Classes
```python
class Room:
    connections = {"north": room_id, "east": room_id}
    items = []
    npcs = []

class Item:
    name, description, usable_on: str  # e.g., "key" usable_on "door"

class Player:
    location: Room
    inventory: Inventory
    health: int

class Quest:
    description, required_items=[], completed=False

class GameEngine:
    def parse_command(self, raw_input: str): ...  # "pick up key", "use key on door"
    def move(self, direction): ...
    def save_game(self, filename): ...  # pickle or JSON
    def load_game(self, filename): ...
```

### Features
- 10 rooms with items, locked doors, keys
- Inventory with weight limit
- Combine items (`use rope on hook`)
- Quest log
- Save/load anywhere

### Why this works
- You will write **a lot** of boilerplate. That's the point.
- Teaches composition: *A Room has Items. A Player has an Inventory. A GameEngine has a World.*
- The "AI" of NPCs can be as simple as `if player.has_item("amulet"): say("You may pass")`.

---

## Project 4: 2D Warehouse Robot (Terminal Graphics)
**Goal:** Your first step toward robotics. Lots of state, simple rules.

### What to build
A 20×20 grid warehouse. A robot moves around picking and dropping packages.

### The Grid
Render it in terminal. Use emojis or ASCII:
```
🤖 . . 📦 . . . . .
. . . . . . . . . .
. . . 🚧 . . . . .
. . . . . . 📦 . .
```

### Core Classes
```python
class Grid:
    def __init__(self, width, height): ...
    def add_entity(self, x, y, entity): ...
    def render(self): ...  # print to terminal

class Robot:
    x, y, battery: 100, holding: Package|None
    def move(self, dx, dy): ...
    def pick(self): ...
    def drop(self): ...
    def scan(self): ...  # returns entities within 2 squares

class Package:
    pickup_location, destination_location, weight

class Charger:
    x, y

class WarehouseController:
    def run(self): ...  # main loop: get command, update, render
```

### Rules (Dead Simple Logic)
- Commands: `NORTH 3`, `PICK`, `DROP`, `SCAN`, `STATUS`
- Battery drains by 1 per move. At 20%, robot **must** return to charger.
- If carrying heavy package, battery drains 2× faster.
- Cannot move through walls (`🚧`).
- `SCAN` prints nearby items.

### Why this works
- You will manage a lot of state: robot position, battery, cargo, grid contents.
- The "AI" is just rules: `if battery < 20: navigate_to_charger`.
- Very close to real robotics (ROS nodes are just state + sensor callbacks + actuators).

---

## Project 5: Plugin-Based Task Pipeline
**Goal:** Advanced OOP, dynamic loading, interfaces. Interview gold.

### What to build
A system like GitHub Actions or a mini-Airflow, but purely local.

### Core Design
```python
from abc import ABC, abstractmethod

class Step(ABC):
    @abstractmethod
    def run(self, input_data: dict) -> dict: ...

# --- Plugins in a /plugins folder ---
class ReadCSV(Step):
    def run(self, input_data): ...

class FilterRows(Step):
    def run(self, input_data): ...

class SendEmail(Step):
    def run(self, input_data): ...
```

### The Engine
```python
class Pipeline:
    def __init__(self, config_path): ...
    def load_plugins(self): ...  # scan /plugins, import dynamically
    def run(self): ...
    def save_state(self): ...  # if step 3 fails, resume from step 3
```

### Config (JSON)
```json
{
  "pipeline": [
    {"step": "ReadCSV", "file": "data.csv"},
    {"step": "FilterRows", "column": "age", "min": 18},
    {"step": "SendEmail", "to": "admin@example.com"}
  ]
}
```

### Features
- Dynamic plugin loading (no hardcoded imports)
- Pass output of step N as input to step N+1
- Retry failed steps (3 attempts)
- Execution log with timestamps

### Why this works
- Forces abstract base classes, reflection (`__subclasses__`), and dynamic imports.
- The logic is trivial (`for step in steps: step.run()`), but the **architecture** is real.
- Directly applicable to agent frameworks (LangChain is basically this).

---

## Project 6: Home Rule Engine (Agent Logic)
**Goal:** Event-driven reasoning without neural networks.

### What to build
A simulation of a smart home where you define rules, and the system executes actions when conditions are met.

### Core Classes
```python
class Sensor:
    name, value  # temperature=28, motion=True, time=20:30

class Action:
    device, command  # "ac", "turn_on"

class Rule:
    conditions = [Condition, Condition]  # AND logic
    actions = [Action, Action]
    
    def evaluate(self, sensors: list) -> bool: ...

class HomeBrain:
    sensors: list
    rules: list
    
    def tick(self): ...  # every second, check all rules
    def simulate(self, minutes: int): ...  # fast-forward time
```

### Example Rules (User writes these in a config file)
```
IF temperature > 28 AND time > 18:00 THEN ac.turn_on
IF motion == False AND time > 23:00 THEN lights.turn_off
IF door_open == True AND away_mode == True THEN alert.send
```

### Features
- Simulate sensor changes over time (temperature rises, motion detected, etc.)
- Rule conflict resolution (two rules try to toggle the same device—what happens?)
- History log: "At 20:35, Rule #3 fired: AC turned ON because temp=29"

### Why this works
- This **is** an agent. It perceives (sensors), reasons (rules), and acts (commands).
- Zero tricky algorithms. Just clean OOP and state tracking.
- Perfect bridge to later adding a planner or behavior trees.

---

## Your Schedule

| Week | Project | Focus |
|------|---------|-------|
| 1 | Reading Tracker | File I/O, classes, muscle memory |
| 2 | Vending Machine | State machines, validation |
| 3-4 | Text Adventure Engine | Complex relationships, composition |
| 5-6 | Warehouse Robot | Spatial state, simple autonomy |
| 7-8 | Plugin Pipeline | ABCs, dynamic loading, architecture |
| 9-10 | Home Rule Engine | Event-driven logic, "agent" mindset |

---

## Start Right Now (Next 60 Minutes)

Open a blank file. Build **Project 1: Reading Tracker**.

**Do not use AI.** Use only:
- `datetime`
- `json`
- `pathlib`
- Standard input/output

Write the `Library` class first. Then `Book`. Then the CLI menu. If you forget a method name or JSON syntax, **look it up in the Python docs**—don't ask AI. The friction is the workout.

Once you have 200+ lines that run and can add a book, log a session, and show stats, you'll feel it coming back.
