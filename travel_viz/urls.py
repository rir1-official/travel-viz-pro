from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # 第一行：让你可以直接访问 http://127.0.0.1:8000/ 看到首页
    path('', include('analysis.urls')),

    # 第二行：为了修补 HTML 里的请求路径，增加一个 'analysis/' 开头的入口
    # 这样 /analysis/import_data/ 就能被正确找到了！
    path('analysis/', include('analysis.urls')),
]