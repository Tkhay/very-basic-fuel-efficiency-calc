from logic import get_kml, get_mpg
from flask import Flask, render_template, request

app= Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result= None
    if request.method == 'POST':
        miles = float(request.form.get('miles'))
        gallons = float(request.form.get('gallons'))

        result = get_mpg(miles, gallons)
    return render_template('index.html', calculation = result)
    

if __name__ ==  '__main__':
    app.run(debug=True)