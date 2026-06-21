# Movie Recommendation System

## Objective

The objective of this project is to develop a Movie Recommendation System that suggests similar movies based on the genre of a movie selected by the user.

## Technologies Used

* Python
* Pandas
* Scikit-learn
* Matplotlib

## Dataset Description

The dataset contains movie names and their corresponding genres.

### Dataset Columns

| Column | Description |
| ------ | ----------- |
| Movie  | Movie Name  |
| Genre  | Movie Genre |

## Machine Learning Technique

* CountVectorizer
* Cosine Similarity

## Project Structure

Movie_Recommendation_System/

├── movie_recommendation.py

├── movies.csv

├── README.md

├── report.docx

├── report.pdf

├── graphs/

│ └── genre_distribution.png

└── screenshots/

├── dataset_loaded.png

├── recommendation_avatar.png

├── recommendation_titanic.png

└── graph_output.png

## Features

* Loads movie dataset
* Accepts movie name from user
* Finds similar movies using genre similarity
* Recommends related movies
* Displays genre distribution graph

## How to Run

1. Install required libraries

pip install pandas scikit-learn matplotlib

2. Run the program

python movie_recommendation.py

3. Enter a movie name

Example:

Enter Movie Name: Avatar

Recommended Movies:

Interstellar

The Martian

Gravity

## Output

Example Input:

Avatar

Example Recommendations:

* Interstellar
* The Martian
* Gravity

## Graph

The project generates a Genre Distribution Graph showing the number of movies available in each genre.

## Conclusion

The Movie Recommendation System successfully recommends similar movies based on genre similarity using CountVectorizer and Cosine Similarity. The project demonstrates the practical application of recommendation techniques used in modern streaming platforms.
