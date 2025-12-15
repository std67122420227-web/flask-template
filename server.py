from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
   return render_template('index.html',title='My Home page')

@app.route('/about')
def about():
   return render_template('about.html',
 title='About Page',
 name='Tanyalak',
 email='std.67122420227@ubru.ac.th',
 phone='0926089707')
 

@app.route('/favorite/foods')
def favorite_foods():
    title = 'Favorite Food Page'
    foods = ['ส้มตำ','กระเพราหมู','ก๋วยเตี๋ยว','หมูทอด+ไข่']
    return render_template('fav_foods.html',
                            foods=foods,
                            title=title)


@app.route('/favorite/sports')
def favorite_sports():
  title = 'Favorite Sports Page'
  sports = ['ตีแบด','บอลเล่','ว่ายนํ้า']
  return render_template('fav_sports.html',
                          sports=sports,
                          title=title)
