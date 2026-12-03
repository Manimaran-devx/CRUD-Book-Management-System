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
    <title>Book Management</title>
</head>
<body>
    <h2>Book Management System</h2>

    <a href="{% url 'add_book' %}">Add New Book</a>

    <br><br>

    <table border="1" cellpadding="10">
        <tr>
            <th>ID</th>
            <th>Title</th>
            <th>Author</th>
            <th>Price</th>
            <th>Action</th>
        </tr>

        {% for book in books %}
        <tr>
            <td>{{ book.id }}</td>
            <td>{{ book.title }}</td>
            <td>{{ book.author }}</td>
            <td>{{ book.price }}</td>
            <td>
                <a href="{% url 'edit_book' book.id %}">Edit</a>

                <form action="{% url 'delete_book' book.id %}" method="POST">
                    {% csrf_token %}
                    <button type="submit">Delete</button>
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
```
add_book.html
```
<!DOCTYPE html>
<html>
<head>
    <title>Book Management</title>
</head>
<body>
    <h2>Book Management System</h2>

    <a href="{% url 'add_book' %}">Add New Book</a>

    <br><br>

    <table border="1" cellpadding="10">
        <tr>
            <th>ID</th>
            <th>Title</th>
            <th>Author</th>
            <th>Price</th>
            <th>Action</th>
        </tr>

        {% for book in books %}
        <tr>
            <td>{{ book.id }}</td>
            <td>{{ book.title }}</td>
            <td>{{ book.author }}</td>
            <td>{{ book.price }}</td>
            <td>
                <a href="{% url 'edit_book' book.id %}">Edit</a>

                <form action="{% url 'delete_book' book.id %}" method="POST">
                    {% csrf_token %}
                    <button type="submit">Delete</button>
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>


```
edit_book.html
```
<!DOCTYPE html>
<html>
<head>
    <title>Edit Book</title>
</head>
<body>
    <h2>Update Book Price</h2>

    <p>Book Name: {{ book.title }}</p>
    <p>Author: {{ book.author }}</p>

    <form method="POST">
        {% csrf_token %}

        <label>New Price:</label>
        <input type="number" name="price" value="{{ book.price }}" required>
        <br><br>

        <button type="submit">Update Price</button>
    </form>

    <br>
    <a href="{% url 'home' %}">Back to Home</a>
</body>
</html>
```
## output
![alt text](<Screenshot 2026-12-03 210537.png>)
**Expected Result:**

A working Django MVT application that performs Create, Read, Update, and Delete operations on book records using Django ORM.
