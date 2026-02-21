"""
Pet dictionaries
Dmitrii Dolgov
2/17/2026
"""

Voyager = {
    "type":"cat",
    "owner":"Bria"
}

Jack = {
    "type":"dog",
    "owner":"Michael"
}

Blacky = {
    "type": "cat",
    "owner": "Zack"
}

Dude = {
    "type" : "Iguana",
    "owner" : "Alex"
}

pets = [Voyager, Jack, Blacky, Dude]

for petdict in pets:
    print(petdict["owner"], petdict["type"])