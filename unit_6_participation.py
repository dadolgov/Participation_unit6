"""
Pet dictionaries
Dmitrii Dolgov
2/17/2026
Prints out the pet info
"""
# initializing dictionaries
Voyager = {
    "name":"Voyager",
    "type":"cat",
    "owner":"Bria"
}
Jack = {
    "name":"Jack",
    "type":"dog",
    "owner":"Michael"
}
Buddy = {
    "name": "Buddy",
    "type": "dog",
    "owner": "Zack"
}
Dude = {
    "name" : "Dude",
    "type" : "iguana",
    "owner" : "Alex"
}
# list of dictionaries
pets = [Voyager, Jack, Buddy, Dude]
# printing pet info 
for petdict in pets:
    print(f"{petdict["name"]} is {petdict["owner"]}'s {petdict["type"]}")