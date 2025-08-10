## Skincare Product Effectiveness Predictor
This project is a machine learning web application that predicts the effectiveness of a skincare product based on user attributes and product characteristics. It uses Lasso Regression to make predictions and features a user-friendly and visually appealing interface tailored to wellness and beauty-focused applications.

## Table of Contents
Overview

Features

Technologies Used

How It Works

Setup Instructions

Project Structure

Screenshots

Future Enhancements

## Overview
The Skincare Product Effectiveness Predictor helps users understand how well a skincare product might work for them based on key parameters such as their skin type, product ingredients, climate conditions, and personal usage habits. It is ideal for personal beauty planners or e-commerce sites offering personalized recommendations.

## Features
Predicts product effectiveness score using Lasso Regression

Stylish and elegant web interface

Input form tailored to skincare and beauty domain

Result page showing personalized prediction score

Real-time model loading and prediction using Flask backend

## Technologies Used
Frontend: HTML5, CSS3, Bootstrap

Backend: Python, Flask

Machine Learning: Lasso Regression (scikit-learn)

Dataset: Manually curated skincare data

## How It Works
User fills out a form with:

Skin type (Dry, Oily, Sensitive, etc.)

Ingredient composition

Humidity level

Frequency of use

Skin sensitivity level

Age

The model processes the input and predicts a product effectiveness score.

The user is shown a beautiful result page with the predicted score.

## Setup Instructions
### Clone this repository:


git clone https://github.com/yourusername/skincare-effectiveness-predictor.git
cd skincare-effectiveness-predictor

### Create a virtual environment and install requirements:


python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

### Run the Flask app:


python app.py
Open your browser and go to http://127.0.0.1:5000/

## Project Structure

![alt text](image.png)

## Screenshots

### Home Page with Input Form

![alt text](image-1.png)

### Stylish Result Page showing predicted effectiveness score

![alt text](image-2.png)


## Future Enhancements
Integrate with real skincare product databases

Add user feedback loop for improving predictions

Include image-based skin analysis using deep learning

## Author
 R.DHARANISRI

