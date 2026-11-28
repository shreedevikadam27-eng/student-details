def student_details(name, usn, college, city,email):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city,
        "email": email
    }


if __name__ == "__main__":
    name = input("Enter student name: ")
    usn = input("Enter USN: ")
    college = input("Enter college name: ")
    city = input("Enter city: ")
    email = input("enter email:")

    s = student_details(name, usn, college, city)

    print("\nStudent Details")
    print("Name:", s["name"])
    print("USN:", s["usn"])
    print("College:", s["college"])
    print("City:", s["city"])
    print("email:",s["email"])
