from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Blog(models.Model):
   title=models.CharField(max_length=50)
   #character field create huncha jun ma 50 bhanda badhi word accept hunnca
   subtitle=models.CharField(max_length=100)
   image=models.ImageField(upload_to='images/')
   description=models.TextField()
   #    text feild ma chai max length set garnu pardaina so user le jati pani lekhera submit garna paucha
   created_at=models.DateTimeField(auto_now_add=True)
   #    auto_now_add le chai date time field ma automatic date and time add garna yesma chai created date rakhcha bhane auto_now matra garyo bhane chai jaile update gareko huncha tyo bela ko date dincha
   author=models.ForeignKey(User,on_delete=models.CASCADE)
#    foreign key le chai arko table ko field lai reference garna milcha yesma chai user ko field lai reference gareko cha jaba user delete huncha tyo bela blog pani delete huncha
