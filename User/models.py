from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class User(AbstractUser):
    role = models.CharField("角色",
                            max_length=20,
                            choices=[
                                ("user","用户"),
                                ("admin","管理员"),
                                ("merchants","商家"),
                                ("super_admin","超级管理员")
                            ],
                            default="user",
                            )
    # 添加一个字段来标记全权限用户
    is_full_access = models.BooleanField("全权限用户", default=False)
    class Meta:
        db_table = "user"
        permissions = [
            ("youCanViewYourOwnProducts","可以查看自己的商品"),
            ("youCanModifyYourOwnProducts","可以修改自己的商品"),
            ("listingProducts","上架商品"),
            ("manageUsers","管理用户"),
        ]

class Product(models.Model):
    briefIntroduction = models.TextField()
    profileImage = models.TextField()
    price = models.DecimalField(max_digits=7, decimal_places=2)