# Function as example of python for dictionary Manipulation.

employee_data = {
    "E001": {
        "name": "Amit Sharma",
        "age": 29,
        "department": "Data Engineering",
        "skills": ["Python", "SQL", "Airflow", "AWS"],
        "projects": {
            "P101": "ETL Pipeline Optimization",
            "P102": "Real-time Data Streaming"
        },
        "active": True
    },
    "E002": {
        "name": "Neha Kulkarni",
        "age": 34,
        "department": "Analytics",
        "skills": ["R", "Tableau", "Excel"],
        "projects": {
            "P201": "Customer Segmentation",
            "P202": "Sales Forecasting"
        },
        "active": False
    }
}

#**************************************************************************************************************
# Append the 3rd entity to this dictionary -- >employee_data
E003= {
    "name": "Sachin Tendulkar",
    "age" : 64,
    "department": "Sports Consultant",
    "skills" : ["Cricket", "Music"],
    "projects" : {
        "World Cup"
    },
    "active":  False
}

employee_data["E003"] = E003
print(employee_data)
#***********************************************************************************************************************
#To individually insert a record row by row use below way

employee_data["E004"] = {}

employee_data["E004"]["name"] = "Alice Alexander"
employee_data["E004"]["age"] = 28
employee_data["E004"]["department"] = "Senior HR"
employee_data["E004"]["skills"] = ['Communication','Team Collaboration']
employee_data["E004"]["projects"] = {"Recruiting Daset teams"}
employee_data["E004"]["active"] = True

print(employee_data)


#First of all use the technique to update a record in dictionary


#Functions are as follows : CIGUS 

# keys()
# fromkeys()
# values()

#clear()


# Copy()
# Items()
# Get()
# Update|()
# Setdefault()
# pop()
# poitem()
