# Working with lists
from pyscript import display


homogenous_list = [5, 10, 15, 18]
heterogenous_list = [-1, 1.07, "Bye World", True]
empty_list = []
sample_list = [1, [2, 3, 4]]

display(homogenous_list, target='div1')
display(heterogenous_list, target='div1')
display(empty_list, target='div1')
display(sample_list, target='div1')

ranks = ['iron', 'bronze', 'silver', 'gold', 'platinum', 'diamond', 'ascendant', 'immortal', 'radiant']

display(ranks[2], target='div1')
display(ranks[5], target='div1')

sample_tuple = (1, 2, 3)
converted_list = list(sample_tuple) #is converting into a list

display(converted_list, target='div1')

class_adviser = 'Marc Lyndon Balmas.'
display(list(class_adviser), target='div1')

weapons = ['famas', 'rocket', 'phantom', 'vandal', 'tongue']
weapons2 = ['sword', 'molotov', 'a4a1','apache helicopter']
final_weapons = weapons + weapons2

display(final_weapons, target='div1')

nba_players = ['Wembeyama', 'Jason Kidd', 'Lebron James', 'Stephen Curry', 'Michael Jordan']
nba_players.append('Mama Ginobli')     # adding item to the end
nba_players.insert(3, 'Jordan Clarkson') # inserting item based on its index position
display(nba_players, target='div1')

desserts = ['taho', 'coffee jelly', 'mango crepe', 'ice cream', 'creme brulee', 'sundae']
del desserts[0]
desserts.remove('creme brulee')
desserts.pop(1)
desserts.clear()
display(desserts, target='div1')

DC_characters = ['batman', 'doctor fade', 'King Shark', 'green arrow', 'aquaman']
display('aquaman' in DC_characters, target='div1')
DC_characters.append('Joker')
display(len(DC_characters), target='div1')


sample_list2 = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0]
display(sample_list2.count(1), target='div1')

cars = ['Mitsubishi', 'Toyota', 'Mazda', 'Mini Cooper', 'Volkswagen', 'Honda Civic']
duplicate_cars = cars.copy()

display(duplicate_cars, target='div1')
display(cars, target='div1')

Marvel_heroes = ['Nova', 'Ironman', 'Daredevil', 'Cyclops', 'Spiderman', 'Gambit', 'Deadpool']
Marvel_heroes.sort(reverse=True)
display(Marvel_heroes, target='div1')

clubs = ['Glee', 'Science', 'Math', 'Monarch', 'Social Studies', 'Writer\'s Guild', 'ICT', 'COCC', 'Basketball', 'Volleyball', 'Rainbow Catering', 'Comm Arts', 'Marching Band', 'Art']
clubs.reverse()
display(clubs, target='div1')

music_artists = ['Justin Bieber', 'Midori', 'Almakram Arbison', 'Antonio Soliman']
display(sorted(music_artists), target='div1')
display(music_artists, target='div1')