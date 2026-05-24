from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load Dataset
df = pd.read_csv("Movies.csv")

# Create Profit Column
df['Profit'] = (
    df['Box_Office_WW_Million_Dollars']
    - df['Budget_Million_Dollars']
)

# Home Page
@app.route("/")
def home():
    return render_template("Home.html")


# Search by MCU Phase
@app.route("/Choose_phase", methods=["POST"])
def choose_phase():

    phase = request.form['MCU_Phase'].strip().lower()

    grouped = df[
        df['MCU_Phase'].str.lower() == phase
    ]

    top_movies = grouped.sort_values(
        by='IMDb_Rating',
        ascending=False
    )

    return render_template(
        "choose_phase.html",
        top_movies=top_movies,
        phase=phase.title()
    )


# Search by Director
@app.route("/chooseBy_director", methods=["POST"])
def chooseBy_director():

    director = request.form['Director_Names'].strip().lower()

    grouped = df[
        df['Director_Names'].str.lower().str.contains(director)
    ]

    top_movies = grouped.sort_values(
        by='IMDb_Rating',
        ascending=False
    )

    return render_template(
        "chooseby_director.html",
        top_movies=top_movies,
        director=director.title()
    )


# Line Chart
@app.route("/Highest", methods=["POST"])
def highest():

    grouped_highest = df.groupby(
        'Film_Title'
    )['IMDb_Rating'].mean().sort_values()

    return render_template(
        "Highest.html",
        movie_name=list(grouped_highest.index),
        rating=list(grouped_highest.values),
    )

@app.route('/growth')
def growth():

    # Remove empty values
    growth_df = df.dropna(
        subset=['US_Release_Date', 'Box_Office_WW_Million_Dollars']
    )

    # Convert date column
    growth_df['US_Release_Date'] = pd.to_datetime(
        growth_df['US_Release_Date'],format="%b %d, %Y"
    )

    # Extract Year
    growth_df['Year'] = growth_df['US_Release_Date'].dt.year

    # Yearly Box Office Collection
    yearly_growth = growth_df.groupby('Year')[
        'Box_Office_WW_Million_Dollars'
    ].sum()

    return render_template(
        'Growth.html',
        years=list(yearly_growth.index),
        collections=list(yearly_growth.values)
    )
@app.route('/Highest rating')
def highest_rating():
    sorted=df.sort_values(by='IMDb_Rating',ascending=False)
    return render_template('Highest_rating.html',sorted=sorted)
@app.route('/Highest_grossing')
def highest_grossing():
    sorted=df.sort_values(
    by='Box_Office_WW_Million_Dollars',
    ascending=False
)
    return render_template('Highest_grossing.html',sorted=sorted)
@app.route('/Director_performance')
def director_performance():
    grouped=df.groupby('Director_Names')['IMDb_Rating'].mean()
    return render_template('director_performance.html',grouped=grouped)
@app.route('/Profit')
def profit():
    sorted=df.sort_values(by='Profit',ascending=False)
    return render_template('Profit.html',sorted=sorted)
@app.route('/Comparison')
def comparison():
    movie = df['Film_Title']
    imdb = df['IMDb_Rating']
    audience = df['Audience_Score']
    critics = df['Tomatometer_Score']
    return render_template('Comparison.html',movie=movie,imdb=imdb,audience=audience,critics=critics)
if __name__=="__main__":
    app.run(debug=True)
