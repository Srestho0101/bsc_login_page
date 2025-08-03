from flask import Flask, request, render_template
import json

app = Flask(__name__)

def pushJson(user, fileName="users.json"):
	# Let's open the file
	with open(fileName, "r+") as f:
		# Now loading the users in a variable
		users = json.load(f)
		
		# Now pushing a user in the dict variable
		users["users"].append(user)
		
		f.seek(0)
		
		# Now pushing the updated JSON in the users.json
		json.dump(users, f, indent=4)
		f.truncate()

@app.route("/")
def home():
	return """
		<h1>Go to the login page</h1>
		<a href="/login">Login</a>
	"""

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
		pushJson(ourUser)
		
		
		return f"Hello, {user}!"
	
	return """
		<form method="POST">
			<input name="username" placeholder="Username"><br>
			<input name="passW" type="password" placeholder="Password"><br>
			<input type="submit">
		</form>
	"""
	
if __name__ == '__main__':
	app.run(host='0.0.0.0', port=5000, debug=True)