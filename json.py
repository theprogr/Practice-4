import json


# 1. JSON Syntax (Python Dictionary)
data = {
    "name": "Alihan",
    "age": 17,
    "skills": ["Python", "FastAPI"]
}



# 2. Convert Python to JSON (dumps)
json_string = json.dumps(data)
print(json_string)



# 3. Parse JSON (loads)
parsed = json.loads(json_string)
print(parsed["name"])



# 4. Write JSON to File
with open("data.json", "w") as file:
    json.dump(data, file)



# 5. Read JSON from File
with open("data.json", "r") as file:
    loaded_data = json.load(file)
    print(loaded_data)