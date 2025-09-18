from flask import Flask,render_template
app=Flask(__name__)
@app.route('/')  
def home():
    return "Hello, World!"
@app.route('/about')  
def hello():
    return "About page"
@app.route('/contact')
def contact():
    return"contact number"
@app.route('/user/<username>')
def user_profile(username):
    return f"user:{username}"
@app.route('/square/<int:number>')
def num_info(number):
    return f"Square of {number} is {number**2}"
@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f"post id:{post_id}"
@app.route('/index')
def index():
    return render_template("index.html")
@app.route('/profile')
def profile():
    return render_template("profile.html")



if __name__== '__main__':
    app.run(debug=True,port=5000)