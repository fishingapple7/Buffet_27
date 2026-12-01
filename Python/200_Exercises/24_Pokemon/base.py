import requests

a = 0
p = ""

print("Hello! Welcome to your very own pokedex, where you can find out facts about pokemon!")
print("We do hope that you find what you need and try not to make any typos!")
print("")

while(a==0):
    if(a==1):
        break
    p = input("What pokemon would you like to view? ")
    print("")


    pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/" + str(p)).json()

    # Use this JSON formatter to better visualize the JSON from the Pokemon website
    # https://jsonformatter.org/json-viewer

    print("name: " + str(pokemon["name"]))
    print("id: " + str(pokemon["id"]))
    print("height: " + str(pokemon["height"]))
    print("weight: " + str(pokemon["weight"]))
    print("base experience: " + str(pokemon["base_experience"]))
    print("")

    end = input("Would you like to stop using the pokedex? (Y, y, Yes, yes) ")
    print("")
    if(end=="Y" or end=="y" or end=="Yes" or end=="yes"):
        a = 1

print("Thank you for using the pokedex! We hope you will use it again when you are curious about more pokemon!")