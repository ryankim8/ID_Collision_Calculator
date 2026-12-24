# ID Collision Calculator

An interactive web application that calculates the probability of generating duplicate IDs within a given ID format using the birthday problem. (Math55 Project)

## Link
https://id-collision-calculator.onrender.com/ \
Might take a minute to boot up because I'm using Render's free tier, sorry
im a broke college student

## Features

- 1-10 digit ID formats only (takes too long with larger sets)
- Calculation of total possible unique IDs
- Collision probability based on the number of IDs generated
- Visualization of collision probability as more IDs are generated
- Median of 3, 5, and 10 runs

## Mathematical Concepts

- Pigeonhole Principle
- Birthday Problem
- Combinatorics
- Complementary Probability

## Tech Stack

- Python (Flask)
- HTML, CSS, JavaScript
- Chart.js, KaTeX

## AI Usage

- A handful of the CSS
- Rendering interactive graph and stats: renderChart()
- Some of the math-expression rendering with Katex
- Centering div...

