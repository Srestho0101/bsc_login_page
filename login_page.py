from flask import Flask, request, render_template, redirect, url_for
import json

app = Flask(__name__)

def editJson(user, fileName="users.json"):
	# Let's open the file
	with open(fileName, "r+") as f:
		# Now loading the users in a variable
		users = json.load(f)
		user_list = users["users"]
		
		# Checking for users if they are already logged in
		# We'll get a loop of array, we need to get the object
		for existing_user in user_list:
		  # existing_user is the object
		  if existing_user["name"] == user["name"]:
		    return True
		    
		# Now pushing a user in the dict variable
		user_list.append(user)
		f.seek(0)
		# Now pushing the updated JSON in the users.json
		json.dump(users, f, indent=4)
		f.truncate()
		
		return False


@app.route("/")
@app.route("/home")
def home():
	 name = request.args.get("username", "Guest")
	 return render_template('index.html', name=name)

@app.route("/login", methods=["POST", "GET"])
def login():
	if request.method == "POST":
		user = request.form.get("username")
		passW = request.form.get("passW")
		
		#Making a user
		ourUser = {
			"name": user,
			"password": passW
		}
		
		# Pushing the user datas in my top secret JSON file
		
		userExist = editJson(ourUser)
		
		if userExist:
		  return redirect(url_for("home", username=user))
		
		else:
		  return """
		<h1>Uhm... user dosen't exist!</h1>
		<h2>Go to the login page<h2>
		<a href="/login">Login</a>
	  """
	
	return render_template('login.html')
	
if __name__ == '__main__':
	app.run(host='0.0.0.0', port=5000, debug=True)

# storage/shared/codes/Backend/projects2.0