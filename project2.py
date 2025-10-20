#Brandon Lopez
#CSE 5720
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(host='localhost',
                                         database='project2',
                                         user='root',
                                         password='password')
    
    #Question_1
    print("\n")
    print("Question 1")
    if connection.is_connected():
        query = """
                SELECT title, pname, price
                FROM titles, publishers
                WHERE publishers.pubID = titles.pubID 
                AND pubDate > '2003-12-31';
                """
        cursor = connection.cursor()
        cursor.execute(query)
        container = []
        print("Print the titles, publisher name, and price published after 2003.")
        for row in cursor.fetchall():
            container.append(row)
        for x in container:
            print(x)
    
    
    #Question_2
    print("\n")
    print("Question 2")
    print("Create a table named customer (custID, custName, zip, city, state).")
    mySql_Create_Table_Query = """CREATE TABLE customer ( 
                             custID INT NOT NULL,
                             custName VARCHAR(255) NULL,
                             zip VARCHAR(255) NULL,
                             city VARCHAR(255) NULL,
                             state VARCHAR(255) NULL,
                             PRIMARY KEY (custID)); 
                            """
    cursor = connection.cursor()
    cursor.execute("DROP TABLE IF EXISTS customer")
    result = cursor.execute(mySql_Create_Table_Query)
    print("customer Table created successfully ")
    print(mySql_Create_Table_Query)
    
    #Question_3
    print("\n")
    print("Question 3")
    print("Insert 5 customers.")
    if connection.is_connected():
        customers = [
            ('1','ABRAHAM SILBERSCHATZ', 'none', 'none', 'none'),
            ('2','HENRY KORTH', 'none', 'none', 'none'),
            ('3','CALVIN HARRIS', 'none', 'none', 'none'),
            ('4','MARTIN GARRIX', 'none', 'none','none'),
            ('5','JAMES GOODWILL', 'none', 'none','none')
            ]
    mySql_insert_query = """INSERT INTO customer (custID, custName, zip, city, state) 
                           VALUES (%s, %s, %s, %s, %s) 
                        """
    cursor = connection.cursor()
    cursor.executemany(mySql_insert_query, customers)
    connection.commit()

    print("Inserted successful")
    cursor.execute("SELECT * FROM customer")
    for row in cursor.fetchall():
        print(row)


    #Question_4
    print("\n")
    print("Question 4")
    if connection.is_connected():
        query = """
        SELECT pname, COUNT(DISTINCT subID) AS num_sub
        FROM titles, publishers
        WHERE titles.pubID = publishers.pubID
        GROUP BY pname
        HAVING num_sub > 1;
        """
        cursor = connection.cursor()
        cursor.execute(query)
        container = []
        print("List publishers that have published books in more than 1 subject.")
        for row in cursor.fetchall():
            container.append(row)
        for x in container:
            print(x)

    #Question_5
    print("\n")
    print("Question 5")
    if connection.is_connected():
        query = """
        SELECT aName
        FROM authors
        WHERE auID NOT IN (SELECT auID FROM titleauthors)
        """
        cursor = connection.cursor()
        cursor.execute(query)
        container = []
        print("List authors who have never published any books.")
        for row in cursor.fetchall():
            container.append(row)
        for x in container:
            print(x)
        
    #Question_6
    print("\n")
    print("Question 6")
    if connection.is_connected():
        query = """
        SELECT title, COUNT(titleauthors.auID) AS auth_count
        FROM titles, titleauthors
        WHERE titles.titleID = titleauthors.titleID
        GROUP BY title
        HAVING auth_count > 1;
        """
        cursor = connection.cursor()
        cursor.execute(query)
        container = []
        print("Find the names of all titles which have more than 1 author who wrote it.")
        for row in cursor.fetchall():
            container.append(row)
        for x in container:
            print(x)
        
    #Question_7
    print("\n")
    print("Question 7")
    if connection.is_connected():
        query = """
        SELECT pname, title
        FROM publishers, titles
        WHERE titles.pubID = publishers.pubID 
        AND cover = "PAPER BACK" AND price < 500;
        """
        cursor = connection.cursor()
        cursor.execute(query)
        container = []
        print("List publishers and title name who have published a book under $500 with a 'PAPER BACK' cover.")
        for row in cursor.fetchall():
            container.append(row)
        for x in container:
            print(x)

    #Question_8
    print("\n")
    print("Question 8")
    if connection.is_connected():
        query = """
        SELECT aName
        FROM authors
        WHERE auID IN (SELECT auID
                        FROM titleauthors, subjects, titles
                        WHERE titles.titleID = titleauthors.titleID
                        AND subjects.subID = titles.subID AND sName LIKE '%JAVA%')
        AND auID NOT IN (SELECT auID
                        FROM titleauthors, subjects, titles
                        WHERE titles.subID = subjects.subID
                        AND titles.titleID = titleauthors.titleID AND sName = 'VISUAL BASIC.NET');
        """
        cursor = connection.cursor()
        cursor.execute(query)
        container = []
        print("Get names of authors who have written books on 'JAVA', but not 'VISUAL BASIC.NET'")
        for row in cursor.fetchall():
            container.append(row)
        for x in container:
            print(x)

    #Question_9
    print("\n")
    print("Question 9")
    if connection.is_connected():
        query = """
        SELECT pname, email, phone
        FROM publishers
        WHERE email LIKE '%.com%';
        """
        cursor = connection.cursor()
        cursor.execute(query)
        container = []
        print("Get names, emails, and phone numbers of publishers whose emails contain the domain '.com'.")
        for row in cursor.fetchall():
            container.append(row)
        for x in container:
            print(x)
        

    #Question_10
    print("\n")
    print("Question 10")
    if connection.is_connected():
        #Decrease price before 2003 by 20%
        query1 = """
        UPDATE titles
        SET price = price * 0.8
        WHERE pubDATE < '2003-01-01';
        """
        #Increase price after 2004 by 10%
        query2 = """
        UPDATE titles
        SET price = price * 1.1
        WHERE pubDate > '2004-12-31';
        """
        #Result
        query3 = """
        SELECT title, price
        FROM titles;
        """
        cursor = connection.cursor()
        cursor.execute(query1)
        cursor.execute(query2)
        cursor.execute(query3)
        container = []
        print("Decrease the price  before 2003 by 20%, increase the price after 2004 by 10%.")
        for row in cursor.fetchall():
            container.append(row)
        for x in container:
            print(x)

except Error as e:
    print("Error while connecting to MySQL", e)
    print("Failed to create table in MySQL: {}".format(e))
    print("Failed to insert record into Laptop table {}".format(e))
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()

        print("MySQL connection is closed")
