# CRUD-Book-Management-System
# Exercise: Django MVT – CRUD Operations
# 03.12.2026
**Title:** Book Management System

**Aim:** To develop a simple Book Management System using Django MVT architecture and perform CRUD operations using Django ORM.

**Problem Statement:**

Create a Django web application to manage book details. The application should allow users to add, view, update, and delete book records.

**Model Details:**

Create a `Book` model with the following fields:

1. `title` – CharField
2. `author` – CharField
3. `price` – IntegerField

**Tasks to Perform:**

1. Create a Django project and an application.
2. Define the `Book` model and perform database migrations.
3. Implement the Create operation to add new book details.
4. Implement the Read operation to display all books.
5. Implement the Update operation to modify a book's price.
6. Implement the Delete operation to remove a book record.
7. Configure URL routing and create the required HTML templates.
8. Test all CRUD operations in the browser.
home.html
```
<!DOCTYPE html>
<html>
<head>
<title>Book Management System</title>
<style>
body{font-family:Arial;background:#f2f2f2;margin:30px}
h1{text-align:center;color:#333}
.container{width:90%;margin:auto;background:white;padding:20px;border-radius:10px}
table{width:100%;border-collapse:collapse;margin-top:20px}
th,td{border:1px solid #ddd;padding:12px;text-align:center}
th{background:#007bff;color:white}
.add{display:inline-block;background:green;color:white;padding:10px 15px;text-decoration:none;border-radius:5px}
.edit{color:blue}
button{background:red;color:white;border:none;padding:7px 12px;cursor:pointer}
</style>
</head>
<body>
<div class="container">
<h1>Book Management System</h1>
<a class="add" href="{% url 'add_book' %}">+ Add New Book</a>
<table>
<tr><th>ID</th><th>Book Title</th><th>Author</th><th>Price</th><th>Actions</th></tr>
{% for book in books %}
<tr>
<td>{{ book.id }}</td>
<td>{{ book.title }}</td>
<td>{{ book.author }}</td>
<td>₹{{ book.price }}</td>
<td>
<a class="edit" href="{% url 'edit_book' book.id %}">Edit Price</a>
<form method="POST" action="{% url 'delete_book' book.id %}" style="display:inline">
{% csrf_token %}
<button type="submit">Delete</button>
</form>
</td>
</tr>
{% empty %}
<tr><td colspan="5">No books available</td></tr>
{% endfor %}
</table>
</div>
</body>
</html>
```
add_book.html
```
<!DOCTYPE html>
<html>
<head>
<title>Add New Book</title>
<style>
body{font-family:Arial;background:#f2f2f2}
.container{width:400px;margin:80px auto;background:white;padding:25px;border-radius:10px}
h1{text-align:center}
input{width:95%;padding:10px;margin:10px 0}
button{width:100%;padding:12px;background:green;color:white;border:none;cursor:pointer}
a{display:block;text-align:center;margin-top:15px}
</style>
</head>
<body>
<div class="container">
<h1>Add New Book</h1>
<form method="POST">
{% csrf_token %}
<label>Book Title</label>
<input type="text" name="title" placeholder="Enter book title" required>
<label>Author Name</label>
<input type="text" name="author" placeholder="Enter author name" required>
<label>Book Price</label>
<input type="number" name="price" placeholder="Enter price" min="0" required>
<button type="submit">Save Book</button>
</form>
<a href="{% url 'home' %}">Back to Home</a>
</div>
</body>
</html>

```
edit_book.html
```
<!DOCTYPE html>
<html>
<head>
<title>Update Book Price</title>
<style>
body{font-family:Arial;background:#f2f2f2}
.container{width:400px;margin:80px auto;background:white;padding:25px;border-radius:10px}
h1{text-align:center}
input{width:95%;padding:10px;margin:15px 0}
button{width:100%;padding:12px;background:#007bff;color:white;border:none;cursor:pointer}
a{display:block;text-align:center;margin-top:15px}
</style>
</head>
<body>
<div class="container">
<h1>Update Book Price</h1>
<h3>{{ book.title }}</h3>
<p>Author: {{ book.author }}</p>
<form method="POST">
{% csrf_token %}
<label>New Book Price</label>
<input type="number" name="price" value="{{ book.price }}" min="0" required>
<button type="submit">Update Price</button>
</form>
<a href="{% url 'home' %}">Back to Home</a>
</div>
</body>
</html>
```
## output
![alt text](<Screenshot 2026-12-03 202523.png>)
**Expected Result:**

A working Django MVT application that performs Create, Read, Update, and Delete operations on book records using Django ORM.
