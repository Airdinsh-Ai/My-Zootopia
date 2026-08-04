import json


def load_data(file_path):
    """Loads a JSON file"""
    with open(file_path, "r") as handle:
        return json.load(handle)


def read_template(file_path):
    """Reads the HTML template file and returns its content as string"""
    with open(file_path, "r") as handle:
        return handle.read()


def serialize_animal(animal_obj):
    """Converts a single animal object into an HTML card string"""
    output = ""
    output += '<li class="cards__item">\n'

    if "name" in animal_obj:
        output += f'<div class="card__title">{animal_obj["name"]}</div>\n'

    output += '<div class="card__text">\n'
    output += '<ul class="card__list">\n'

    if "diet" in animal_obj["characteristics"]:
        output += (
            f"<li><strong>Diet:</strong> {animal_obj['characteristics']['diet']}</li>\n"
        )

    if "locations" in animal_obj:
        output += f"<li><strong>Location:</strong> {animal_obj['locations'][0]}</li>\n"

    if "type" in animal_obj["characteristics"]:
        output += (
            f"<li><strong>Type:</strong> {animal_obj['characteristics']['type']}</li>\n"
        )

    if "lifespan" in animal_obj["characteristics"]:
        output += f"<li><strong>Lifespan:</strong> {animal_obj['characteristics']['lifespan']}</li>\n"

    if "weight" in animal_obj["characteristics"]:
        output += f"<li><strong>Weight:</strong> {animal_obj['characteristics']['weight']}</li>\n"

    output += "</ul>\n"
    output += "</div>\n"
    output += "</li>\n"
    return output


animals_data = load_data("animals_data.json")
html_template = read_template("animals_template.html")
print(html_template)

animals_info = ""

for animal in animals_data:
    animals_info += serialize_animal(animal)

html_output = html_template.replace("__REPLACE_ANIMALS_INFO__", animals_info)

with open("animals.html", "w") as file:
    file.write(html_output)
