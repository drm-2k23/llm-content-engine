from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/accounts/", include("accounts.urls")),
]

if getattr(settings, "ENABLE_IDEA_MODULE", True):
    urlpatterns.append(path("api/ideas/", include("idea_generator.urls")))

if getattr(settings, "ENABLE_MAGAZINE_MODULE", True):
    urlpatterns.append(path("api/magazines/", include("magazine_generator.urls")))

urlpatterns.append(path("api/schema/", include("config.schema_urls")))


