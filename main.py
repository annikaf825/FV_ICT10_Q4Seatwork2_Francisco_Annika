from pyscript import document

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."


# all Sapphire
classmates = [
    Classmate("Nav", "Sapphire", "Science"),
    Classmate("Sammy", "Sapphire", "Science"),
    Classmate("Rafa", "Sapphire", "English"),
    Classmate("Cas", "Sapphire", "PE"),
    Classmate("David V.", "Sapphire", "PE")
]


def show_list(event=None):
    output = document.getElementById("output")
    output.innerHTML = ""

    for c in classmates:
        output.innerHTML += c.introduce() + "<br>"


def add_classmate(event=None):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("favorite_subject").value

    if name and section and subject:
        classmates.append(Classmate(name, section, subject))

        document.getElementById("name").value = ""
        document.getElementById("section").value = ""
        document.getElementById("favorite_subject").value = ""

        show_list()

def setup():
    document.getElementById("showBtn").addEventListener("click", show_list)
    document.getElementById("addBtn").addEventListener("click", add_classmate)
    show_list() 


setup()