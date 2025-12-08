# System Specification
# The assignment for this module is to implement a movie record system in Python. You are asked to build a system by using object
# oriented programming concepts. It should be possible to create objects from your implemented Python classes. Each object should
# contain information about different parts of the system. The objects should interact with each other to achieve the correct functionality
# of the system. There are several Python classes to be written for this assignment. The system should include the Python classes for
# Moview, MovieList, Actors and ActorsList. See the Tasks section below for specific details about each class.
# Programming Tasks
# Design and implement a software system for a fictitious movie management system. Your system should follow object oriented
# programming approach. It should contain the following components each represented in a Python class:
# • Movies: Define a Python class with methods to do the following:
# 1. Define a constructor to create new move records with the following details:
# a. Randomly generated ID, title, year, genre and release date.
# 2. Define different methods for setting the following details. You should have one method for each detail:
# a. title, year, genre and release date.
# 3. Define different methods to retrieve the following detail. You should have one method for each detail:
# a. title, year, genre and release date
# 4. You should include appropriate error checking and detailed comments in our code.
# • MovieList: Define a Python class with methods to do the following:
# 1. Define a constructor to create an object of the MovieList class.
# 2. A method to store a collection of movie objects that are created using the Movie class above. You should use a dictionary
# for to store the items with appropriate keys and values.
# 3. A method to search through the collection and find a movie by one or more of the following movie attributes: title, genre
# or release date.
# 4. A method to remove a movie from the collection based on the title of the movie.
# 5. A method to calculate and return the total number of movies stored in the collection.
# 6. You should include appropriate error checking and detailed comments in our code.
# • Actors: Define a Python class with functions to do the following:
# 1. Define a constructor to create new actor records with the following details:
# o First name, surname, gender and date of birth.
# 2. Define different methods for setting the following details. You should have one method for each detail: actor’s first
# name, surname, gender and date of birth.
# 3. Define different methods for retrieving the following details. You should have one method for each detail: actor’s first
# name, surname, gender and date of birth.
# 4. You should include appropriate error checking and detailed comments in our code.
# • ActorsList: Define a Python class with functions to do the following:
# 1. Define a constructor to create an object of the ActorsList class.
# 2. A method to store a collection (e.g., dictionary, lists, tuple etc.) of actors objects that are created with the class Actors.
# 3. A method to remove an actor (object) from the collection by giving the actor’s first name. This operation must inform
# program users if there are two or more actors with same first name.
# 4. A method to count the number of actors in the system.
# 5. A method to iterate through all the objects stored in the collection and return the details of an actor based on the first
# name of the actor.
# 6. You should include appropriate error checking and detailed comments in our code.
# • System testing: Write a python module to include appropriate code to automatically create the following objects:
# 1. A movie object named ‘007’ with all the details required for a movie.
# 2. A movie list object named ‘actions’ that contains ‘007’ object in the object’s collection.
# 3. An actor object named ‘JamesBond’ with all the details required for an actor in the class.
# 4. An actor list object named ‘all_actors’ that contains ‘JamesBond’ object in the object’s collection.
# 5. A statement to call the movie object method to get all the detail of the movie object “007”.
# 6. A statement to call the actor list object method to get the number of objects in its collection.
# 7. A statement to call the actor list object method to get the details of the actor James Bond
# 8. A statement to call the actor list object method to remove the details of the actor James Bond from the collection
# 9. A statement to call the actor list object method to get the number of objects in its collection.
# Design diagram: Create appropriate UML class diagram to model the software. The UML diagram should contain the full system
# design and should reflect your system implementation.
# 1. The UML diagram should include all the properties of the classes, the correct methods and the correct association
# between the classes. The diagram should reflect the system and class implementations.
# Demonstration: Prepare up to 10 minutes of recorded presentation of all the features and functionalities that you have
# implemented for this project. Your presentation should show at least the following aspects of your system:
# ▪ Clear view of the source code for the classes.
# ▪ All the source code for test statements for testing the system and output of those statements.
# ▪ You should describe the system features during the demonstration.
# Assessment Criteria
# Criteria for assessing software system: these indicate the level of academic work that will be assessed in the relevant part of the
# assessment requirements.

import random
from datetime import datetime
#1 Movies

class Movie:
    def __init__(self, title=" ", year="",genre="", release_date=""):
        self.movie_title = title
        self.movie_year = year
        self.movie_genre = genre
        self.movie_release_date = release_date
        self.movie_id = random.randint(100000, 999999)

#using the set method to set the values
    def set_title(self, title):
         self.movie_title = title

    def set_year(self, year):
        if year.isdigit():
            self.movie_year = year
        else:
            print("Year must be numbers only")

    def set_genre(self, genre):
        self.movie_genre = genre

    def set_release_date(self, release_date):
        try:
            dt = datetime.strptime(release_date, "%d/%m/%Y")
            self.movie_release_date = dt.strftime("%d/%m/%Y")
        except ValueError:
            print(f"Invalid release date '{release_date}'. Use DD/MM/YYYY format.")
            self.movie_release_date = None

# using get method to retrieve the values

    def get_title(self):
        return self.movie_title

    def get_year(self):
        return self.movie_year

    def get_genre(self):
        return self.movie_genre

    def get_release_date(self):
        return self.movie_release_date

#displaying the values method

    def display_details(self):
        print(f"Title: {self.movie_title}")
        print(f"Year: {self.movie_year}")
        print(f"Genre: {self.movie_genre}")
        print(f"Date: {self.movie_release_date}")
        print(f"ID: {self.movie_id}")
        print("-" * 30)

#creating objects

movie1 = Movie("Vikings", "1977", "Medieval", "24-04-1997")
movie2 = Movie("Sicilian", "1940", "Crime", "02-02-1940")
movie3 = Movie("Endless Romance", "2005", "Romance", "15-06-2005")
movie4 = Movie("Transformer", "1990", "Action", "19-10-1990")

movie1.display_details()
movie2.display_details()
movie3.display_details()
movie4.display_details()


#2 movielist class

class MovieList:
    # constructor to initialize the movielist
    def __init__(self):
#dictionary: for key value pairs from Movie
        self.movie_list = {}

    def store_movie(self, movie):
        self.movie_list[movie.get_title()] = movie

    def search_movie(self, title=None, genre=None, release_date=None):
        results = []

        for movie in self.movie_list.values():
            if ((title and movie.get_title().lower() == title.lower()) or
                (genre and movie.get_genre().lower() == genre.lower()) or
                (release_date and movie.get_release_date() == release_date)):
                results.append(movie)

        return results  # returns empty list if no matches

# for delete method

    def remove_movie(self, title):
        if title in self.movie_list:
            del self.movie_list[title]
            print(f"Movie '{title}' removed successfully.")
        else:
            print(f"Movie '{title}' not found in the collection.")

# To calculate total movies
    def total_movies(self):
        return len(self.movie_list)

# creating a movielist object
my_movies = MovieList()

# Store movies in the collection
my_movies.store_movie(movie1)
my_movies.store_movie(movie2)
my_movies.store_movie(movie3)
my_movies.store_movie(movie4)

# Display total number of movies
print("Total movies in collection:", my_movies.total_movies())
print("-" * 30)

# Search by title
found = my_movies.search_movie(title="Vikings")
for m in found:
    m.display_details()

# Search by genre
found = my_movies.search_movie(genre="Action")
for m in found:
    m.display_details()

# Remove a movie
my_movies.remove_movie("Transformers")

# Display total number of movies after removal
print("Total movies after removal:", my_movies.total_movies())



#3 Actor Class

class Actor:
# The constructor to initialize Actors Details
    def __init__(self, first_name="", last_name="", gender="", date_of_birth="" ):
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.date_of_birth = date_of_birth

# set method to update Actors Details

    def set_first_name(self, first_name):
        self.first_name = first_name
    def set_last_name(self, last_name):
        self.last_name = last_name
    def set_gender(self, gender):
        if gender.lower() in ["male", "female"]:
            self.gender = gender.capitalize()
        else:
            print(f"Invalid gender '{gender}'. Use 'Male' or 'Female'.")
            self.gender = None
    def set_date_of_birth(self, date_of_birth):
        try:
            dob = datetime.strptime(date_of_birth, "%d/%m/%Y")
            self.date_of_birth = dob.strftime("%d/%m/%Y")
        except ValueError:
            print(f"Invalid date of birth '{date_of_birth}'. Use DD/MM/YYYY format.")
            self.date_of_birth = None

#retrieving method or get method for Actors Details

    def get_first_name(self):
        return self.first_name
    def get_last_name(self):
        return self.last_name
    def get_gender(self):
        return self.gender
    def get_date_of_birth(self):
        return self.date_of_birth

# displaying Actors Details

    def display_details(self):
        print(f"First Name: {self.first_name}")
        print(f"Last Name: {self.last_name}")
        print(f"Gender: {self.gender}")
        print(f"Date of Birth: {self.date_of_birth}")
        print("-" * 30)

#creating an Actor object

actor1 = Actor("Van", "Helsing", "Male", "18/10/1942")
actor2 = Actor("Taraji", "Henson", "Female", "09/03/1972")
actor3 = Actor("Sean", "Connery", "Male", "31/05/1965")
actor4 = Actor("Angelina", "Jolie", "Female", "07/07/1977")

actor1.display_details()
actor2.display_details()
actor3.display_details()
actor4.display_details()


#4 ActorsList class

class ActorsList:
#constructor,  used list manage the Actors object so that it can accept Actors details that had same name

    def __init__(self):
        self.actor_list = []

# store method to add a new actors object to the list
    def store_actor(self, actor):

        if not isinstance(actor, Actor):
            print("Error: Only Actor objects can be stored.")
        else:
            self.actor_list.append(actor)
            print(f"Actor '{actor.get_first_name()} {actor.get_last_name()}' added successfully.")

# remove method to remove an actor from the list by their first name
    def remove_actor(self, first_name):

        if not first_name:
            print("Error: Please enter a valid first name.")
            return

        matches = [i for i in self.actor_list if i.get_first_name().lower() == first_name.lower()]

        if len(matches) == 0:
            print(f"No actor found with the first name '{first_name}'.")
        elif len(matches) > 1:
            print(f"There are multiple actors named '{first_name}'. No removal performed.")
        else:
            self.actor_list.remove(matches[0])
            print(f"Actor '{first_name}' removed successfully.")

# Total method use to calculate the total number of actors are on the list
    def total_actors(self):

        return len(self.actor_list)

# search method used to search for an actors existence using their first name
    def search_actor(self, first_name):

        if not first_name:
            print("Error: Please enter a valid first name.")
            return

        found = [i for i in self.actor_list if i.get_first_name().lower() == first_name.lower()]

        if len(found) == 0:
            print(f"No actor found with the first name '{first_name}'.")
        else:
            print(f"Found {len(found)} actor(s) named '{first_name}':")
            for actor in found:
                actor.display_details()


#ActorsList  SYSTEM TESTING
print("\n SYSTEM TESTING FOR ACTORSLIST \n")

# Step 2: Create the ActorsList object
actors_list = ActorsList()

# Step 3: Add actors to the list
actors_list.store_actor(actor1)
actors_list.store_actor(actor2)
actors_list.store_actor(actor3)
actors_list.store_actor(actor4)

# Step 4: Show total actors
print("\nTotal actors in the system:", actors_list.total_actors())

# Step 5: Search for an actor
print("\nSearching for 'Van':")
actors_list.search_actor("Van")

# Step 6: Try removing an actor
print("\nRemoving 'Van':")
actors_list.remove_actor("Van")

# Step 7: Show total after removal
print("\nTotal actors after removal:", actors_list.total_actors())

# Step 8: Search for a name that doesn't exist
print("\nSearching for 'Sean':")
actors_list.search_actor("Sean")


#Final System Testing

print("\n--- SYSTEM TESTING FOR MOVIE AND ACTOR SYSTEM ---\n")

#1 Create a Movie object named '007'
movie_007 = Movie("007", "2020", "Action", "15/10/2020")

#2 Create a MovieList object named 'actions' and add '007' to it
actions = MovieList()
actions.store_movie(movie_007)

#3 Create an Actor object named 'JamesBond'
JamesBond = Actor("James", "Bond", "Male", "11/11/1980")

#4 Create an ActorsList object named 'all_actors' and add 'JamesBond' to it
all_actors = ActorsList()
all_actors.store_actor(JamesBond)

#5 Call the movie object method to get all details of '007'
print("\n--- Movie Details ---")
movie_007.display_details()

#6 Call the actor list object method to get total number of actors
print("\n--- Total Actors in Collection ---")
print(f"Total Actors: {all_actors.total_actors()}")

#7 Call actor list method to get details of James Bond
print("\n--- Searching for Actor 'James' ---")
all_actors.search_actor("James")

#8 Call actor list method to remove James Bond from the collection
print("\n--- Removing Actor 'James' ---")
all_actors.remove_actor("James")

#9 Call actor list method to show number of actors again
print("\n--- Total Actors After Removal ---")
print(f"Total Actors: {all_actors.total_actors()}")
