from logic import get_kml, get_mpg
from flask import Flask, render_template, request

app= Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result= None
    if request.method == 'POST':
        val1 = float(request.form.get('distance'))
        val2 = float(request.form.get('volume'))
        unit_choice = request.form.get('units')
        if unit_choice == "mpg":
            result = get_mpg(val1,val2)
        elif unit_choice == 'kml':
            result = get_kml(val1, val2)
            
    return render_template('index.html', calculation = result)
    

if __name__ ==  '__main__':
    app.run(debug=True)