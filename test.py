
# Create a simple website using Python

html = """
<!DOCTYPE html>
<html>
<head>
    <title>My First Website</title>
</head>
<body>
    <h1>Hello World!</h1>
    <p>This website was created using Python!</p>
</body>
</html>
"""

# Create the website file
with open("index.html", "w") as file:
    file.write(html)

print("Website created successfully!")
