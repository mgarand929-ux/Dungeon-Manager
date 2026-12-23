🏰 Dungeon Manager
Programming Fundamentals I | Final Project

Developer: Michael Garand
Language: Python
Project Type: Text-Based Adventure Game

📖 About the Project

Dungeon Manager is a text-based dungeon exploration game developed in Python as my final project for Programming Fundamentals I.

Players create their own character, select a character class, explore randomly generated dungeon encounters, battle enemies, discover treasure, and manage their inventory.

The project demonstrates my understanding of foundational programming concepts, including object-oriented programming, inheritance, conditional statements, loops, functions, file handling, and random event generation.

🎮 Features
⚔️ Character Creation

Players can create a custom character and choose between three classes:

Warrior: Higher health and defense.
Mage: Increased attack power with lower defensive capabilities.
Hunter: Balanced offensive and defensive attributes.

Each class has unique starting statistics.

🏹 Turn-Based Combat
Battle Goblins and Skeletons.
Attack enemies using character statistics.
Damage calculations account for enemy defense.
Choose whether to fight or flee.
Combat continues until the player or enemy is defeated.
🗺️ Dungeon Exploration

Players encounter randomized events, including:

Enemy encounters
Hidden treasure chests
Empty rooms
🎒 Inventory Management

Players can collect and use items to improve their character.

Available items include:

Health Potion: Restores 20 health.
Sword: Increases attack by 5.
Elven Sword: Increases attack by 15.
Shield: Increases defense by 5.
💾 Save and Load System

The game includes a file-based save system that allows players to:

Save character statistics.
Save inventory contents.
Load previously saved characters.
Continue playing with previously saved progress.
🛠️ Technologies Used
Python: Core programming language
Object-Oriented Programming: Character and enemy classes
Inheritance: Specialized enemy classes
File I/O: Saving and loading game data
Random Module: Randomized dungeon events

No third-party Python libraries are required.

💻 How to Run
Requirements
Python 3 installed
A terminal or IDE such as Visual Studio Code
Installation

1. Clone the repository

git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git


2. Navigate to the project directory

cd YOUR-REPOSITORY


3. Run the game

python Final-Project.py

Important Note

The original project uses a Windows-specific file path for saving and loading game progress.

To use the save/load functionality on another computer, update the file paths in the saveGame() and loadGame() functions.

📚 Programming Concepts Demonstrated

Throughout this project, I applied several concepts learned in Programming Fundamentals I:

Classes and Objects: Creating characters with individual attributes.
Inheritance: Creating specialized enemies from a parent Character class.
Functions: Organizing game mechanics into reusable components.
Conditional Statements: Handling player decisions and game events.
Loops: Managing the main game menu and combat encounters.
Lists: Storing inventory items and random events.
File Handling: Writing and reading saved game information.
User Input: Creating an interactive command-line experience.
🚀 Future Improvements

Potential improvements include:

Adding additional character classes.
Introducing more enemies and boss battles.
Creating a leveling and experience system.
Expanding dungeon exploration.
Improving the save/load system.
Adding a graphical user interface.
Implementing difficulty settings.
🎓 Project Background

This project was developed as the final assignment for my Programming Fundamentals I course.

My goal was to combine the programming concepts I learned throughout the semester into a functional, interactive game.

Developing Dungeon Manager helped strengthen my understanding of Python, object-oriented programming, debugging, and organizing larger programs into manageable components.

👨‍💻 Author

Michael Garand

Programming Student | Python Developer
