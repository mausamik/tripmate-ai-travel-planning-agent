from tools.search_places import search_attractions


result = search_attractions.invoke({

    "destination": "Matheran, Maharashtra, India",

    "interests": [
        "nature",
        "photography",
        "viewpoints"
    ],

    "radius": 10000

})


print("\nGEOAPIFY RESPONSE")

print(result)