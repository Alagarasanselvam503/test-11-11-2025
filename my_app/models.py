from django.db import models

# Create your models here.

class Empoly(models.Model):
    Employee_Name = models.CharField()
    Age = models.DateField()
    Email_Address = models.CharField(unique=True)
    Date_of_Joining = models.DateField( auto_now_add=True)
    
    def __str__(self):
        return f"{self.Employee_Name}---{self.Date_of_Joining}"
    
    
class product(models.Model):
    Product_Name=  models.CharField()
    Brand_Name  = models.CharField() 
    Price =  models.PositiveIntegerField()
    Manufacturing_Date = models.DateField( auto_now_add=True)
    
    def __str__(self):
        return f'{self.Product_Name}---{self.Price}'
    
    
class book(models.Model):
        Book_Title= models.CharField()
        Author_Name=models.CharField()
        Genre=models.CharField(null=True,blank=True,max_length=30)
        Published_Year=models.IntegerField()
        def __str__(self):
            return f'{self.Author_Name}----{self.Genre}'
        
class movies(models.Model):
    Movie_Title= models.CharField()
    Director_Name=models.CharField()
    Release_Date=models.DateField()
    Language=models.CharField(default='English')        
    
    def __str__(self):
        return f'{self.Movie_Title}---{self.Language}'
    
class student_details(models.Model):
    Student_Name= models.CharField()
    Age=models.PositiveIntegerField()
    mail_Address=models.TextField()
    Date_of_Birth=models.DateField()        
    
    def __str__(self):
        return f'{self.Student_Name}---{self.Date_of_Birth}'    
    