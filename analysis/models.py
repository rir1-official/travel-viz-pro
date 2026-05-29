from django.db import models


class TravelRecord(models.Model):
    # --- 基础旅行信息 ---
    destination = models.CharField(max_length=100, verbose_name="目的地")
    start_date = models.DateField(null=True, blank=True, verbose_name="开始日期")
    end_date = models.DateField(null=True, blank=True, verbose_name="结束日期")

    # 这个字段是我们的预测目标
    duration_days = models.FloatField(verbose_name="旅行天数")

    # --- 旅客个人信息 ---
    traveler_name = models.CharField(max_length=100, verbose_name="旅客姓名")
    traveler_age = models.FloatField(verbose_name="旅客年龄")
    traveler_gender = models.CharField(max_length=20, verbose_name="性别")
    traveler_nationality = models.CharField(max_length=50, verbose_name="国籍")

    # --- 费用信息 (我们将在导入时清洗为纯数字) ---
    accommodation_type = models.CharField(max_length=50, verbose_name="住宿类型")
    accommodation_cost = models.FloatField(verbose_name="住宿费用")
    transportation_type = models.CharField(max_length=50, verbose_name="交通方式")
    transportation_cost = models.FloatField(verbose_name="交通费用")

    def __str__(self):
        return f"{self.traveler_name} 去 {self.destination}"

    class Meta:
        verbose_name = "旅行记录"
        verbose_name_plural = "旅行记录"