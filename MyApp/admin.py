from django.contrib import admin
from .models import Car,Order,Contact

admin.site.register(Car)
admin.site.register(Order)
admin.site.register(Contact)
admin.site.site_header = "RideNest Admin"
admin.site.site_title = "RideNest Admin Portal"
admin.site.index_title = "Manage your RideNest fleet"
