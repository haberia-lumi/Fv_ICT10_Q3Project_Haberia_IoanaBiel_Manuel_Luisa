from pyscript import display, document #importing from html

# function to create account
def account_creation(e):
    document.getElementById("target").innerHTML = "" 

#     gets username from input field
    username = document.getElementById("username").value
#     gets username length
    username_length = len(username)

# gets password from input field
    password = document.getElementById("password").value
#     gets password length
    password_length = len(password)

    password2 = document.getElementById("password2").value

    # checking username and password length
    if username_length < 7:
        display(f"Username too short. Add at least {7 - username_length} more characters to proceed.", target="target")

    elif password_length < 10:
        display(f"Password too short. Add at least {10 - password_length} more characters to proceed.", target="target")
    
    # checking if there are letters
    elif password.isdigit():
        display(f'Password must include at least one letter', target = "target")

    # checking if there are digits
    elif password.isalpha():
        display(f'Password must include at least one digit', target = "target")

    elif not password == password2:
        display(f'Re-enter password. Password does not match.', target = "target")

    # default block to be executed when all conditions are not met
    else:
        display("Account Created!", target="target")



from pyscript import display, document #importing from html

# function to get team based on user input
def create_intramsteam(e):
    document.getElementById("target_point").innerHTML = ''

    # checks if radio inputs are checked
    if document.getElementById('yes').checked or document.getElementById('yes1').checked or document.getElementById('no').checked or document.getElementById('no1').checked:
        if document.getElementById('yes').checked:
            if document.getElementById('yes1').checked:
               document.getElementById("target_point").innerText = "You are eligible to participate"
        #  else statements if not checked
            else:
               document.getElementById("target_point").innerText = "Please submit your medical clearance"
        else:
            document.getElementById("target_point").innerText = "Please fill up the online registration"
        #  else statement if form not answered
    else: 
        document.getElementById("target_point").innerText = "Please answer the form above"    

        # nested statements to determine team based on grade and section
    document.getElementById("output").innerHTML = ''

    if document.getElementById("gr").value == "7" and document.getElementById("sect").value == "e":
            display("You are in Red Bulldogs!", target="output")

    elif document.getElementById("gr").value == "7" and document.getElementById("sect").value == "r":
            display("You are in Blue Bears!", target="output")
    
    elif document.getElementById("gr").value == "7" and document.getElementById("sect").value == "s":
            display("You are in Green Hornets!", target="output")

    elif document.getElementById("gr").value == "7" and document.getElementById("sect").value == "t":
            display("You are in Yellow Tigers!", target="output")
    elif document.getElementById("gr").value == "7" and document.getElementById("sect").value == "j":
            display("You are in Green Hornets!", target="output")

    elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "e":
            display("You are in Red Bulldogs!", target="output")

    elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "r":
            display("You are in Blue Bears!", target="output")

    elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "s":
            display("You are in Green Hornets!", target="output")

    elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "t":
            display("You are in Yellow Tigers!", target="output")
    
    elif document.getElementById("gr").value == "8" and document.getElementById("sect").value == "j":
            display("You are in Yellow Tigers!", target="output")

    elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "e":
            display("You are in Red Bulldogs!", target="output")
    
    elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "r":
            display("You are in Blue Bears!", target="output")

    elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "s":
            display("You are in Green Hornets!", target="output")

    elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "t":
            display("You are in Yellow Tigers!", target="output")

    elif document.getElementById("gr").value == "9" and document.getElementById("sect").value == "j":
            display("You are in Yellow Tigers!", target="output")

    elif document.getElementById("gr").value == "10" and document.getElementById("sect").value == "e":
            display("You are in Red Bulldogs!", target="output")

    elif document.getElementById("gr").value == "10" and document.getElementById("sect").value == "r":
            display("You are in Blue Bears!", target="output")

    elif document.getElementById("gr").value == "10" and document.getElementById("sect").value == "s":
            display("You are in Green Hornets!", target="output")

    elif document.getElementById("gr").value == "10" and document.getElementById("sect").value == "t":
            display("You are in Yellow Tigers!", target="output")

    elif document.getElementById("gr").value == "10" and document.getElementById("sect").value == "j":
            display("You are in Yellow Tigers!", target="output")

# default else if no level and section chosen
    else:
            display("Please select your level and section", target="output")   


from pyscript import display, document #importing from html

# function to show players after button clicked
def show_players(e):
      names = ["Jairo Agudo",
         "Mikko Alaiza",
         "Naser Al Hazmi",
         "Matthew Banaag",
         "Emille Barcelona",
         "Cyrene Brion",
         "Miguel Buo",
         "Lian Castro",
         "Shia Cruz",
         "KC Del Prado",
         "Gianna Entrada",
         "Gavin Francisco",
         "Adrian Gavina",
         "Xylee Goyenechea",
         "Sofia Guevarra",
         "Ioana Haberia",
         "Alexander Janayan",
         "Jabez Libutan",
         "Arabella Lubo",
         "Luisa Manuel",
         "Janine Mariposque",
         "Rycob Pagtalunan",
         "Lucas Reyes",
         "Fateh Singh",
         "Tyronne Subaan",
         "Audrey Tan",
         "Alexandra Vargas",
         "James Zaldivar"] #list of player names

# for loop to display names in target output 
      for i in names:
            display(i, target="namesout")