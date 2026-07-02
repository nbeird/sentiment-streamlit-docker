# Sentiment Analysis Streamlit App with Docker

This project packages a Streamlit sentiment analysis web application inside a Docker container. The app uses a trained machine learning model to classify movie reviews as positive or negative.

## Project Structure

The project contains the following files:

- .gitignore
- Dockerfile
- Makefile
- README.md
- app.py
- requirements.txt
- model.pkl

## Prerequisites

To run this project, you need:

- Docker Desktop installed
- Docker Desktop running
- Make installed and available in your terminal

Note: If Make is not installed, the Dockerfile can still be tested directly with Docker commands.

## How to Run with Make

1. Clone the repository:

   git clone https://github.com/nbeird/sentiment-streamlit-docker.git

2. Move into the project folder:

   cd sentiment-streamlit-docker

3. Build the Docker image:

   make build

4. Run the Docker container:

   make run

5. Open the app in your browser:

   http://localhost:8501

6. To delete the Docker image:

   make clean

## Makefile Commands

- make build: Builds the Docker image named sentiment-app.
- make run: Runs the Streamlit app in a Docker container and maps port 8501 to localhost.
- make clean: Deletes the Docker image.

## Docker Commands Without Make

If Make is not installed, you can run the Docker commands directly.

Build the image:

   docker build -t sentiment-app .

Run the container:

   docker run --rm -p 8501:8501 --name sentiment-app-container sentiment-app

Remove the image:

   docker rmi sentiment-app

## App Description

The user enters a movie review into the Streamlit text box. The app loads a saved model from model.pkl, predicts whether the review is positive or negative, and displays the prediction with a confidence score.